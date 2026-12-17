#!/usr/bin/env python3
"""Audit source-native Atoms, catalogue references, mirrors, and packet readiness.

Report-only for content: never rewrites Atom records, creates aliases, or
infers missing packet fields. Hard source-integrity failures return non-zero.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
ATOM_ROOT = ROOT / "atoms"
CANONICAL_ROOT = ROOT / "canonical" / "scsa_y1_9"
CATALOGUE_ROOT = ROOT / "catalogue"
INDEX_PATH = ROOT / "index" / "rebuild-atom-address-index-2026-12-13.json"
REQUIRED_FRONTMATTER = ("id", "parent", "level", "family", "mode", "mode_basis",
                        "separation", "catalogue_source")

def read_frontmatter(path: Path):
    raw = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", raw, re.S)
    if not match:
        raise ValueError("missing_or_unparseable_frontmatter")
    meta = yaml.safe_load(match.group(1))
    if not isinstance(meta, dict):
        raise ValueError("frontmatter_not_mapping")
    return meta, raw

def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    counts = Counter()
    errors, warnings, rows = [], [], []
    by_id = defaultdict(list)
    source_files = sorted(ATOM_ROOT.rglob("*.md")) if ATOM_ROOT.exists() else []
    catalogue_files = {p.name: p for p in CATALOGUE_ROOT.iterdir() if p.is_file()} if CATALOGUE_ROOT.exists() else {}
    catalogue_json = defaultdict(list)
    for name, path in catalogue_files.items():
        if path.suffix.lower() == ".json":
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    for record in data:
                        if isinstance(record, dict) and record.get("id"):
                            catalogue_json[str(record["id"])].append((name, record))
            except Exception as exc:
                errors.append({"path": path.relative_to(ROOT).as_posix(),
                               "error": "catalogue_json_parse_error", "detail": str(exc)})
    for path in source_files:
        rel = path.relative_to(ROOT).as_posix()
        try:
            meta, raw = read_frontmatter(path)
        except Exception as exc:
            counts["frontmatter_errors"] += 1
            errors.append({"path": rel, "error": str(exc)})
            continue
        atom_id = meta.get("id") or meta.get("atom_id")
        if not atom_id:
            counts["missing_id"] += 1
            errors.append({"path": rel, "error": "missing_canonical_id"})
        else:
            by_id[str(atom_id)].append(rel)
            counts["canonical_id_present"] += 1
        if meta.get("id") and meta.get("atom_id") and meta["id"] != meta["atom_id"]:
            errors.append({"path": rel, "error": "id_atom_id_disagreement"})
        missing = [key for key in REQUIRED_FRONTMATTER if not meta.get(key)]
        if missing:
            counts["required_frontmatter_gaps"] += len(missing)
            errors.append({"path": rel, "error": "required_frontmatter_gaps", "fields": missing})
        source_ref = meta.get("catalogue_source")
        if source_ref:
            source_name = Path(str(source_ref).split(" — ", 1)[0]).name
            if source_name not in catalogue_files:
                counts["unresolved_catalogue_source"] += 1
                warnings.append({"path": rel, "error": "catalogue_source_not_in_repository",
                                 "catalogue_source": source_ref,
                                 "disposition": "external_or_missing_source_reference; production provenance hold"})
            else:
                counts["catalogue_source_resolved"] += 1
        header = meta.get("packet_header")
        if isinstance(header, dict) and header.get("format") == "ASB-PACKET-1":
            counts["packetized_source_record"] += 1
            missing_header = []
            for key in ("verification", "rests_on", "sequence", "priority_class",
                        "priority_basis", "review_by"):
                if not isinstance(header.get(key), (dict, str)):
                    missing_header.append(key)
            if missing_header:
                errors.append({"path": rel, "error": "incomplete_packet_header",
                               "fields": missing_header})
        else:
            counts["source_atoms_not_packetized"] += 1
        rows.append({"path": rel, "id": atom_id, "family": meta.get("family"),
                     "catalogue_source": source_ref,
                     "packetized": isinstance(header, dict) and header.get("format") == "ASB-PACKET-1",
                     "body_sha256": sha256(raw.split("---", 2)[-1])})
    duplicates = {key: paths for key, paths in by_id.items() if len(paths) > 1}
    for key, paths in duplicates.items():
        errors.append({"error": "duplicate_source_atom_id", "id": key, "paths": paths})
    counts["duplicate_source_atom_ids"] = len(duplicates)

    # Validate catalogue JSON records that explicitly point to a Markdown Atom.
    for atom_id, entries in catalogue_json.items():
        for catalogue_name, record in entries:
            atom_file = record.get("atom_file")
            if atom_file:
                target = ROOT / str(atom_file)
                if not target.is_file():
                    errors.append({"error": "catalogue_atom_file_missing", "id": atom_id,
                                   "catalogue": catalogue_name, "atom_file": atom_file})
                    counts["catalogue_atom_file_missing"] += 1
                else:
                    try:
                        target_meta, _ = read_frontmatter(target)
                        if str(target_meta.get("id") or target_meta.get("atom_id")) != atom_id:
                            errors.append({"error": "catalogue_atom_file_id_mismatch",
                                           "id": atom_id, "atom_file": atom_file})
                        else:
                            counts["catalogue_atom_file_verified"] += 1
                    except Exception as exc:
                        errors.append({"error": "catalogue_atom_file_frontmatter_error",
                                       "id": atom_id, "atom_file": atom_file, "detail": str(exc)})

    # The address index is a dated snapshot, not assumed to be the live registry.
    index_summary = {"present": INDEX_PATH.is_file()}
    if INDEX_PATH.is_file():
        try:
            idx = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
            records = idx.get("records", [])
            index_ids = {str(x.get("id")) for x in records if isinstance(x, dict) and x.get("id")}
            source_ids = set(by_id)
            index_summary.update({
                "assembled": idx.get("assembled"),
                "declared_total": idx.get("expected_total"),
                "records_total": len(records),
                "ids_missing_from_source_tree": sorted(index_ids - source_ids),
                "source_ids_absent_from_index_snapshot": sorted(source_ids - index_ids),
            })
        except Exception as exc:
            errors.append({"path": INDEX_PATH.relative_to(ROOT).as_posix(),
                           "error": "address_index_parse_error", "detail": str(exc)})

    # Canonical Y1-9 copies are a separate publication surface; report counts
    # without treating a matching ID across source and mirror as a duplicate.
    mirror_files = sorted(
        p for p in CANONICAL_ROOT.rglob("*.md")
        if p.relative_to(CANONICAL_ROOT).parts
        and p.relative_to(CANONICAL_ROOT).parts[0] in {f"y{i}" for i in range(1, 10)}
        and "records" in p.relative_to(CANONICAL_ROOT).parts
        and "superseded" not in p.relative_to(CANONICAL_ROOT).parts
    ) if CANONICAL_ROOT.exists() else []
    mirror_ids = defaultdict(list)
    for path in mirror_files:
        try:
            meta, _ = read_frontmatter(path)
            key = meta.get("id") or meta.get("atom_id")
            if key:
                mirror_ids[str(key)].append(path.relative_to(ROOT).as_posix())
        except Exception as exc:
            errors.append({"path": path.relative_to(ROOT).as_posix(),
                           "error": "canonical_mirror_frontmatter_error", "detail": str(exc)})
    mirror_duplicates = {key: paths for key, paths in mirror_ids.items() if len(paths) > 1}
    counts["canonical_y1_y9_mirror_files"] = len(mirror_files)
    counts["canonical_y1_y9_unique_ids"] = len(mirror_ids)
    counts["canonical_y1_y9_duplicate_ids"] = len(mirror_duplicates)
    for key, paths in mirror_duplicates.items():
        errors.append({"error": "duplicate_id_within_canonical_mirror", "id": key, "paths": paths})

    report = {
        "scope": {"source_atoms": "atoms/**/*.md",
                  "canonical_mirror": "canonical/scsa_y1_9/**/records/*.md",
                  "catalogues": "catalogue/*", "index_snapshot": "index/rebuild-atom-address-index-2026-12-13.json"},
        "counts": dict(sorted(counts.items())),
        "source_atom_files": len(source_files),
        "source_atom_unique_ids": len(by_id),
        "source_duplicate_ids": duplicates,
        "catalogue_json_records_by_id": len(catalogue_json),
        "address_index_snapshot": index_summary,
        "canonical_mirror_duplicate_ids": mirror_duplicates,
        "errors": errors,
        "warnings": warnings,
        "records": rows,
        "packet_policy": "Source Atom records may remain source-native; only ASB-PACKET-1 packet release requires a complete packet header.",
        "limitations": [
            "Free-text load-bearing prose is not promoted into foreign keys automatically.",
            "Catalogue markdown and source documents require semantic reconciliation beyond filename checks.",
            "Crosswalk mapping evidence and rights status are not certified by this Atom inventory.",
            "This audit does not certify private runtime, learner data, voice capture, delivery or authorization controls."
        ]
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered, encoding="utf-8")
    print(json.dumps({
        "source_atom_files": len(source_files),
        "source_atom_unique_ids": len(by_id),
        "canonical_mirror_files": len(mirror_files),
        "counts": report["counts"],
        "error_count": len(errors),
        "index_snapshot": index_summary
    }, ensure_ascii=False, indent=2))
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
