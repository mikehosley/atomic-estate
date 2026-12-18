import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("bulk_capture.py")
SPEC = importlib.util.spec_from_file_location("bulk_capture", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class ParseProjectsTests(unittest.TestCase):
    def test_parses_clasp_text_inventory(self):
        script_id = "A" * 57
        rows = MODULE.parse_projects(f"- Sample Project ({script_id})\n")
        self.assertEqual(rows, [{"script_id": script_id, "display_name": "Sample Project"}])

    def test_parses_json_inventory(self):
        script_id = "B" * 57
        rows = MODULE.parse_projects(
            '[{"scriptId":"' + script_id + '","title":"JSON Project"}]'
        )
        self.assertEqual(rows, [{"script_id": script_id, "display_name": "JSON Project"}])

    def test_fails_closed_on_unrecognized_inventory(self):
        with self.assertRaises(RuntimeError):
            MODULE.parse_projects("No projects found")

if __name__ == "__main__":
    unittest.main()
