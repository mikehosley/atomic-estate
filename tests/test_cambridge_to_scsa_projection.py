"""Tests for the A11-derived Cambridge-to-SCSA candidate projection."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "v2" / "tools"))
from project_a11_to_scsa import project


def row(code, verdict, carry_state, objectives, differences=None, year=1):
    return {
        "scsa_code": code, "year": year, "family": "ELAT",
        "verdict": verdict, "carry_state": carry_state,
        "cambridge_objectives": objectives,
        "differences": differences or []
    }


class CambridgeToSCSATests(unittest.TestCase):
    def test_only_coverage_entries_become_directional_candidates(self):
        source = {"spine_rows": [
            row("WA1ELAT1", "CARRIED", "CARRIED_VERIFIED",
                [{"code": "1Rs.01", "stage": 1, "stage_offset": 0, "role": "coverage"}]),
            row("WA1ELAI1", "PARTIAL", "CARRIED_PARTIAL",
                [{"code": "1SLm.04", "stage": 1, "stage_offset": 0, "role": "coverage"},
                 {"code": "2Wg.06", "stage": 2, "stage_offset": 1, "role": "nearest"}],
                [{"type": "staging"}]),
            row("WA1ELAI2", "NOT_CARRIED", "NOT_CARRIED",
                [{"code": "2Wg.06", "stage": 2, "stage_offset": 1, "role": "nearest"}])
        ]}
        result = project(source, "a11.json", "blob-sha")
        self.assertEqual(len(result["candidate_relationships"]), 2)
        self.assertEqual(len(result["orientation_only"]), 1)
        self.assertEqual(len(result["unmapped_scsa_rows"]), 1)
        self.assertEqual(result["metadata"]["fully_carried_candidates"], 1)
        self.assertEqual(result["metadata"]["partial_candidates"], 1)
        self.assertEqual(result["candidate_relationships"][0]["mapping_status"],
                         "candidate_requires_directional_review")

    def test_nearest_is_never_counted_as_coverage(self):
        source = {"spine_rows": [
            row("WA1ELAI2", "NOT_CARRIED", "NOT_CARRIED",
                [{"code": "2Wg.06", "stage": 2, "stage_offset": 1, "role": "nearest"}])
        ]}
        result = project(source, "a11.json", "blob-sha")
        self.assertEqual(result["candidate_relationships"], [])
        self.assertEqual(result["metadata"]["orientation_only_references"], 1)

    def test_inconsistent_source_verdict_fails_closed(self):
        source = {"spine_rows": [
            row("WA1ELAI2", "NOT_CARRIED", "NOT_CARRIED",
                [{"code": "1Rs.01", "stage": 1, "stage_offset": 0, "role": "coverage"}])
        ]}
        with self.assertRaisesRegex(ValueError, "NOT_CARRIED"):
            project(source, "a11.json", "blob-sha")

    def test_duplicate_pair_fails_closed(self):
        source = {"spine_rows": [
            row("WA1ELAT1", "CARRIED", "CARRIED_VERIFIED",
                [{"code": "1Rs.01", "stage": 1, "stage_offset": 0, "role": "coverage"},
                 {"code": "1Rs.01", "stage": 1, "stage_offset": 0, "role": "coverage"}])
        ]}
        with self.assertRaisesRegex(ValueError, "duplicate"):
            project(source, "a11.json", "blob-sha")


if __name__ == "__main__":
    unittest.main()
