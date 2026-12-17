#!/usr/bin/env python3
"""Create a read-only Cambridge -> SCSA candidate projection from the preserved A11 crosswalk.

The source A11 bridge is SCSA -> Cambridge. This script indexes its existing
role=coverage pairs in the opposite direction for review; it does not infer
reciprocal verification or copy official curriculum wording.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def project(source: dict, source_path: str, source_blob_sha: str) -> dict:
    rows = source.get("spine_rows")
    if not isinstance(rows, list):
        raise ValueError("source crosswalk has no spine_rows array")

    candidates, orientation, unmapped = [], [], []
    verdict_counts = {}

    for row_index, row in enumerate(rows):
        verdict = row.get("verdict")
        verdict_counts[verdict] = verdict_counts.get(verdict, 0) + 1
        objectives = row.get("cambridge_objectives") or []
        covered = [item for item in objectives if item.get("role") == "coverage"]
        nearest = [item for item in objectives if item.get("role") == "nearest"]
        difference_types = sorted({item.get("type") for item in row.get("differences", []) if item.get("type")})

        if verdict == "NOT_CARRIED" and covered:
            raise ValueError(f"{row.get('scsa_code')} is NOT_CARRIED but has coverage objectives")
        if verdict == "CARRIED" and not covered:
            raise ValueError(f"{row.get('scsa_code')} is CARRIED but has no coverage objective")
        if verdict == "PARTIAL" and not covered:
            raise ValueError(f"{row.get('scsa_code')} is PARTIAL but has no coverage objective")

        for objective in covered:
            code = objective["code"]
            candidates.append({
                "candidate_id": f"CAMBRIDGE-0058:{code}__SCSA-WA:{row['scsa_code']}",
                "source": {
                    "framework_id": "CAMBRIDGE-PRIMARY-0058",
                    "external_code": code,
                    "stage": objective.get("stage")
                },
                "target": {
                    "framework_id": "SCSA-WA-Y1-12-SPINE",
                    "external_code": row["scsa_code"],
                    "year": row.get("year"),
                    "family": row.get("family"),
                    "strand": row.get("strand"),
                    "sub_strand": row.get("sub_strand")
                },
                "relationship_kind": (
                    "direct_correspondence_candidate"
                    if row.get("carry_state") == "CARRIED_VERIFIED"
                    else "partial_correspondence_candidate"
                ),
                "mapping_status": "candidate_requires_directional_review",
                "source_role": "coverage",
                "stage_offset": objective.get("stage_offset"),
                "a11_source_verdict": verdict,
                "a11_source_carry_state": row.get("carry_state"),
                "difference_types": difference_types,
                "source_row_index": row_index,
                "source_crosswalk": source_path,
                "source_crosswalk_git_blob_sha": source_blob_sha
            })

        if nearest:
            orientation.append({
                "scsa_code": row["scsa_code"],
                "year": row.get("year"),
                "nearest_cambridge_objectives": [
                    {"code": item["code"], "stage": item.get("stage"),
                     "stage_offset": item.get("stage_offset")}
                    for item in nearest
                ],
                "a11_source_verdict": verdict,
                "difference_types": difference_types,
                "source_row_index": row_index,
                "source_crosswalk": source_path,
                "source_crosswalk_git_blob_sha": source_blob_sha,
                "status": "orientation_only_not_coverage"
            })

        if not covered:
            unmapped.append({
                "scsa_code": row["scsa_code"],
                "year": row.get("year"),
                "family": row.get("family"),
                "carry_state": row.get("carry_state"),
                "verdict": verdict,
                "difference_types": difference_types,
                "nearest_cambridge_codes": [item["code"] for item in nearest],
                "source_row_index": row_index,
                "source_crosswalk": source_path,
                "source_crosswalk_git_blob_sha": source_blob_sha
            })

    pairs = {(item["source"]["external_code"], item["target"]["external_code"])
             for item in candidates}
    if len(pairs) != len(candidates):
        raise ValueError("duplicate Cambridge/SCSA candidate pair")

    return {
        "metadata": {
            "projection_id": "CAMBRIDGE-0058-TO-SCSA-WA-A11-PROJECTION-2026-12-17",
            "status": "CANDIDATE_PROJECTION_NOT_VERIFIED",
            "original_crosswalk_direction": "SCSA-WA-to-Cambridge-Primary-0058",
            "projection_direction": "Cambridge-Primary-0058-to-SCSA-WA",
            "projection_rule": (
                "Index only A11 entries whose Cambridge objective role is coverage. "
                "Preserve partial/full carry state and source row provenance. "
                "Do not promote reverse-direction candidates to verified mappings."
            ),
            "source_crosswalk": source_path,
            "source_crosswalk_git_blob_sha": source_blob_sha,
            "source_rows": len(rows),
            "candidate_relationships": len(candidates),
            "unique_pairs": len(pairs),
            "fully_carried_candidates": sum(
                item["a11_source_carry_state"] == "CARRIED_VERIFIED" for item in candidates
            ),
            "partial_candidates": sum(
                item["a11_source_carry_state"] == "CARRIED_PARTIAL" for item in candidates
            ),
            "orientation_only_references": len(orientation),
            "unmapped_scsa_rows": len(unmapped),
            "original_a11_verdicts": verdict_counts,
            "scope": (
                "Only SCSA Years 1-6 rows with Cambridge 0058 coverage entries produce candidates. "
                "SCSA Years 7-10 and no-fit rows remain explicitly unmapped; nearest objectives "
                "are orientation only."
            ),
            "copyright_handling": (
                "Official objective and SCSA statement text is not duplicated here; resolve "
                "source_row_index against the preserved A11 crosswalk."
            )
        },
        "candidate_relationships": candidates,
        "orientation_only": orientation,
        "unmapped_scsa_rows": unmapped
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source-blob-sha", required=True)
    args = parser.parse_args()

    source = json.loads(args.source.read_text(encoding="utf-8"))
    result = project(source, args.source.as_posix(), args.source_blob_sha)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["metadata"], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
