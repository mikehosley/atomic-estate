#!/usr/bin/env python3
"""Deterministically rebuild the dated Atom address index from source records."""
from __future__ import annotations
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[2]
ATOM_ROOT = ROOT / "atoms"

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    output_path = args.output if args.output.is_absolute() else ROOT / args.output
    records, failures = [], []
    for path in sorted(ATOM_ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        raw = path.read_text(encoding="utf-8")
        match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", raw, re.S)
        if not match:
            failures.append({"path": rel, "error": "frontmatter_missing"})
            continue
        try:
            meta = yaml.safe_load(match.group(1))
        except yaml.YAMLError as exc:
            failures.append({"path": rel, "error": "yaml_parse_error", "detail": str(exc)})
            continue
        if not isinstance(meta, dict):
            failures.append({"path": rel, "error": "frontmatter_not_mapping"})
            continue
        required = ("id", "parent", "level", "family", "mode", "mode_basis",
                    "separation", "catalogue_source")
        missing = [key for key in required if not meta.get(key)]
        if missing:
            failures.append({"path": rel, "error": "required_fields_missing", "fields": missing})
            continue
        records.append({key: meta[key] for key in required})
    ids = [str(x["id"]) for x in records]
    duplicates = sorted({x for x in ids if ids.count(x) > 1})
    if duplicates:
        failures.append({"error": "duplicate_atom_ids", "ids": duplicates})
    if failures:
        print(json.dumps({"record_count": len(records), "failure_count": len(failures),
                          "failures": failures[:100]}, ensure_ascii=False, indent=2))
        return 1
    by_source, by_family, by_level, by_separation = (Counter() for _ in range(4))
    by_mode_basis = defaultdict(Counter)
    basis_totals = Counter()
    for x in records:
        by_source[x["catalogue_source"]] += 1
        by_family[x["family"]] += 1
        by_level[x["level"]] += 1
        by_separation[x["separation"]] += 1
        by_mode_basis[x["mode"]][x["mode_basis"]] += 1
        basis_totals[x["mode_basis"]] += 1
    output = {
        "index": "Skills Bank — Atom Address Index (source-tree rebuild)",
        "assembled": "2026-12-17",
        "purpose": "Deterministic address index rebuilt from all source-native Markdown Atom frontmatter; one row per canonical Atom ID.",
        "builder_script": "scripts/validation/rebuild_atom_address_index.py",
        "expected_total": len(records),
        "counts": {
            "total": len(records),
            "by_source": dict(sorted(by_source.items())),
            "by_family": dict(sorted(by_family.items())),
            "by_level": dict(sorted(by_level.items())),
            "by_mode_with_basis": {k: dict(sorted(v.items())) for k, v in sorted(by_mode_basis.items())},
            "by_separation": dict(sorted(by_separation.items())),
            "mode_basis_totals": dict(sorted(basis_totals.items()))
        },
        "parse_failures": [],
        "records": sorted(records, key=lambda x: str(x["id"]))
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    try:
        output_label = output_path.relative_to(ROOT).as_posix()
    except ValueError:
        output_label = str(output_path)
    print(json.dumps({"records": len(records), "unique_ids": len(set(ids)),
                      "by_source": output["counts"]["by_source"],
                      "output": output_label}, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
