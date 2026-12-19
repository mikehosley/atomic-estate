import unittest
from pathlib import Path
from workbench_probe import probe

class WorkbenchProbeTests(unittest.TestCase):
    def test_repository_inventory(self):
        rows=probe(Path(__file__).resolve().parents[2])
        self.assertEqual(len(rows),12)
        self.assertEqual(len({r["bench"] for r in rows}),12)
        for row in rows:
            self.assertFalse(row["live_ready"])
            self.assertIn("authenticated_live_binding_not_certified",row["gaps"])
            for tool in row["tools"]:
                self.assertTrue(tool["adapter_present"],tool["name"])
                self.assertTrue(tool["test_source_present"],tool["name"])
    def test_missing_paths(self):
        import tempfile
        with tempfile.TemporaryDirectory() as root:
            for row in probe(root):
                for tool in row["tools"]:
                    self.assertFalse(tool["adapter_present"])
                    self.assertFalse(tool["test_source_present"])
