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
        cls.voice_schema = load_schema("voice-workflow.schema.json")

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


    def test_voice_ingestion_and_synthesis_contracts(self):
        batch = {
            "record_type": "voice_ingestion_batch",
            "batch_id": "batch-owner-reference-001",
            "created_at": "2026-12-18T06:00:00Z",
            "purpose": "voice_internalization",
            "status": "quality_review",
            "privacy_boundary": "production_voice_restricted",
            "recordings": [{
                "recording_id": "recording-reference-001",
                "recording_class": "owner_reference",
                "filename": "reference-001.wav",
                "media_type": "audio/wav",
                "duration_seconds": 42.5,
                "sample_rate_hz": 48000,
                "channels": 1,
                "bit_depth": 24,
                "sha256": "a" * 64,
                "storage_ref": "restricted://production-voice/reference-001",
                "captured_at": "2026-12-17T06:00:00Z",
                "synthesis_eligible": True,
                "authorization": {
                    "basis": "self_recorded_owner_voice",
                    "evidence_ref": "authorization-owner-voice-001",
                    "verified_by_human": True,
                    "verified_at": "2026-12-18T06:00:00Z",
                    "scope": ["recording_storage", "transcription", "segmentation", "voice_model_training", "voice_synthesis"]
                }
            }]
        }
        validate(self.voice_schema, batch)

        learner_batch = json.loads(json.dumps(batch))
        learner_batch["recordings"][0]["recording_class"] = "learner_restricted"
        learner_batch["recordings"][0]["synthesis_eligible"] = False
        learner_batch["recordings"][0]["authorization"]["basis"] = "not_authorized"
        learner_batch["recordings"][0]["authorization"]["verified_by_human"] = False
        learner_batch["recordings"][0]["authorization"]["scope"] = ["recording_storage"]
        with self.assertRaises(Exception):
            validate(self.voice_schema, learner_batch)

    def test_synthesis_job_must_disclose_unconnected_engine(self):
        job = {
            "record_type": "voice_synthesis_job",
            "job_id": "synthesis-job-pilot-001",
            "created_at": "2026-12-18T06:00:00Z",
            "project_id": "studio-project-voice-pilot-001",
            "script_ref": "script://voice-pilot-001",
            "script_sha256": "c" * 64,
            "voice_profile_id": "voice-profile-owner-001",
            "engine": "gpt_sovits_v2",
            "engine_version": "6d51ffc",
            "configuration": {"language": "en-US", "accent": "General American / West Coast", "pace_wpm": 150, "rhoticity": "full"},
            "status": "engine_not_connected",
            "authorization_ref": "authorization-owner-voice-001",
            "privacy_boundary": "production_voice_restricted"
        }
        validate(self.voice_schema, job)


if __name__ == "__main__":
    unittest.main()
