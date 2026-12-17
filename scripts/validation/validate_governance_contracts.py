#!/usr/bin/env python3
"""Fail-closed validation for Atom-ID governance schemas, exception YAML and audit hash chains."""
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parents[2]
GOV = ROOT / "governance"
ZERO_HASH = "0" * 64
SCHEMAS = {
    "manifest": GOV / "manifest.schema.json",
    "audit": GOV / "audit_event.schema.json",
    "exception": GOV / "exception.schema.json",
}

def load_schema(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(value)
    return value

def validate(value, schema):
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(value)

def canonical_hash(event):
    payload = {k: v for k, v in event.items() if k != "event_hash"}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()

def validate_audit_events(events, schema, label="audit stream"):
    previous = ZERO_HASH
    for index, event in enumerate(events, 1):
        validate(event, schema)
        if event["previous_hash"] != previous:
            raise ValueError(f"{label}:{index}: previous_hash does not match preceding event")
        expected = canonical_hash(event)
        if event["event_hash"] != expected:
            raise ValueError(f"{label}:{index}: event_hash mismatch")
        previous = event["event_hash"]
    return len(events)

def validate_audit_file(path, schema):
    if not path.exists():
        return 0
    events = []
    for line_number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            raise ValueError(f"{path}:{line_number}: blank JSONL lines are not permitted")
        try:
            events.append(json.loads(raw))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc
    return validate_audit_events(events, schema, str(path))

def main():
    schemas = {name: load_schema(path) for name, path in SCHEMAS.items()}
    manifest = {
        "manifest_id": "gov-fixture-001", "schema_version": "AE2-GOV-MANIFEST-1",
        "created_at": "2026-12-17T00:00:00Z", "lineage": {"atom_ids": ["ATOM-ENG-000001"]},
        "source_refs": ["source-fixture-001"], "status": "DRAFT"
    }
    validate(manifest, schemas["manifest"])
    invalid_manifest = dict(manifest, skill_ids=["skill-001"])
    try:
        validate(invalid_manifest, schemas["manifest"])
    except ValidationError:
        pass
    else:
        raise AssertionError("parallel skill identity was accepted")

    exception = {
        "exception_id": "EXC-FIXTURE-001", "source_ref": "source-fixture-001",
        "locator": "page:1", "affected_atom_ids": ["ATOM-ENG-000001"],
        "exception_class": "UNRESOLVED_SOURCE", "evidence_checked": ["catalogue"],
        "reason": "Fixture only", "owner_ref": "role:curator",
        "next_action": "Verify source", "status": "OPEN", "review_date": "2026-12-24"
    }
    validate(exception, schemas["exception"])

    event = {
        "event_id": "audit-fixture-001", "occurred_at": "2026-12-17T00:00:00Z",
        "actor_ref": "actor:ci-fixture", "action": "FIXTURE_VALIDATION",
        "target_atom_ids": ["ATOM-ENG-000001"], "details": {"fixture": True},
        "previous_hash": ZERO_HASH
    }
    event["event_hash"] = canonical_hash(event)
    validate(event, schemas["audit"])
    if event["event_hash"] != canonical_hash(event):
        raise AssertionError("positive audit hash fixture failed")
    broken = dict(event, previous_hash="f" * 64)
    try:
        validate_audit_events([broken], schemas["audit"], "negative-fixture")
    except ValueError:
        pass
    else:
        raise AssertionError("broken previous_hash chain was accepted")

    audit_path = GOV / "audit.events.jsonl"
    audit_count = validate_audit_file(audit_path, schemas["audit"])
    exception_count = 0
    for path in sorted((GOV / "exceptions").glob("*.yaml")) if (GOV / "exceptions").exists() else []:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
        validate(value, schemas["exception"])
        exception_count += 1

    print(json.dumps({
        "status": "PASS", "schemas_checked": len(schemas),
        "manifest_positive_fixture": "PASS",
        "parallel_skill_id_rejected": "PASS",
        "exception_positive_fixture": "PASS",
        "audit_hash_positive_fixture": "PASS",
        "audit_events_validated": audit_count,
        "exception_yaml_files_validated": exception_count
    }, indent=2))
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, indent=2), file=sys.stderr)
        sys.exit(1)
