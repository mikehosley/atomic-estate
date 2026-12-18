#!/usr/bin/env python3
"""Validate Atomic signaling schemas and their checked-in example fixtures."""
from __future__ import annotations

import json
from pathlib import Path
import sys

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
SCHEMAS = {
    "signal": ROOT / "governance/schemas/signal.schema.json",
    "response-series": ROOT / "governance/schemas/response-series.schema.json",
    "snippet": ROOT / "governance/schemas/snippet.schema.json",
}
FIXTURES = {
    "signal": ROOT / "governance/fixtures/signaling/origination-signal.example.json",
    "response-series": ROOT / "governance/fixtures/signaling/response-series.example.json",
    "snippet": ROOT / "governance/fixtures/signaling/snippet.example.json",
}

def load(path: Path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)

def main() -> int:
    failed = False
    validators = {}
    for name, path in SCHEMAS.items():
        schema = load(path)
        Draft202012Validator.check_schema(schema)
        validators[name] = Draft202012Validator(schema, format_checker=FormatChecker())
        print(f"SCHEMA OK: {path.relative_to(ROOT)}")
    for name, path in FIXTURES.items():
        errors = sorted(validators[name].iter_errors(load(path)), key=lambda e: list(e.absolute_path))
        if errors:
            failed = True
            for error in errors:
                location = ".".join(str(part) for part in error.absolute_path) or "<root>"
                print(f"FAIL {path.relative_to(ROOT)} [{location}]: {error.message}", file=sys.stderr)
        else:
            print(f"FIXTURE OK: {path.relative_to(ROOT)}")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
