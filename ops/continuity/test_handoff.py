import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VALIDATOR = ROOT / "validate_handoff.py"
PACKET = ROOT / "handoff.current.json"

class HandoffContractTests(unittest.TestCase):
    def test_current_packet_passes(self):
        result = subprocess.run([sys.executable, str(VALIDATOR)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


    def test_missing_intended_output_is_rejected(self):
        import tempfile
        packet = json.loads(PACKET.read_text(encoding="utf-8"))
        packet.pop("intended_output", None)
        with tempfile.TemporaryDirectory() as tmp:
            temp_root = Path(tmp)
            (temp_root / "handoff.current.json").write_text(
                json.dumps(packet), encoding="utf-8"
            )
            validator_copy = temp_root / "validate_handoff.py"
            validator_copy.write_text(VALIDATOR.read_text(encoding="utf-8"), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(validator_copy)],
                capture_output=True, text=True
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("intended_output", result.stdout)

    def test_packet_has_cross_provider_identity(self):
        packet = json.loads(PACKET.read_text(encoding="utf-8"))
        self.assertIn(packet["worker"]["provider"], {"ChatGPT", "Gemini", "Claude", "Grok", "Muse", "Human", "Other"})
        self.assertEqual(packet["repository"], "mikehosley/atomic-estate")
        self.assertEqual(len(packet["source_commit"]), 40)

if __name__ == "__main__":
    unittest.main()
