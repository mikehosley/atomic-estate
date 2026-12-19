import json
import tempfile
import unittest
from pathlib import Path

from pipeline.provenance.validate_cross_pipeline import validate


def package_manifest(package_id="k12-english-core", version="0.1.0"):
    return {
        "schema_version": "1.0.0",
        "package_id": package_id,
        "version": version,
        "status": "draft",
        "generated_at": "2026-12-19T01:30:00Z",
        "source_commit": "2d3bf80ba01377254acad9327da79d09f989129d",
        "assets": [{
            "asset_id": "asset-placeholder",
            "path": "external/package.zip",
            "storage": "external",
            "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "size_bytes": 0
        }],
        "release_approval": {"approved": False, "approved_by": None, "approved_at": None}
    }


def voice_manifest(package_ref):
    return {"job_id": "voice-test-001", "package_ref": package_ref}


class CrossPipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "curriculum/manifests").mkdir(parents=True)
        (self.root / "voice-ingestion/manifests").mkdir(parents=True)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, path, data):
        target = self.root / path
        target.write_text(json.dumps(data), encoding="utf-8")

    def test_resolves_exact_package_identity(self):
        self.write("curriculum/manifests/package.manifest.json", package_manifest())
        self.write("voice-ingestion/manifests/voice.manifest.json", voice_manifest("k12-english-core@0.1.0"))
        self.assertEqual(validate(self.root), 0)

    def test_rejects_missing_package(self):
        self.write("curriculum/manifests/package.manifest.json", package_manifest())
        self.write("voice-ingestion/manifests/voice.manifest.json", voice_manifest("k12-english-core@0.2.0"))
        self.assertEqual(validate(self.root), 1)

    def test_rejects_malformed_package_ref(self):
        self.write("curriculum/manifests/package.manifest.json", package_manifest())
        self.write("voice-ingestion/manifests/voice.manifest.json", voice_manifest("k12-english-core"))
        self.assertEqual(validate(self.root), 1)

    def test_rejects_duplicate_package_identity(self):
        self.write("curriculum/manifests/a.manifest.json", package_manifest())
        self.write("curriculum/manifests/b.manifest.json", package_manifest())
        self.write("voice-ingestion/manifests/voice.manifest.json", voice_manifest("k12-english-core@0.1.0"))
        self.assertEqual(validate(self.root), 1)


if __name__ == "__main__":
    unittest.main()
