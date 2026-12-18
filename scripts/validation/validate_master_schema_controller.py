#!/usr/bin/env python3
"""Read-only tests for the Master Schema Controller family register."""
import copy
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "canonical/schemas/master-schema-controller.schema.json"
CONFIG_PATH = ROOT / "canonical/schemas/master-schema-controller-config.json"

def main():
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(
        schema, format_checker=FormatChecker()
    )

    # Validate the actual authoritative configuration.
    validator.validate(config)

    # Build stable regression fixtures from existing valid records.
    seed = copy.deepcopy(config["canonical_families"]["families"][:13])
    if len(seed) != 13:
        raise AssertionError(
            "The regression fixture requires the original 13 seed records."
        )

    thirteen = copy.deepcopy(config)
    thirteen["canonical_families"]["families"] = copy.deepcopy(seed)
    validator.validate(thirteen)

    fourteen = copy.deepcopy(thirteen)
    extra = copy.deepcopy(seed[-1])
    extra["code"] = "ELZZZ"
    extra["canonical_name"] = "Synthetic validation-only family"
    extra["cambridge_strand"] = "Validation only"
    fourteen["canonical_families"]["families"].append(extra)
    validator.validate(fourteen)

    malformed = copy.deepcopy(thirteen)
    malformed["canonical_families"]["families"][0] = {"code": "bad"}

    try:
        validator.validate(malformed)
    except ValidationError:
        malformed_result = "REJECTED_AS_EXPECTED"
    else:
        raise AssertionError("Malformed family record was accepted.")

    print(json.dumps({
        "status": "PASS",
        "real_config": "PASS",
        "13_family_fixture": "PASS",
        "14_family_fixture": "PASS",
        "malformed_record_fixture": malformed_result,
        "family_count_in_current_config":
            len(config["canonical_families"]["families"]),
        "writes_performed": False
    }, indent=2))
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({
            "status": "FAIL",
            "error": str(exc)
        }, indent=2))
        sys.exit(1)
