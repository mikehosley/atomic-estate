#!/usr/bin/env python3
"""Rights-gated, provenance-preserving substrate processing pipeline.

Purgatory is a fail-closed holding state. Only complete human adjudications
can release a source into candidate extraction. This tool does not make legal
determinations or declare machine-suggested objective matches authoritative.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from substrate_extractors import extract_blocks
from substrate_registry import register_volume, write_registry

SUPPORTED = {".txt", ".md", ".rst", ".html", ".htm", ".pdf", ".docx",
             ".xlsx", ".xlsm", ".pptx", ".png", ".jpg", ".jpeg",
             ".tif", ".tiff", ".bmp"}
APPROVED = {"JUDGED_APPROVED", "JUDGED_CONDITIONAL"}
RESTRICTED = {"JUDGED_RESTRICTED"}
VALID = APPROVED | RESTRICTED
TOKEN = re.compile(r"[a-z0-9][a-z0-9'-]{1,}", re.I)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract(path: Path) -> list[dict]:
    return extract_blocks(path)


def terms(text: str) -> set[str]:
    return {token.lower() for token in TOKEN.findall(text)}


def objective_candidates(text: str, objectives: list[dict], limit: int) -> list[dict]:
    source_terms = terms(text)
    scored = []
    for objective in objectives:
        description = " ".join(str(objective.get(key, "")) for key in
                               ("code", "title", "description", "keywords"))
        target_terms = terms(description)
        overlap = source_terms & target_terms
        if target_terms and overlap:
            scored.append({
                "objective_id": objective["id"],
                "score": round(len(overlap) / len(target_terms), 4),
                "matched_terms": sorted(overlap)
            })
    return sorted(scored, key=lambda item: (-item["score"], item["objective_id"]))[:limit]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def adjudication_error(decision: dict) -> str | None:
    required = ("judge_id", "decision_id", "decided_at", "rationale", "evidence", "rights_status")
    missing = [field for field in required if not decision.get(field)]
    if missing:
        return "missing adjudication fields: " + ", ".join(missing)
    rights_status = decision.get("rights_status")
    allowed_rights = {"public_domain", "open_license", "licensed_internal", "restricted"}
    if rights_status not in allowed_rights:
        return "rights_status must be one of: " + ", ".join(sorted(allowed_rights))
    if decision.get("status") == "JUDGED_RESTRICTED" and rights_status != "restricted":
        return "restricted adjudication requires rights_status=restricted"
    if decision.get("status") in APPROVED and rights_status == "restricted":
        return "approved adjudication cannot carry rights_status=restricted"
    if decision.get("status") == "JUDGED_CONDITIONAL" and not decision.get("conditions"):
        return "conditional approval requires explicit conditions"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", required=True, type=Path)
    parser.add_argument("--rights", required=True, type=Path,
                        help="Human adjudication register keyed by source-relative path")
    parser.add_argument("--objectives", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--minimum-score", type=float, default=0.12)
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()

    rights, objectives = load_json(args.rights), load_json(args.objectives)
    if not isinstance(rights, dict) or not isinstance(objectives, list):
        raise SystemExit("Rights register must be an object and objectives an array.")
    if not args.sources.is_dir():
        raise SystemExit(f"Source directory does not exist: {args.sources}")
    source_root, output_root = args.sources.resolve(), args.out.resolve()
    if output_root == source_root or source_root in output_root.parents:
        raise SystemExit("Output must be separate from and outside the source tree.")
    for objective in objectives:
        if not isinstance(objective, dict) or not objective.get("id"):
            raise SystemExit("Every objective requires a stable id.")

    args.out.mkdir(parents=True, exist_ok=True)
    purgatory = []
    substrate_records, anchor_records, extracted_records = [], [], []
    routed = defaultdict(list)
    unmatched = []
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_root": str(source_root),
        "volumes": [],
        "counts": {"inventoried": 0, "supported": 0, "processed": 0,
                   "purgatory": 0, "excluded": 0, "unsupported": 0,
                   "blocks": 0, "routed_blocks": 0, "unmatched_blocks": 0}
    }

    # Inventory every file, including unsupported formats and unadjudicated files.
    files = sorted(path for path in args.sources.rglob("*") if path.is_file())
    for path in files:
        relative = path.relative_to(args.sources).as_posix()
        raw = path.read_bytes()
        digest = sha256(raw)
        report["counts"]["inventoried"] += 1
        decision = rights.get(relative, {})
        if not isinstance(decision, dict):
            decision = {}
        status = decision.get("status", "PURGATORY")
        entry = {
            "path": relative, "source_sha256": digest, "rights_status": status,
            "decision_id": decision.get("decision_id"),
            "judge_id": decision.get("judge_id"),
            "decided_at": decision.get("decided_at"),
            "rights_evidence": decision.get("evidence"),
            "conditions": decision.get("conditions", [])
        }

        if status not in VALID:
            entry.update({"state": "PURGATORY",
                          "hold_reason": "no valid human adjudication; missing, pending, or unrecognized status"})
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
            entry.update({"state": "ADAPTER_REQUIRED",
                          "hold_reason": "unsupported format; source retained, no extraction attempted"})
            purgatory.append(entry)
            report["counts"]["unsupported"] += 1
            report["counts"]["purgatory"] += 1
            report["volumes"].append(entry)
            continue

        try:
            blocks = extract(path)
            if not blocks:
                raise ValueError(
                    "extractor returned no instructional text; empty or image-only sources "
                    "require a verified OCR/layout adapter and human review"
                )
        except Exception as exc:
            entry.update({"state": "PURGATORY", "hold_reason": "extraction failure: " + str(exc)})
            purgatory.append(entry)
            report["counts"]["purgatory"] += 1
            report["volumes"].append(entry)
            continue

        try:
            substrate_record, volume_anchors, volume_blocks = register_volume(
                path, relative, digest, blocks, decision, args.out)
        except Exception as exc:
            entry.update({"state": "PURGATORY", "hold_reason": "snapshot or anchor registration failure: " + str(exc)})
            purgatory.append(entry)
            report["counts"]["purgatory"] += 1
            report["volumes"].append(entry)
            continue

        substrate_records.append(substrate_record)
        anchor_records.extend(volume_anchors)
        extracted_records.extend(volume_blocks)
        report["counts"]["supported"] += 1
        report["counts"]["processed"] += 1
        report["counts"]["blocks"] += len(blocks)
        entry.update({"state": "PROCESSED_CANDIDATES", "block_count": len(blocks),
                      "substrate_id": substrate_record["substrate_id"],
                      "anchor_count": len(volume_anchors)})

        for block in blocks:
            excerpt = block["text"]
            candidates = [candidate for candidate in
                          objective_candidates(excerpt, objectives, args.top_k)
                          if candidate["score"] >= args.minimum_score]
            record = {
                "source_path": relative, "source_sha256": digest,
                "block_sequence": block["sequence"],
                "location": block.get("location", {}),
                "extraction_method": block.get("extraction_method"),
                "text": excerpt,
                "text_sha256": sha256(excerpt.encode("utf-8")),
                "rights_status": status,
                "decision_id": decision["decision_id"],
                "judge_id": decision["judge_id"],
                "conditions": decision.get("conditions", []),
                "objective_candidates": candidates,
                "alignment_status": "human_review_required" if candidates else "unmatched_review_required"
            }
            if candidates:
                for candidate in candidates:
                    routed[candidate["objective_id"]].append(record)
                report["counts"]["routed_blocks"] += 1
            else:
                unmatched.append(record)
                report["counts"]["unmatched_blocks"] += 1
        report["volumes"].append(entry)

    write_registry(args.out, substrate_records, anchor_records, extracted_records)

    (args.out / "PURGATORY.json").write_text(
        json.dumps({"state": "PURGATORY", "generated_at": report["generated_at"],
                    "items": purgatory}, ensure_ascii=False, indent=2), encoding="utf-8")

    supplemental = args.out / "supplemental"
    supplemental.mkdir(exist_ok=True)
    for objective_id, records in sorted(routed.items()):
        safe_name = re.sub(r"[^A-Za-z0-9._-]+", "-", objective_id).strip("-")
        lines = [
            f"# Supplemental candidates — {objective_id}", "",
            "> Suggested alignment only. Teacher/editor approval is required before lesson publication.", ""
        ]
        for index, record in enumerate(records, 1):
            lines.extend([
                f"## Candidate {index}", "",
                f"- Source: `{record['source_path']}`",
                f"- Source SHA-256: `{record['source_sha256']}`",
                f"- Block sequence: {record['block_sequence']}",
                f"- Source location: {json.dumps(record['location'], ensure_ascii=False)}",
                f"- Extractor: {record['extraction_method']}",
                f"- Excerpt SHA-256: `{record['text_sha256']}`",
                f"- Rights decision: {record['decision_id']} ({record['rights_status']})",
                f"- Judge: {record['judge_id']}",
                f"- Conditions: {json.dumps(record['conditions'], ensure_ascii=False)}",
                f"- Alignment: {record['alignment_status']}", "", record["text"], ""
            ])
        (supplemental / f"{safe_name}.md").write_text("\n".join(lines), encoding="utf-8")

    (args.out / "unmatched-review.json").write_text(
        json.dumps({"note": "Unmatched material remains eligible for review; it is not discarded.",
                    "items": unmatched}, ensure_ascii=False, indent=2), encoding="utf-8")
    (args.out / "processing-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report["counts"], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
