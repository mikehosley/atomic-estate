#!/usr/bin/env python3
"""Report-only inventory of Markdown Atom frontmatter and ASB-PACKET-1 presence.

This tool deliberately does not rewrite records or infer identifier aliases.
It is a discovery gate for the controlled Atom/Packet contract migration.
"""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[2]
ATOM_ROOT = ROOT / "atoms"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json-out", type=Path, help="Optional machine-readable report path")
    args = parser.parse_args()
    files = sorted(ATOM_ROOT.rglob("*.md")) if ATOM_ROOT.exists() else []
    counts = Counter()
    ids = defaultdict(list)
    rows = []
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        raw = path.read_text(encoding="utf-8")
        match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", raw, re.S)
        if not match:
            counts["missing_or_unparseable_frontmatter"] += 1
            rows.append({"path": rel, "error": "missing_or_unparseable_frontmatter"})
            continue
        try:
            meta = yaml.safe_load(match.group(1))
        except yaml.YAMLError as exc:
            counts["yaml_parse_errors"] += 1
            rows.append({"path": rel, "error": "yaml_parse_error", "detail": str(exc)})
            continue
        if not isinstance(meta, dict):
            counts["non_mapping_frontmatter"] += 1
            rows.append({"path": rel, "error": "frontmatter_not_mapping"})
            continue
        atom_id = meta.get("atom_id")
        legacy_id = meta.get("id")
        if atom_id:
            counts["atom_id_field_present"] += 1
            ids[str(atom_id)].append(rel)
        if legacy_id:
            counts["id_field_present"] += 1
            ids[str(legacy_id)].append(rel)
        if not atom_id and not legacy_id:
            counts["missing_identifier_field"] += 1
        header = meta.get("packet_header")
        if isinstance(header, dict):
            counts["packet_header_present"] += 1
            if header.get("format") == "ASB-PACKET-1":
                counts["packet_header_format_asb_packet_1"] += 1
            else:
                counts["packet_header_wrong_or_missing_format"] += 1
        else:
            counts["packet_header_missing_or_not_mapping"] += 1
        rows.append({
            "path": rel,
            "atom_id": atom_id,
            "id": legacy_id,
            "packet_header_present": isinstance(header, dict),
            "packet_format": header.get("format") if isinstance(header, dict) else None,
        })
    duplicates = {key: paths for key, paths in ids.items() if len(paths) > 1}
    report = {
        "scope": "atoms/**/*.md",
        "files_scanned": len(files),
        "counts": dict(sorted(counts.items())),
        "duplicate_identifier_values": duplicates,
        "records": rows,
        "limitations": [
            "Report-only: does not infer whether id or atom_id is canonical.",
            "Does not mutate files or validate the complete ASB-PACKET-1 field contract.",
            "Does not yet validate prerequisite/routing foreign keys or substance hashes.",
            "A repeated identifier across distinct identifier fields is reported conservatively pending identity ruling."
        ],
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered, encoding="utf-8")
    print(json.dumps({"files_scanned": len(files), "counts": report["counts"],
                      "duplicate_identifier_values": len(duplicates)}, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
