"""Unit tests for the standard-library voice manifest validator."""
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
VALIDATOR_PATH = REPO_ROOT / "voice-ingestion" / "validation" / "validate_manifest.py"
SPEC = importlib.util.spec_from_file_location("voice_manifest_validator", VALIDATOR_PATH)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


def base_manifest():
    empty_hash = hashlib.sha256(b"").hexdigest()
    return {
        "schema_version": "1.0.0",
        "job_id": "test-job-001",
        "package_ref": "sample-package@0.1.0",
        "status": "queued",
        "retry_count": 0,
        "max_retries": 2,
        "generated_at": "2026-12-19T01:35:00Z",
        "source_commit": "a" * 40,
        "provider": {"name": "pending", "model_id": "pending", "voice_id": "pending"},
        "source_audio": {
            "asset_id": "source-1", "path": "external/source.wav", "storage": "external",
            "sha256": empty_hash, "size_bytes": 0
        },
        "output_audio": {
            "path": "external/output.mp3", "storage": "external", "format": "mp3",
            "sample_rate_hz": 44100, "duration_sec": 0, "sha256": empty_hash, "size_bytes": 0
        },
        "usage": {"characters_processed": 0, "cost_usd": 0.0, "currency": "USD"},
        "release_approval": {"approved": False, "approved_by": None, "approved_at": None}
    }


class VoiceManifestValidatorTests(unittest.TestCase):
    def write_manifest(self, root, data):
        path = root / "voice-ingestion" / "manifests" / "test.manifest.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def test_sample_manifest_passes(self):
        path = REPO_ROOT / "voice-ingestion" / "manifests" / "sample-lesson-voice.manifest.json"
        self.assertEqual([], validator.validate_manifest(path, REPO_ROOT))

    def test_git_backed_asset_hash_and_size_are_verified(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            asset = root / "audio" / "source.wav"
            asset.parent.mkdir()
            asset.write_bytes(b"voice bytes")
            data = base_manifest()
            digest = hashlib.sha256(b"voice bytes").hexdigest()
            data["source_audio"].update({"path": "audio/source.wav", "storage": "git", "sha256": digest, "size_bytes": 11})
            path = self.write_manifest(root, data)
            self.assertEqual([], validator.validate_manifest(path, root))
            asset.write_bytes(b"tampered")
            self.assertTrue(any("sha256 mismatch" in e for e in validator.validate_manifest(path, root)))

    def test_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            data = base_manifest()
            data["source_audio"]["path"] = "../outside.wav"
            path = self.write_manifest(root, data)
            self.assertTrue(any("unsafe" in e for e in validator.validate_manifest(path, root)))

    def test_released_status_requires_human_approval(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            data = base_manifest()
            data["status"] = "released"
            path = self.write_manifest(root, data)
            self.assertTrue(any("human approval" in e for e in validator.validate_manifest(path, root)))

    def test_unknown_top_level_key_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            data = base_manifest()
            data["untracked"] = True
            path = self.write_manifest(root, data)
            self.assertTrue(any("unknown keys" in e for e in validator.validate_manifest(path, root)))


if __name__ == "__main__":
    unittest.main()
