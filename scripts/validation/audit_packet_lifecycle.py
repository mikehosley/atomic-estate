#!/usr/bin/env python3
"""Report-only audit of source-record versus ASB-PACKET-1 lifecycle."""
import json
from collections import Counter
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
ATOM_ROOT = ROOT / "canonical/atoms/cambridge_k6"
ENVELOPE_SCHEMA = ROOT / "canonical/schemas/asb_packet_envelope.schema.json"

def main():
    schema = json.loads(ENVELOPE_SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    counts = Counter()
    errors = []
    files = sorted(ATOM_ROOT.rglob("*.json"))
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            counts["PARSE_ERROR"] += 1
            errors.append({"path": rel, "state": "PARSE_ERROR", "detail": str(exc)})
            continue
        if not isinstance(record, dict):
            counts["NON_OBJECT"] += 1
            errors.append({"path": rel, "state": "NON_OBJECT"})
            continue
        header = record.get("packet_header")
        if header is None:
            counts["PRE_PACKET"] += 1
            continue
        if not isinstance(header, dict) or header.get("format") != "ASB-PACKET-1":
            counts["MALFORMED_PACKET"] += 1
            errors.append({"path": rel, "state": "MALFORMED_PACKET", "format": header.get("format") if isinstance(header, dict) else None})
            continue
        failures = sorted(validator.iter_errors(record), key=lambda e: (list(map(str, e.absolute_path)), e.message))
        if failures:
            counts["INCOMPLETE_PACKET"] += 1
            for err in failures[:20]:
                errors.append({"path": rel, "state": "INCOMPLETE_PACKET", "field": list(err.absolute_path), "detail": err.message})
        else:
            counts["PACKET_SCHEMA_VALID"] += 1
    report = {
        "schema": "atomic-taxonomy-packet-lifecycle-audit-v1",
        "source_root": str(ATOM_ROOT.relative_to(ROOT)),
        "files_scanned": len(files),
        "counts": dict(sorted(counts.items())),
        "error_count": len(errors),
        "errors": errors[:500],
        "interpretation": {
            "PRE_PACKET": "No packet_header is present; retain as source-native and do not classify as a released packet.",
            "INCOMPLETE_PACKET": "A packet header exists but fails the ASB-PACKET-1 envelope contract; block packet release.",
            "PACKET_SCHEMA_VALID": "Header meets the envelope shape; this alone does not prove substrate truth, hash correctness, or graph integrity."
        }
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if counts["PARSE_ERROR"] or counts["NON_OBJECT"] or counts["MALFORMED_PACKET"] or counts["INCOMPLETE_PACKET"] else 0

if __name__ == "__main__":
    raise SystemExit(main())
