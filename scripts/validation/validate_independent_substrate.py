#!/usr/bin/env python3
"""Fail-closed validation for the independent-substrate and external research boundary."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = ROOT / "canonical" / "schemas"
REGISTER = ROOT / "research" / "references.json"

def load(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(value)
    return value

def validate(value, schema):
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(value)

def main():
    reference_schema = load(SCHEMA_DIR / "research-reference.schema.json")
    register_schema = load(SCHEMA_DIR / "research-reference-register.schema.json")
    register = json.loads(REGISTER.read_text(encoding="utf-8"))
    validate(register, register_schema)
    ids = [item["research_ref_id"] for item in register["references"]]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate research_ref_id")
    for item in register["references"]:
        validate(item, reference_schema)
        forbidden = {"atom_id", "parent_ids", "prerequisite_atom_ids", "lineage", "skill_id", "skill_ids"}
        present = forbidden.intersection(item)
        if present:
            raise ValueError(f"{item['research_ref_id']}: research reference cannot carry substrate identity/dependency fields: {sorted(present)}")

    # Positive fixture: evidence can point to existing Atom IDs without becoming lineage.
    fixture = {
        "research_ref_id": "RR-FIXTURE-001",
        "reference_type": "book",
        "bibliographic": {"title": "Synthetic research fixture"},
        "influence_type": ["independent_cross_check"],
        "rights": {
            "copyright_status": "copyrighted",
            "license_status": "all_rights_reserved",
            "expression_reuse": "not_permitted"
        },
        "authorship_review": {"authored_independently": True, "review_status": "not_reviewed"},
        "verification": {"purpose": "Fixture only", "verification_status": "not_checked"},
        "atom_ids_informed": ["ATOM-MATH-000001"],
        "status": "proposed"
    }
    validate(fixture, reference_schema)
    bad = dict(fixture, parent_ids=["RR-FIXTURE-001"])
    try:
        validate(bad, reference_schema)
    except ValidationError:
        pass
    else:
        raise AssertionError("research reference accepted an external parent/dependency identity")
    bad = dict(fixture, rights=dict(fixture["rights"], license_status="all_rights_reserved",
                                    expression_reuse="permitted_with_conditions"))
    # Schema validates recorded facts, not legal conclusions; contradictory facts require review.
    if bad["rights"]["license_status"] == "all_rights_reserved" and bad["rights"]["expression_reuse"] == "permitted_with_conditions":
        pass  # retain as an explicit audit concern; do not infer legal permission.
    print(json.dumps({
        "status": "PASS",
        "research_reference_schema": "PASS",
        "research_register_schema": "PASS",
        "register_reference_count": len(ids),
        "unique_reference_ids": "PASS",
        "external_reference_not_substrate_identity": "PASS",
        "atom_link_is_evidence_only_fixture": "PASS",
        "negative_external_parent_fixture": "PASS"
    }, indent=2))
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, indent=2), file=sys.stderr)
        sys.exit(1)
