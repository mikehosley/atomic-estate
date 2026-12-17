#!/usr/bin/env python3
"""Rights-gated, provenance-preserving substrate processing pipeline.

Purgatory is the fail-closed holding state. Only explicit human adjudication
can release a volume. The tool does not make legal determinations.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

SUPPORTED = {".txt", ".md", ".rst", ".html", ".htm"}
APPROVED = {"JUDGED_APPROVED", "JUDGED_CONDITIONAL"}
RESTRICTED = {"JUDGED_RESTRICTED"}
VALID = APPROVED | RESTRICTED
TOKEN = re.compile(r"[a-z0-9][a-z0-9'-]{1,}", re.I)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def normalize(text: str) -> str:
    return unicodedata.normalize("NFC", text.replace("\r\n", "\n").replace("\r", "\n"))


def extract(path: Path) -> list[dict]:
    text = normalize(path.read_text(encoding="utf-8"))
    if path.suffix.lower() in {".html", ".htm"}:
        text = re.sub(r"(?is)<(script|style).*?>.*?</\\1>", " ", text)
        text = re.sub(r"(?s)<[^>]+>", "\n", text)
        text = (text.replace("&nbsp;", " ").replace("&amp;", "&")
                    .replace("&lt;", "<").replace("&gt;", ">"))
    return [{"sequence": n, "text": block.strip()}
            for n, block in enumerate(re.split(r"\n\s*\n", text), 1)
            if block.strip()]


def terms(text: str) -> set[str]:
    return {t.lower() for t in TOKEN.findall(text)}


def objective_candidates(text: str, objectives: list[dict], limit: int) -> list[dict]:
    source = terms(text)
    scored = []
    for obj in objectives:
        objective_text = " ".join(str(obj.get(k, "")) for k in
                                  ("code", "title", "description", "keywords"))
        target = terms(objective_text)
        overlap = source & target
        if target and overlap:
            scored.append({"objective_id": obj["id"],
                           "score": round(len(overlap) / len(target), 4),
                           "matched_terms": sorted(overlap)})
    return sorted(scored, key=lambda x: (-x["score"], x["objective_id"]))[:limit]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def adjudication_error(decision: dict) -> str | None:
    required = ("judge_id", "decision_id", "decided_at", "rationale", "evidence")
    missing = [key for key in required if not decision.get(key)]
    if missing:
        return "missing adjudication fields: " + ", ".join(missing)
    if decision.get("status") == "JUDGED_CONDITIONAL" and not decision.get("conditions"):
        return "conditional approval requires explicit conditions"
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sources", required=True, type=Path)
    ap.add_argument("--rights", required=True, type=Path,
                    help="Human adjudication register keyed by source-relative path")
    ap.add_argument("--objectives", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--minimum-score", type=float, default=0.12)
    ap.add_argument("--top-k", type=int, default=5)
    args = ap.parse_args()

    rights, objectives = load_json(args.rights), load_json(args.objectives)
    if not isinstance(rights, dict) or not isinstance(objectives, list):
        raise SystemExit("Rights register must be an object and objectives an array.")
    if not args.sources.is_dir():
        raise SystemExit(f"Source directory does not exist: {args.sources}")
    if args.out.resolve() == args.sources.resolve() or args.sources.resolve() in args.out.resolve().parents:
        raise SystemExit("Output must be separate from the source tree.")
    for obj in objectives:
        if not isinstance(obj, dict) or not obj.get("id"):
            raise SystemExit("Every objective requires a stable id.")

    args.out.mkdir(parents=True, exist_ok=True)
    purgatory, routed = [], defaultdict(list)
    report = {"generated_at": datetime.now(timezone.utc).isoformat(),
              "source_root": str(args.sources), "volumes": [],
              "counts": {"inventoried": 0, "supported": 0, "processed": 0,
                         "purgatory": 0, "excluded": 0, "unsupported": 0,
                         "blocks": 0, "routed_blocks": 0, "unmatched_blocks": 0}}

    # Inventory every file, not just formats this adapter can read.
    files = sorted(p for p in args.sources.rglob("*") if p.is_file())
    for path in files:
        rel = path.relative_to(args.sources).as_posix()
        raw = path.read_bytes()
        digest = sha256(raw)
        report["counts"]["inventoried"] += 1
        decision = rights.get(rel, {})
        if not isinstance(decision, dict):
            decision = {}
        status = decision.get("status", "PURGATORY")
        entry = {"path": rel, "source_sha256": digest, "rights_status": status,
                 "decision_id": decision.get("decision_id"),
                 "judge_id": decision.get("judge_id"),
                 "decided_at": decision.get("decided_at"),
                 "rights_evidence": decision.get("evidence"),
                 "conditions": decision.get("conditions", [])}

        if status not in VALID:
            entry.update({"state": "PURGATORY", "hold_reason":
                          "no valid human adjudication; missing, pending, or unrecognized status"})
            purgatory.append(entry)
            report["counts"]["purgatory"] += 1
            report["volumes"].append(entry)
            continue

        error = adjudication_error(decision)
        if error:
            entry.update({"state": "PURGATORY", "hold_reason": error})
            purgatory.append(entry)
            report["counts"]["purgatory"] += 1
            report["volumes"].append(entry)
            continue

        if status in RESTRICTED:
            entry.update({"state": "EXCLUDED", "processing": "excluded_from_distribution"})
            report["counts"]["excluded"] += 1
            report["volumes"].append(entry)
            continue

        if path.suffix.lower() not in SUPPORTED:
            entry.update({"state": "ADAPTER_REQUIRED", "hold_reason":
                          "unsupported format; source retained, no extraction attempted"})
            purgatory.append(entry)
            report["counts"]["unsupported"] += 1
            report["counts"]["purgatory"] += 1
            report["volumes"].append(entry)
            continue

        try:
            blocks = extract(path)
        except Exception as exc:
            entry.update({"state": "PURGATORY", "hold_reason":
                          "extraction failure: " + str(exc)})
            purgatory.append(entry)
            report["counts"]["purgatory"] += 1
            report["volumes"].append(entry)
            continue

        report["counts"]["supported"] += 1
        report["counts"]["processed"] += 1
        report["counts"]["blocks"] += len(blocks)
        entry.update({"state": "PROCESSING", "block_count": len(blocks)})
        for block in blocks:
            excerpt = block["text"]
            candidates = [c for c in objective_candidates(excerpt, objectives, args.top_k)
                          if c["score"] >= args.minimum_score]
            record = {"source_path": rel, "source_sha256": digest,
                      "block_sequence": block["sequence"], "text": excerpt,
                      "text_sha256": sha256(excerpt.encode("utf-8")),
                      "rights_status": status, "decision_id": decision["decision_id"],
                      "judge_id": decision["judge_id"], "conditions": decision.get("conditions", []),
                      "objective_candidates": candidates,
                      "alignment_status": "human_review_required" if candidates else "unmatched_review_required"}
            if candidates:
                for candidate in candidates:
                    routed[candidate["objective_id"]].append(record)
                report["counts"]["routed_blocks"] += 1
            else:
                report["counts"]["unmatched_blocks"] += 1
        report["volumes"].append(entry)

    # Purgatory register is metadata-only; the immutable source remains the held material.
    (args.out / "PURGATORY.json").write_text(
        json.dumps({"state": "PURGATORY", "generated_at": report["generated_at"],
                    "items": purgatory}, ensure_ascii=False, indent=2), encoding="utf-8")

    supplemental = args.out / "supplemental"
    supplemental.mkdir(exist_ok=True)
    for objective_id, records in sorted(routed.items()):
        safe = re.sub(r"[^A-Za-z0-9._-]+", "-", objective_id).strip("-")
        lines = [f"# Supplemental candidates — {objective_id}", "",
                 "> Machine-suggested alignment only. Human teacher/editor approval is required before lesson publication.", ""]
        for i, rec in enumerate(records, 1):
            lines += [f"## Candidate {i}", "",
                      f"- Source: `{rec['source_path']}`",
                      f"- Source SHA-256: `{rec['source_sha256']}`",
                      f"- Block sequence: {rec['block_sequence']}",
                      f"- Excerpt SHA-256: `{rec['text_sha256']}`",
                      f"- Rights decision: {rec['decision_id']} ({rec['rights_status']})",
                      f"- Judge: {rec['judge_id']}",
                      f"- Conditions: {json.dumps(rec['conditions'], ensure_ascii=False)}",
                      f"- Alignment: {rec['alignment_status']}", "", rec["text"], ""]
        (supplemental / f"{safe}.md").write_text("\n".join(lines), encoding="utf-8")

    (args.out / "unmatched-review.json").write_text(
        json.dumps({"note": "Unmatched material remains eligible for review; it is not discarded.",
                    "unmatched_block_count": report["counts"]["unmatched_blocks"]},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    (args.out / "processing-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report["counts"], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
