#!/usr/bin/env python3
"""Build a read-only native identity index from existing Atomic Estate sources.

This script does not rewrite, rename, normalize, or copy source records. It
records native IDs and SHA-256 hashes of the source files that carry them.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
ATOM_ROOT = ROOT / "canonical" / "atoms" / "cambridge_k6"
WA_SPINE = ROOT / "canonical" / "spine" / "wa-load-bearing-spine-skeleton-2026-12-05.json"
CAMBRIDGE_FRAME = ROOT / "canonical" / "crosswalk" / "cambridge-0058-framework-base-2026-12-15.json"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def source_commit() -> str:
    value = os.environ.get("GITHUB_SHA")
    if value:
        return value
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
    ).strip()


def commit_timestamp() -> str:
    value = subprocess.check_output(
        ["git", "show", "-s", "--format=%cI", "HEAD"], cwd=ROOT, text=True
    ).strip()
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return parsed.astimezone().isoformat()


def add_source_file(source_files: list[dict[str, Any]], path: Path, role: str, count: int) -> None:
    source_files.append({
        "path": path.relative_to(ROOT).as_posix(),
        "sha256": sha256_file(path),
        "role": role,
        "record_count": count,
    })


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "v2" / "adapters" / "native-entity-index.json",
        help="output JSON path",
    )
    args = parser.parse_args()

    if not ATOM_ROOT.exists():
        print(f"ERROR: missing canonical atom directory: {ATOM_ROOT}", file=sys.stderr)
        return 1
    if not WA_SPINE.exists() or not CAMBRIDGE_FRAME.exists():
        print("ERROR: one or more authoritative standard source files are missing", file=sys.stderr)
        return 1

    atom_ids: set[str] = set()
    source_files: list[dict[str, Any]] = []
    errors: list[str] = []

    for path in sorted(ATOM_ROOT.rglob("*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            atom_id = record.get("atom_id")
            if not isinstance(atom_id, str) or not atom_id.strip():
                errors.append(f"{path.relative_to(ROOT)} has no declared atom_id")
                continue
            if atom_id in atom_ids:
                errors.append(f"duplicate canonical atom_id: {atom_id}")
                continue
            atom_ids.add(atom_id)
            add_source_file(source_files, path, "canonical_cambridge_atom", 1)
        except Exception as exc:
            errors.append(f"cannot parse {path.relative_to(ROOT)}: {exc}")

    try:
        wa_records = json.loads(WA_SPINE.read_text(encoding="utf-8"))
        cambridge = json.loads(CAMBRIDGE_FRAME.read_text(encoding="utf-8"))
        wa_ids = {
            f"SCSA-WA:{row['code']}"
            for row in wa_records
            if isinstance(row.get("code"), str) and row["code"]
        }
        cambridge_ids = {
            f"CAMBRIDGE-0058:{row['code']}"
            for row in cambridge.get("objectives", [])
            if isinstance(row.get("code"), str) and row["code"]
        }
        standard_ids = wa_ids | cambridge_ids
        if len(standard_ids) != len(wa_ids) + len(cambridge_ids):
            errors.append("duplicate namespaced standard identity across authority inputs")
        add_source_file(source_files, WA_SPINE, "scsa_wa_standard_spine", len(wa_ids))
        add_source_file(source_files, CAMBRIDGE_FRAME, "cambridge_0058_standard_framework", len(cambridge_ids))
    except Exception as exc:
        errors.append(f"cannot parse standard source files: {exc}")
        standard_ids = set()

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    index = {
        "index_version": "2.0.0-dev.1",
        "source_commit": source_commit(),
        "generated_at": commit_timestamp(),
        "canonical_atom_ids": sorted(atom_ids),
        "native_standard_ids": sorted(standard_ids),
        "source_files": sorted(source_files, key=lambda item: item["path"]),
    }

    output = args.output if args.output.is_absolute() else ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"INDEX WRITTEN: {output.relative_to(ROOT)}")
    print(f"CANONICAL ATOMS: {len(atom_ids)}")
    print(f"NATIVE STANDARDS: {len(standard_ids)}")
    print(f"SOURCE FILES HASHED: {len(source_files)}")
    print(f"SOURCE COMMIT: {index['source_commit']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
