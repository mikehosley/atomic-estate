import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
FORMAT_CHECKER = FormatChecker()


def load_schema(name):
    path = ROOT / name
    schema = json.loads(path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return schema


def validate(schema, instance):
    Draft202012Validator(schema, format_checker=FORMAT_CHECKER).validate(instance)


class StudioContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.project_schema = load_schema("studio-project.schema.json")
        cls.asset_schema = load_schema("production-asset.schema.json")
        cls.event_schema = load_schema("workflow-event.schema.json")

    def test_valid_project(self):
        project = {
            "project_id": "studio-project-g1-number-sense-001",
            "title": "Grade 1 Number Sense Lesson",
            "project_type": "lesson",
            "status": "in_development",
            "created_at": "2026-12-18T06:00:00Z",
            "updated_at": "2026-12-18T06:05:00Z",
            "owner_role": "teacher",
            "atom_ids": ["MATH-K12-NUM-109"],
            "stages": [
                {"stage": "brief", "state": "complete"},
                {"stage": "research", "state": "active", "next_action": "Review cleared source evidence"}
            ],
            "access": {"teacher": "edit", "producer": "comment", "student": "none"}
        }
        validate(self.project_schema, project)

    def test_learner_data_requires_restricted_boundary(self):
        project = {
            "project_id": "studio-project-private-classroom-001",
            "title": "Private learner workspace",
            "status": "in_development",
            "created_at": "2026-12-18T06:00:00Z",
            "updated_at": "2026-12-18T06:05:00Z",
            "owner_role": "teacher",
            "atom_ids": [],
            "stages": [{"stage": "brief", "state": "active"}],
            "access": {"teacher": "edit", "producer": "none", "student": "submit"},
            "learner_data": {"present": True, "handling": "none"}
        }
        with self.assertRaises(Exception):
            validate(self.project_schema, project)

    def test_valid_cleared_asset_requires_human_rights_review(self):
        asset = {
            "asset_id": "studio-asset-source-pack-001",
            "asset_type": "source_document",
            "version": 1,
            "status": "cleared_for_production",
            "created_at": "2026-12-18T06:00:00Z",
            "project_ids": ["studio-project-g1-number-sense-001"],
            "atom_ids": ["MATH-K12-NUM-109"],
            "sha256": "a" * 64,
            "provenance": {
                "source_name": "Public-domain source repository",
                "source_record_uri": "https://example.org/catalog/record-1",
                "acquired_at": "2026-12-18T06:00:00Z"
            },
            "rights": {
                "status": "cleared",
                "jurisdictions": ["US"],
                "components": [{"component": "underlying_work", "status": "public_domain"}],
                "evidence_refs": ["rights-review-001"],
                "review": {
                    "human_reviewed": True,
                    "reviewer_role": "rights_reviewer",
                    "reviewed_at": "2026-12-18T06:05:00Z",
                    "decision_ref": "rights-review-001"
                }
            }
        }
        validate(self.asset_schema, asset)
        asset["rights"]["review"]["human_reviewed"] = False
        with self.assertRaises(Exception):
            validate(self.asset_schema, asset)

    def test_valid_workflow_event(self):
        event = {
            "event_id": "studio-event-project-created-001",
            "project_id": "studio-project-g1-number-sense-001",
            "event_type": "project_created",
            "occurred_at": "2026-12-18T06:00:00Z",
            "actor": {"actor_type": "human", "role": "teacher"},
            "atom_ids": ["MATH-K12-NUM-109"],
            "event_sha256": "b" * 64
        }
        validate(self.event_schema, event)


if __name__ == "__main__":
    unittest.main()
