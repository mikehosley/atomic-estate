"""Cut-off, reconciliation and epistemic-boundary tests for event-derived reports."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "reporting"))
from build_k12_event_derived_report import DEFAULT_FIXTURE, build_report, parse_as_of


class EventDerivedReportingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(DEFAULT_FIXTURE.read_text(encoding="utf-8"))

    def test_admin_projection_equals_filtered_event_ids(self):
        report = build_report(self.fixture, "2026-12-31T23:59:59Z")
        self.assertTrue(report["reconciliation"]["admin_equals_filtered_ledger"])
        self.assertTrue(report["reconciliation"]["parent_is_subset_of_admin"])
        self.assertTrue(report["reconciliation"]["parent_learner_partitions_equal_parent_projection"])
        self.assertEqual(set(report["admin_projection_event_ids"]), set(report["filtered_event_ids"]))

    def test_earlier_cutoff_excludes_later_attempts_and_reviews(self):
        before_attempt = build_report(self.fixture, "2026-01-01T11:30:00Z")
        after_attempt_before_review = build_report(self.fixture, "2026-01-01T12:30:00Z")
        self.assertLess(before_attempt["filtered_event_count"], after_attempt_before_review["filtered_event_count"])
        self.assertEqual(before_attempt["administrator"]["attempt_states"], {})
        self.assertGreater(after_attempt_before_review["administrator"]["attempt_states"].get("ATTEMPTED", 0), 0)
        self.assertEqual(after_attempt_before_review["administrator"]["reviewed"], 0)
        self.assertEqual(after_attempt_before_review["administrator"]["submitted_unreviewed"], after_attempt_before_review["administrator"]["attempt_states"].get("ATTEMPTED"))

    def test_missing_work_never_becomes_zero_or_negative_mastery(self):
        report = build_report(self.fixture, "2026-12-31T23:59:59Z")
        self.assertTrue(report["safeguards"]["missing_work_is_not_zero"])
        self.assertTrue(report["safeguards"]["missing_work_is_not_negative_mastery"])
        for learner in report["parent"]["learners"].values():
            self.assertIsNone(learner["missing_work_result"])
            self.assertIsNone(learner["negative_mastery_flag"])
            self.assertIsNone(learner["attainment_judgement"])

    def test_synthetic_fixture_never_releases_or_judges(self):
        report = build_report(self.fixture, "2026-12-31T23:59:59Z")
        self.assertIsNone(report["administrator"]["attainment_judgement"])
        self.assertEqual(report["administrator"]["release_status"], "NOT_RELEASED")
        self.assertEqual(report["parent"]["release_status"], "NOT_RELEASED")
        self.assertEqual(report["safeguards"]["synthetic_attainment_judgements"], 0)
        self.assertEqual(report["safeguards"]["parent_reports_released"], 0)

    def test_synthetic_flag_is_derived_from_event_provenance(self):
        report = build_report(self.fixture, "2039-12-31T23:59:59Z")
        self.assertTrue(report["synthetic"])
        real_like = json.loads(json.dumps(self.fixture))
        for event in real_like["events"]:
            event["synthetic"] = False
        real_report = build_report(real_like, "2039-12-31T23:59:59Z")
        self.assertFalse(real_report["synthetic"])
        self.assertEqual(real_report["parent"]["release_status"], "NOT_RELEASED")

    def test_as_of_requires_timezone(self):
        with self.assertRaises(ValueError):
            parse_as_of("2026-01-01T12:00:00")

    def test_event_without_timestamp_fails_closed(self):
        broken = json.loads(json.dumps(self.fixture))
        del broken["events"][0]["occurred_at"]
        with self.assertRaisesRegex(ValueError, "lacks occurred_at"):
            build_report(broken, "2026-12-31T23:59:59Z")


if __name__ == "__main__":
    unittest.main()
