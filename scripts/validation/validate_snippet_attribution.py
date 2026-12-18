#!/usr/bin/env python3
"""Validate first-class snippet records and preserve legacy author codes opaquely."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCHEMA = ROOT / "governance/schemas/snippet.schema.json"
DEFAULT_RECORDS = ROOT / "governance/snippets"

def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def validate_snippet(record: dict, schema: dict, source: str = "<record>") -> None:
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(record)
    attribution = record["attribution"]
    state = attribution["assessment_state"]
    assertions = attribution.get("assertions", [])
    legacy_refs = attribution.get("legacy_author_refs", [])
    verified_legacy_refs = [item for item in legacy_refs if item.get("semantic_status") == "verified"]
    if state == "attributed" and not (assertions or verified_legacy_refs):
        raise ValueError(f"{source}: attributed state requires an attribution assertion or a semantically verified legacy author reference")
    if state == "unattributed" and (assertions or legacy_refs):
        raise ValueError(f"{source}: unattributed state cannot carry author assertions or legacy author codes")
    if state == "unknown" and (assertions or verified_legacy_refs):
        raise ValueError(f"{source}: unknown state cannot carry resolved author assertions or verified legacy codes")
    if state == "disputed" and not attribution.get("assessment_note") and not attribution.get("evidence_refs"):
        raise ValueError(f"{source}: disputed attribution requires an assessment note or evidence reference")
    # The legacy code is intentionally opaque. Exact string value is preserved.
    for index, legacy in enumerate(legacy_refs, 1):
        if not isinstance(legacy.get("code_value"), str) or not legacy["code_value"]:
            raise ValueError(f"{source}: legacy_author_refs[{index}] must preserve a non-empty string code_value")
        if not legacy.get("system_namespace"):
            raise ValueError(f"{source}: legacy_author_refs[{index}] requires system_namespace")
    # A snippet must not identify itself using a legacy author code.
    snippet_id = record["snippet_id"]
    for legacy in legacy_refs:
        if legacy["code_value"] == snippet_id:
            raise ValueError(f"{source}: legacy author code must not be reused as snippet_id")

def validate_paths(schema_path: Path, paths: list[Path]) -> int:
    schema = load_json(schema_path)
    Draft202012Validator.check_schema(schema)
    count = 0
    errors = []
    for path in paths:
        try:
            value = load_json(path)
            validate_snippet(value, schema, str(path))
            count += 1
        except Exception as exc:
            errors.append(f"{path}: {exc}")
    if errors:
        raise ValueError("\n".join(errors))
    return count

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--records", type=Path, default=DEFAULT_RECORDS)
    parser.add_argument("--file", type=Path, action="append", default=[])
    args = parser.parse_args()
    paths = list(args.file)
    if not paths and args.records.exists():
        paths = sorted(args.records.rglob("*.json"))
    count = validate_paths(args.schema, paths)
    print(json.dumps({"status":"PASS","schema":str(args.schema),"records_validated":count,"legacy_code_handling":"opaque_exact_value"}, indent=2))
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({"status":"FAIL","error":str(exc)},indent=2),file=sys.stderr)
        sys.exit(1)
