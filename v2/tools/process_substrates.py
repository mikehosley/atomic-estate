#!/usr/bin/env python3
"""Rights-gated, provenance-preserving substrate processing pipeline.

This tool never decides copyright status from text similarity or web metadata.
A human-approved rights manifest is required. Unknown/pending rights are quarantined.
Objective matches are candidates, not authoritative curriculum decisions.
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
TOKEN = re.compile(r"[a-z0-9][a-z0-9'-]{1,}", re.I)
ALLOWED = {"public_domain", "open_license", "licensed_internal"}
EXCLUDED = {"restricted", "prohibited", "no_permission"}
PENDING = {"unknown", "pending", "unverified"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def normalize(text: str) -> str:
    return unicodedata.normalize("NFC", text.replace("\r\n", "\n").replace("\r", "\n"))


def extract(path: Path) -> list[dict]:
    suffix = path.suffix.lower()
    raw = path.read_text(encoding="utf-8")
    text = normalize(raw)
    if suffix in {".html", ".htm"}:
        text = re.sub(r"(?is)<(script|style).*?>.*?</\\1>", " ", text)
        text = re.sub(r"(?s)<[^>]+>", "\n", text)
        text = (text.replace("&nbsp;", " ").replace("&amp;", "&")
                    .replace("&lt;", "<").replace("&gt;", ">"))
    blocks = []
    for n, block in enumerate(re.split(r"\n\s*\n", text), 1):
        block = block.strip()
        if block:
            blocks.append({"sequence": n, "text": block})
    return blocks


def terms(text: str) -> set[str]:
    return {t.lower() for t in TOKEN.findall(text)}


def objective_candidates(text: str, objectives: list[dict], limit: int) -> list[dict]:
    source = terms(text)
    scored = []
    for obj in objectives:
        objective_text = " ".join(str(obj.get(k, "")) for k in ("code", "title", "description", "keywords"))
        target = terms(objective_text)
        if not target:
            continue
        overlap = len(source & target)
        score = overlap / max(1, len(target))
        if overlap:
            scored.append({"objective_id": obj["id"], "score": round(score, 4),
                           "matched_terms": sorted(source & target)})
    return sorted(scored, key=lambda x: (-x["score"], x["objective_id"]))[:limit]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sources", required=True, type=Path, help="Directory of source volumes")
    ap.add_argument("--rights", required=True, type=Path, help="Human-approved JSON rights register keyed by relative path")
    ap.add_argument("--objectives", required=True, type=Path, help="JSON array of course objectives")
    ap.add_argument("--out", required=True, type=Path, help="Output directory (never the source directory)")
    ap.add_argument("--minimum-score", type=float, default=0.12)
    ap.add_argument("--top-k", type=int, default=5)
    args = ap.parse_args()

    rights = load_json(args.rights)
    objectives = load_json(args.objectives)
    if not isinstance(rights, dict) or not isinstance(objectives, list):
        raise SystemExit("Rights register must be an object and objectives must be an array.")
    args.out.mkdir(parents=True, exist_ok=True)
    routed = defaultdict(list)
    report = {"generated_at": datetime.now(timezone.utc).isoformat(), "source_root": str(args.sources),
              "rights_decisions": {}, "volumes": [], "blocks": 0, "routed_blocks": 0,
              "unmatched_blocks": 0, "quarantined_volumes": 0, "excluded_volumes": 0}

    files = sorted(p for p in args.sources.rglob("*") if p.is_file() and p.suffix.lower() in SUPPORTED)
    for path in files:
        rel = path.relative_to(args.sources).as_posix()
        decision = rights.get(rel, {})
        status = decision.get("status", "unknown") if isinstance(decision, dict) else "unknown"
        entry = {"path": rel, "status": status, "source_sha256": sha256(path.read_bytes()),
                 "rights_evidence": decision.get("evidence") if isinstance(decision, dict) else None}
        report["rights_decisions"][rel] = status
        if status in PENDING or status not in ALLOWED | EXCLUDED:
            entry["processing"] = "quarantined_rights_pending"
            report["quarantined_volumes"] += 1
            report["volumes"].append(entry)
            continue
        if status in EXCLUDED:
            entry["processing"] = "excluded_from_distribution"
            report["excluded_volumes"] += 1
            report["volumes"].append(entry)
            continue
        license_id = decision.get("license") if isinstance(decision, dict) else None
        if status == "open_license" and not license_id:
            entry["processing"] = "quarantined_missing_license_identifier"
            report["quarantined_volumes"] += 1
            report["volumes"].append(entry)
            continue
        try:
            blocks = extract(path)
        except Exception as exc:
            entry["processing"] = "quarantined_extraction_error"
            entry["error"] = str(exc)
            report["quarantined_volumes"] += 1
            report["volumes"].append(entry)
            continue

        entry.update({"processing": "processed_for_alignment", "license": license_id,
                      "block_count": len(blocks)})
        report["blocks"] += len(blocks)
        for block in blocks:
            excerpt = block["text"]
            candidates = objective_candidates(excerpt, objectives, args.top_k)
            candidates = [c for c in candidates if c["score"] >= args.minimum_score]
            record = {"source_path": rel, "source_sha256": entry["source_sha256"],
                      "block_sequence": block["sequence"], "text": excerpt,
                      "text_sha256": sha256(excerpt.encode("utf-8")),
                      "rights_status": status, "license": license_id,
                      "objective_candidates": candidates,
                      "alignment_status": "human_review_required" if candidates else "unmatched_review_required"}
            if candidates:
                for c in candidates:
                    routed[c["objective_id"]].append(record)
                report["routed_blocks"] += 1
            else:
                report["unmatched_blocks"] += 1
        report["volumes"].append(entry)

    supplemental = args.out / "supplemental"
    supplemental.mkdir(exist_ok=True)
    for objective_id, records in sorted(routed.items()):
        safe = re.sub(r"[^A-Za-z0-9._-]+", "-", objective_id).strip("-")
        lines = [f"# Supplemental material — {objective_id}", "",
                 "> Objective matches are machine-generated candidates. Teacher/editor approval is required before publication.", ""]
        for i, rec in enumerate(records, 1):
            lines += [f"## Candidate {i}", "",
                      f"- Source: `{rec['source_path']}`",
                      f"- Source SHA-256: `{rec['source_sha256']}`",
                      f"- Extracted block: {rec['block_sequence']}",
                      f"- Excerpt SHA-256: `{rec['text_sha256']}`",
                      f"- Rights: {rec['rights_status']} ({rec.get('license') or 'no license identifier'})",
                      f"- Alignment: {rec['alignment_status']}", "",
                      rec["text"], ""]
        (supplemental / f"{safe}.md").write_text("\n".join(lines), encoding="utf-8")

    (args.out / "unmatched-review.json").write_text(
        json.dumps({"note": "Unmatched material is retained for review, not discarded.",
                    "volumes": [v["path"] for v in report["volumes"] if v["processing"] == "processed_for_alignment"]},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    (args.out / "processing-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("rights_decisions", "blocks", "routed_blocks",
                                              "unmatched_blocks", "quarantined_volumes", "excluded_volumes")},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
