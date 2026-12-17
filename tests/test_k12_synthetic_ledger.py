"""Regression tests for K–12 synthetic event integrity and reporting safeguards."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "validation"))
from validate_k12_synthetic_ledger import DEFAULT_FIXTURE, validate_ledger


class SyntheticK12LedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(DEFAULT_FIXTURE.read_text(encoding="utf-8"))

    def mutated(self):
        return json.loads(json.dumps(self.fixture))

    def test_fixture_reconciles_and_remains_unjudged(self):
        result = validate_ledger(self.fixture)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["learners"], 5)
        self.assertEqual(result["teachers"], 5)
        self.assertEqual(len(result["grades"]), 13)
        self.assertEqual(result["learner_grade_records"], 65)
        self.assertEqual(result["event_records"], 1009)
        self.assertEqual(result["attainment_judgements"], 0)
        self.assertEqual(result["parent_reports_released"], 0)

    def test_non_synthetic_event_is_rejected(self):
        broken = self.mutated()
        broken["events"][0]["synthetic"] = False
        with self.assertRaises(ValueError):
            validate_ledger(broken)

    def test_mastery_claim_in_fixture_is_rejected(self):
        broken = self.mutated()
        review = next(e for e in broken["events"] if e["event_type"] == "evidence_review")
        review["judgement"] = "DEMONSTRATED"
        with self.assertRaises(ValueError):
            validate_ledger(broken)

    def test_released_parent_report_is_rejected(self):
        broken = self.mutated()
        report = next(e for e in broken["events"] if e["event_type"] == "parent_report_cycle")
        report["release_status"] = "RELEASED"
        with self.assertRaises(ValueError):
            validate_ledger(broken)

    def test_unknown_event_type_is_rejected(self):
        broken = self.mutated()
        broken["events"][0]["event_type"] = "invented_status"
        with self.assertRaisesRegex(ValueError, "unknown event types"):
            validate_ledger(broken)

    def test_orphan_occurrence_is_rejected(self):
        broken = self.mutated()
        event = next(e for e in broken["events"] if e["event_type"] == "attendance")
        event["occurrence_ref"] = "SYN-DOES-NOT-EXIST"
        with self.assertRaisesRegex(ValueError, "orphan occurrence"):
            validate_ledger(broken)

    def test_not_yet_attempted_event_is_valid_without_work_evidence(self):
        result = validate_ledger(self.fixture)
        self.assertEqual(result["status"], "PASS")

    def test_not_yet_attempted_event_cannot_claim_a_work_sample(self):
        broken = self.mutated()
        event = next(
            e for e in broken["events"]
            if e["event_type"] == "student_attempt" and e["attempt_status"] == "NOT_YET_ATTEMPTED"
        )
        event["evidence_ref"] = "SYN-FABRICATED-WORK"
        with self.assertRaisesRegex(ValueError, "must not claim a work sample"):
            validate_ledger(broken)

    def test_evidence_review_must_match_an_attempt(self):
        broken = self.mutated()
        review = next(e for e in broken["events"] if e["event_type"] == "evidence_review")
        review["evidence_ref"] = "SYN-NONEXISTENT-WORK"
        with self.assertRaisesRegex(ValueError, "no matching student attempt"):
            validate_ledger(broken)

    def test_review_and_attempt_must_share_occurrence(self):
        broken = self.mutated()
        review = next(e for e in broken["events"] if e["event_type"] == "evidence_review")
        review["occurrence_ref"] = "SYN-LRN-001-G1-O2"
        with self.assertRaisesRegex(ValueError, "does not match attempt"):
            validate_ledger(broken)


if __name__ == "__main__":
    unittest.main()
