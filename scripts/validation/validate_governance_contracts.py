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
    "gate_policy": GOV / "gate_policy.schema.json",
    "release_blockers": GOV / "release_blockers.schema.json",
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

def validate_gate_policy(policy, schema, label="gate policy"):
    validate(policy, schema)
    gate_ids = [gate["gate_id"] for gate in policy["gates"]]
    if len(gate_ids) != len(set(gate_ids)):
        raise ValueError(f"{label}: duplicate gate_id")
    expected_stages = {
        "OCR_INGESTION", "INSTRUCTIONAL_CONTENT", "PHONICS",
        "VOICE_SYNTHESIS", "ASSESSMENT", "PUBLISHING"
    }
    if set(policy["stages"]) != expected_stages:
        raise ValueError(f"{label}: stage set does not match the six established lifecycle stages")
    for gate in policy["gates"]:
        if gate["required_actor_role"] == gate["required_approval_role"]:
            raise ValueError(f"{label}:{gate['gate_id']}: actor and approval roles must differ")
    if policy["status"] == "APPROVED":
        expected_ids = {f"AE2-GATE-{number:03d}" for number in range(1, 25)}
        actual_ids = set(gate_ids)
        if len(policy["gates"]) != 24:
            raise ValueError(f"{label}: APPROVED policy must contain exactly 24 gates")
        if actual_ids != expected_ids:
            missing = sorted(expected_ids - actual_ids)
            unexpected = sorted(actual_ids - expected_ids)
            raise ValueError(
                f"{label}: APPROVED policy must contain the complete AE2-GATE-001..024 set; "
                f"missing={missing}, unexpected={unexpected}"
            )
        if policy["unresolved_inputs"]:
            raise ValueError(f"{label}: APPROVED policy cannot contain unresolved inputs")
        covered = {gate["stage"] for gate in policy["gates"]}
        if covered != expected_stages:
            raise ValueError(f"{label}: APPROVED policy must cover all six stages")
    return True

def validate_release_blockers(register, schema, label="release blocker register"):
    validate(register, schema)
    blocker_ids = [item["blocker_id"] for item in register["blockers"]]
    if len(blocker_ids) != len(set(blocker_ids)):
        raise ValueError(f"{label}: duplicate blocker_id")
    for item in register["blockers"]:
        if item["source_ref"] != register["authority_ref"]:
            raise ValueError(f"{label}:{item['blocker_id']}: source_ref must match the declared authority_ref")
    # A blocker marked VERIFIED does not independently authorize release.
    if register["release_status"] != "HOLD":
        raise ValueError(f"{label}: release remains HOLD until a separate authorized release decision")
    return True

def main():
    schemas = {name: load_schema(path) for name, path in SCHEMAS.items()}
    gate_policy = yaml.safe_load((GOV / "gate_policy.yaml").read_text(encoding="utf-8"))
    release_blockers = yaml.safe_load((GOV / "release_blockers.yaml").read_text(encoding="utf-8"))
    validate_release_blockers(release_blockers, schemas["release_blockers"], "governance/release_blockers.yaml")
    unsubstantiated_verified_fixture = dict(
        release_blockers,
        blockers=[dict(release_blockers["blockers"][0], status="VERIFIED")]
    )
    try:
        validate_release_blockers(unsubstantiated_verified_fixture, schemas["release_blockers"], "negative-unsubstantiated-verification-fixture")
    except ValidationError:
        pass
    else:
        raise AssertionError("VERIFIED blocker without resolution evidence was accepted")
    evidence_backed_verified_fixture = dict(
        release_blockers,
        blockers=[dict(
            release_blockers["blockers"][0],
            status="VERIFIED",
            resolution_evidence_refs=["fixture-only:verification-evidence"]
        )]
    )
    validate_release_blockers(evidence_backed_verified_fixture, schemas["release_blockers"], "positive-evidence-backed-verification-fixture")
    duplicate_blocker_fixture = dict(
        release_blockers,
        blockers=release_blockers["blockers"] + [dict(release_blockers["blockers"][0])]
    )
    try:
        validate_release_blockers(duplicate_blocker_fixture, schemas["release_blockers"], "negative-duplicate-blocker-fixture")
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate release blocker ID was accepted")
    invalid_release_fixture = dict(release_blockers, release_status="READY")
    try:
        validate_release_blockers(invalid_release_fixture, schemas["release_blockers"], "negative-release-promotion-fixture")
    except ValidationError:
        pass
    else:
        raise AssertionError("release blocker register accepted a non-HOLD release status")
    validate_gate_policy(gate_policy, schemas["gate_policy"], "governance/gate_policy.yaml")
    invalid_approved_policy = dict(gate_policy, status="APPROVED")
    try:
        validate_gate_policy(invalid_approved_policy, schemas["gate_policy"], "negative-approved-policy-fixture")
    except (ValidationError, ValueError):
        pass
    else:
        raise AssertionError("incomplete 24-gate policy was accepted as APPROVED")

    # Synthetic fixtures test the contract only; they are not production gate definitions.
    fixture_stages = sorted({
        "OCR_INGESTION", "INSTRUCTIONAL_CONTENT", "PHONICS",
        "VOICE_SYNTHESIS", "ASSESSMENT", "PUBLISHING"
    })
    approved_fixture = dict(
        gate_policy,
        status="APPROVED",
        unresolved_inputs=[],
        gates=[
            {
                "gate_id": f"AE2-GATE-{number:03d}",
                "stage": fixture_stages[(number - 1) % len(fixture_stages)],
                "name": f"TEST FIXTURE {number:02d}",
                "severity": "HIGH",
                "waivable": False,
                "policy_source_ref": "fixture-only:not-production-policy",
                "required_actor_role": "fixture-actor",
                "required_approval_role": "fixture-approver",
                "segregation_of_duties": {"must_be_distinct": True}
            }
            for number in range(1, 25)
        ]
    )
    validate_gate_policy(approved_fixture, schemas["gate_policy"], "positive-approved-policy-fixture")
    misnumbered_fixture = dict(
        approved_fixture,
        gates=approved_fixture["gates"][:-1] + [
            dict(approved_fixture["gates"][-1], gate_id="AE2-GATE-999")
        ]
    )
    try:
        validate_gate_policy(misnumbered_fixture, schemas["gate_policy"], "negative-misnumbered-policy-fixture")
    except ValueError:
        pass
    else:
        raise AssertionError("misnumbered 24-gate policy was accepted as APPROVED")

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
        "release_blocker_register": "PASS",
        "duplicate_release_blocker_rejected": "PASS",
        "verified_blocker_requires_resolution_evidence": "PASS",
        "evidence_backed_verification_fixture": "PASS",
        "release_promotion_without_authority_rejected": "PASS",
        "gate_policy_draft_schema": "PASS",
        "incomplete_policy_approval_rejected": "PASS",
        "approved_policy_exact_gate_id_set_fixture": "PASS",
        "misnumbered_gate_id_policy_rejected": "PASS",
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
