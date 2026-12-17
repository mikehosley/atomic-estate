#!/usr/bin/env python3
"""Fail-closed governance gate for source-native Atom protocol eligibility.

This is a validation/selection library. It does not mutate source records or
claim to be wired into a runtime lesson-assembly consumer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

FUSED = {"FUSED-EXEMPLAR", "FUSED-STATEMENT"}
QUARANTINED = {"QUARANTINED"}
REQUIRED_SOURCE_FIELDS = ("id", "parent", "level", "family", "mode",
                          "mode_basis", "separation", "catalogue_source")


def git_blob_sha1(data: bytes) -> str:
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data).hexdigest()


def load_manifest(path: Path) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("manifest_version") != "1.0.0":
        raise ValueError("Unsupported or missing manifest_version")
    if raw.get("default_fused_disposition") != "QUARANTINED":
        raise ValueError("default_fused_disposition must be QUARANTINED")
    entries = raw.get("records")
    if not isinstance(entries, list):
        raise ValueError("manifest records must be a list")
    by_id: dict[str, Any] = {}
    for entry in entries:
        atom_id = entry.get("atom_id")
        if not isinstance(atom_id, str) or not atom_id:
            raise ValueError("manifest entry missing atom_id")
        if atom_id in by_id:
            raise ValueError(f"Duplicate manifest atom_id: {atom_id}")
        if entry.get("protocol_status") not in QUARANTINED:
            raise ValueError(f"{atom_id}: fused record must remain QUARANTINED")
        if not entry.get("reason") or not entry.get("treatment_track"):
            raise ValueError(f"{atom_id}: reason and treatment_track are required")
        if not isinstance(entry.get("exemplar_links"), list):
            raise ValueError(f"{atom_id}: exemplar_links must be a list")
        by_id[atom_id] = entry
    return {"metadata": raw, "by_id": by_id}


def read_source_record(path: Path) -> tuple[dict[str, Any], bytes]:
    data = path.read_bytes()
    text = data.decode("utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", text, re.S)
    if not match:
        raise ValueError(f"{path}: missing/unparseable YAML frontmatter")
    meta = yaml.safe_load(match.group(1))
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: frontmatter is not a mapping")
    return meta, data


def collect_source_records(root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in sorted(root.rglob("*.md")):
        meta, data = read_source_record(path)
        missing = [key for key in REQUIRED_SOURCE_FIELDS if not meta.get(key)]
        if missing:
            raise ValueError(f"{path}: required source fields missing: {missing}")
        row = {key: meta[key] for key in REQUIRED_SOURCE_FIELDS}
        row["_source_path"] = path.relative_to(root.parent).as_posix()
        row["_source_git_blob_sha1"] = git_blob_sha1(data)
        rows.append(row)
    ids = [str(row["id"]) for row in rows]
    duplicates = sorted({atom_id for atom_id in ids if ids.count(atom_id) > 1})
    if duplicates:
        raise ValueError(f"Duplicate source Atom IDs: {duplicates}")
    return rows


def is_active_eligible(record: dict[str, Any],
                       manifest_by_id: dict[str, Any]) -> tuple[bool, str]:
    atom_id = str(record.get("id") or record.get("atom_id") or "")
    if not atom_id:
        return False, "missing_atom_id"
    if record.get("separation") in FUSED:
        entry = manifest_by_id.get(atom_id)
        if entry is None:
            return False, f"fused_without_manifest_entry:{atom_id}"
        return False, f"quarantined:{entry['protocol_status']}"
    entry = manifest_by_id.get(atom_id)
    if entry and entry.get("protocol_status") in QUARANTINED:
        return False, f"quarantined:{entry['protocol_status']}"
    return True, "eligible"



def assert_active_pool_purity(active_pool: list[dict[str, Any]],
                              manifest_by_id: dict[str, Any]) -> None:
    """Raise if any record fails the same eligibility predicate used by the gate."""
    for record in active_pool:
        eligible, reason = is_active_eligible(record, manifest_by_id)
        if not eligible:
            atom_id = record.get("id") or record.get("atom_id") or "<missing>"
            raise AssertionError(f"Active-pool purity violation: {atom_id} ({reason})")


def validate_inventory(records: list[dict[str, Any]],
                       manifest: dict[str, Any]) -> dict[str, Any]:
    metadata, by_id = manifest["metadata"], manifest["by_id"]
    violations: list[str] = []
    source_by_id: dict[str, dict[str, Any]] = {}
    for record in records:
        atom_id = str(record.get("id", ""))
        if not atom_id:
            violations.append("inventory_record_missing_id")
            continue
        if atom_id in source_by_id:
            violations.append(f"duplicate_inventory_atom_id:{atom_id}")
        source_by_id[atom_id] = record

        # Every inventory row must still identify the exact source file and bytes
        # from which it was collected. This catches in-memory ID/metadata tampering.
        source_path_value = record.get("_source_path")
        expected_blob = record.get("_source_git_blob_sha1")
        if not isinstance(source_path_value, str) or not source_path_value:
            violations.append(f"inventory_source_path_missing:{atom_id}")
            continue
        source_path = Path(source_path_value)
        if not source_path.is_file():
            violations.append(f"inventory_source_file_missing:{atom_id}:{source_path_value}")
            continue
        try:
            source_meta, source_bytes = read_source_record(source_path)
            if str(source_meta.get("id")) != atom_id:
                violations.append(f"inventory_source_id_mismatch:{atom_id}:{source_meta.get('id')}")
            if git_blob_sha1(source_bytes) != expected_blob:
                violations.append(f"inventory_source_hash_mismatch:{atom_id}")
            for field in REQUIRED_SOURCE_FIELDS:
                if record.get(field) != source_meta.get(field):
                    violations.append(f"inventory_source_metadata_mismatch:{atom_id}:{field}")
        except Exception as exc:
            violations.append(f"inventory_source_read_error:{atom_id}:{exc}")

    fused_by_id = {
        atom_id: record for atom_id, record in source_by_id.items()
        if record.get("separation") in FUSED
    }

    expected_total = metadata.get("baseline_total_records")
    if expected_total != len(records):
        violations.append(f"inventory_count_mismatch:expected={expected_total}:actual={len(records)}")
    if set(fused_by_id) != set(by_id):
        violations.append("manifest_fused_id_set_mismatch:" +
                          f"missing={sorted(set(fused_by_id)-set(by_id))}:" +
                          f"unexpected={sorted(set(by_id)-set(fused_by_id))}")

    for atom_id, entry in by_id.items():
        source = source_by_id.get(atom_id)
        if source is None:
            violations.append(f"manifest_source_missing:{atom_id}")
            continue
        for field in REQUIRED_SOURCE_FIELDS:
            if source.get(field) != entry.get(field):
                violations.append(f"source_metadata_mismatch:{atom_id}:{field}")
        source_path = Path(entry.get("source_path", ""))
        if not source_path.is_file():
            violations.append(f"source_path_missing:{atom_id}:{entry.get('source_path')}")
            continue
        try:
            source_meta, source_bytes = read_source_record(source_path)
            if str(source_meta.get("id")) != atom_id:
                violations.append(f"source_file_id_mismatch:{atom_id}")
            if git_blob_sha1(source_bytes) != entry.get("source_git_blob_sha1"):
                violations.append(f"source_blob_changed:{atom_id}")
            for field in REQUIRED_SOURCE_FIELDS:
                if source_meta.get(field) != entry.get(field):
                    violations.append(f"source_file_metadata_mismatch:{atom_id}:{field}")
        except Exception as exc:
            violations.append(f"source_read_error:{atom_id}:{exc}")

        for link in entry.get("exemplar_links", []):
            if not isinstance(link, str) or not link.strip():
                violations.append(f"invalid_exemplar_link:{atom_id}")
            elif not Path(link).is_file():
                violations.append(f"unresolved_exemplar_link:{atom_id}:{link}")

    active, quarantined = [], []
    for record in records:
        eligible, reason = is_active_eligible(record, by_id)
        (active if eligible else quarantined).append(record)
        if record["separation"] in FUSED and eligible:
            violations.append(f"fused_record_entered_active_pool:{record['id']}")
    return {
        "passed": not violations,
        "total_inventory": len(records),
        "fused_count": len(fused_by_id),
        "active_eligible_count": len(active),
        "quarantined_count": len(quarantined),
        "violations": violations,
        "active_eligible": active,
        "quarantined": quarantined,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=Path("atoms"))
    parser.add_argument("--manifest", type=Path,
                        default=Path("governance/protocol_quarantine_manifest.json"))
    args = parser.parse_args()
    manifest = load_manifest(args.manifest)
    records = collect_source_records(args.source_root)
    result = validate_inventory(records, manifest)
    printable = {k: v for k, v in result.items()
                 if k not in {"active_eligible", "quarantined"}}
    print(json.dumps(printable, ensure_ascii=False, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
