"""Contract tests for directed Cambridge/SCSA overlay records."""
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "v2" / "schemas" / "curriculum-overlay.schema.json").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
ULID = "01ARZ3NDEKTSV4RRFFQ69G5FAV"


def base_record():
    return {
        "relationship_id": "ovl_" + ULID,
        "relationship_kind": "foundational_support",
        "source": {"entity_type": "standard", "id": "std_" + ULID,
                   "framework_id": "CAMBRIDGE-0058", "external_code": "5Rf.01"},
        "target": {"entity_type": "native_standard", "id": "SCSA-ENGLISH-10-OBJ-001",
                   "framework_id": "SCSA-WA-ENGLISH-Y10", "external_code": "AC9E10LE01"},
        "mapping_status": "machine_candidate",
        "coverage_strength": "contextual",
        "rationale": "Candidate prerequisite relationship; not direct satisfaction.",
        "shared_demands": ["language awareness"],
        "distinct_demands": ["secondary analytical response remains a separate demand"],
        "source_profile_version": "Cambridge Primary English 0058 / declared edition",
        "target_profile_version": "SCSA WA English Year 10 / declared version",
        "evidence_refs": [
            {"anchor_id": "anc_" + ULID, "role": "source_evidence", "locator": "page 12"},
            {"anchor_id": "anc_" + ULID, "role": "target_evidence", "locator": "page 8"}
        ],
        "reviewer": None,
        "decision_id": None,
        "reviewed_at": None,
        "record_version": 1
    }


class CurriculumOverlaySchemaTests(unittest.TestCase):
    def test_machine_candidate_is_valid_but_not_verified(self):
        record = base_record()
        self.assertEqual(list(VALIDATOR.iter_errors(record)), [])

    def test_verified_requires_human_adjudication(self):
        record = base_record()
        record["mapping_status"] = "verified"
        self.assertTrue(list(VALIDATOR.iter_errors(record)))
        record["reviewer"] = "teacher-reviewer-01"
        record["decision_id"] = "OVL-DEC-0001"
        record["reviewed_at"] = "2026-12-17T08:00:00Z"
        self.assertEqual(list(VALIDATOR.iter_errors(record)), [])

    def test_not_equivalent_cannot_claim_coverage_strength(self):
        record = base_record()
        record["relationship_kind"] = "not_equivalent"
        record["coverage_strength"] = "partial"
        self.assertTrue(list(VALIDATOR.iter_errors(record)))
        record["coverage_strength"] = None
        self.assertEqual(list(VALIDATOR.iter_errors(record)), [])

    def test_foundational_support_does_not_require_reciprocal_edge(self):
        record = base_record()
        record["relationship_kind"] = "foundational_support"
        self.assertEqual(list(VALIDATOR.iter_errors(record)), [])
        self.assertNotIn("reverse_relationship_id", record)


if __name__ == "__main__":
    unittest.main()
