#!/usr/bin/env python3
"""Single fail-closed entry point for draft lesson packet assembly.

Future lesson builders must call this module rather than selecting Atom records
directly. This emits a draft packet only; it does not certify pedagogy or release
content for classroom use.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from scripts.validation.protocol_gate import (
    assert_active_pool_purity,
    collect_source_records,
    load_manifest,
    validate_inventory,
)


class LessonAssemblyBlocked(RuntimeError):
    """Raised when the protocol gate or requested Atom selection fails."""


def assemble_lesson_packet(
    requested_atom_ids: list[str],
    inventory_records: list[dict[str, Any]],
    manifest: dict[str, Any],
    lesson_id: str,
) -> dict[str, Any]:
    if not isinstance(lesson_id, str) or not lesson_id.strip():
        raise ValueError("lesson_id must be a non-empty string")
    if not requested_atom_ids:
        raise ValueError("At least one atom_id must be requested")
    if any(not isinstance(atom_id, str) or not atom_id.strip()
           for atom_id in requested_atom_ids):
        raise ValueError("requested_atom_ids must contain non-empty strings")
    if len(set(requested_atom_ids)) != len(requested_atom_ids):
        raise ValueError("Duplicate atom_id requested")

    gate = validate_inventory(inventory_records, manifest)
    if not gate["passed"]:
        raise LessonAssemblyBlocked(
            "Protocol gate failed; no packet emitted: " +
            "; ".join(gate["violations"])
        )

    manifest_by_id = manifest["by_id"]
    active_by_id = {str(record["id"]): record for record in gate["active_eligible"]}
    quarantined_ids = sorted(str(record["id"]) for record in gate["quarantined"])

    blocked = [atom_id for atom_id in requested_atom_ids
               if atom_id in set(quarantined_ids)]
    if blocked:
        raise LessonAssemblyBlocked(
            f"Lesson assembly blocked: quarantined Atom IDs requested: {blocked}"
        )

    missing = [atom_id for atom_id in requested_atom_ids
               if atom_id not in active_by_id]
    if missing:
        raise KeyError(
            f"Lesson assembly blocked: unknown or ineligible Atom IDs requested: {missing}"
        )

    selected = [active_by_id[atom_id] for atom_id in requested_atom_ids]
    assert_active_pool_purity(selected, manifest_by_id)

    atoms = []
    for record in selected:
        atoms.append({
            "atom": {key: value for key, value in record.items()
                     if not key.startswith("_source_")},
            "provenance": {
                "source_path": record["_source_path"],
                "source_git_blob_sha1": record["_source_git_blob_sha1"],
                "catalogue_source": record["catalogue_source"],
            },
        })

    return {
        "packet_version": "1.0.0",
        "packet_status": "DRAFT_NOT_FOR_CLASSROOM_RELEASE",
        "lesson_id": lesson_id,
        "gate_telemetry": {
            "gate_run_passed": True,
            "manifest_version": manifest["metadata"]["manifest_version"],
            "excluded_ids": quarantined_ids,
            "source_inventory_count": gate["total_inventory"],
            "active_eligible_count": gate["active_eligible_count"],
            "quarantined_count": gate["quarantined_count"],
        },
        "selected_atom_ids": requested_atom_ids,
        "atoms": atoms,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atom-id", action="append", required=True,
                        help="Atom ID to include; repeat for multiple IDs")
    parser.add_argument("--lesson-id", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-root", type=Path, default=Path("atoms"))
    parser.add_argument("--manifest", type=Path,
                        default=Path("governance/protocol_quarantine_manifest.json"))
    args = parser.parse_args()

    manifest = load_manifest(args.manifest)
    inventory = collect_source_records(args.source_root)
    packet = assemble_lesson_packet(args.atom_id, inventory, manifest, args.lesson_id)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    print(json.dumps({
        "packet_written": str(args.output),
        "lesson_id": packet["lesson_id"],
        "selected_atom_ids": packet["selected_atom_ids"],
        "gate_telemetry": packet["gate_telemetry"],
        "packet_status": packet["packet_status"],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
