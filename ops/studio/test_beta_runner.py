import unittest
from unittest.mock import patch
from beta_runner import run

class BetaRunnerTests(unittest.TestCase):
    def request(self, tool, **kwargs):
        return dict(mode="synthetic", canonical_task_id="DOGFOOD-001", tool=tool, **kwargs)
    def test_echo(self):
        result = run(self.request("studio.echo", payload={"ok": True}))
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["output"], {"ok": True})
        self.assertEqual(result["actor"], "mock")
    def test_discovery(self):
        self.assertIsInstance(run(self.request("studio.discover"))["output"], list)
    @patch("beta_runner.acquire")
    def test_acquisition(self, acquire):
        acquire.return_value = [{"repository": "example/tool"}]
        result = run(self.request("acquisition.github.discover", payload="plugin framework", allow_public_read=True))
        self.assertEqual(result["status"], "completed")
        acquire.assert_called_once_with("plugin framework", limit=5)
    def test_acquisition_opt_in(self):
        self.assertEqual(run(self.request("acquisition.github.discover", payload="test"))["status"], "rejected")
    def test_registered_capabilities(self):
        names = {tool["name"] for silo in run(self.request("studio.discover"))["output"] for tool in silo["tools"]}
        self.assertTrue({"studio.echo", "studio.discover", "acquisition.github.discover"}.issubset(names))
    def test_unknown(self):
        self.assertEqual(run(self.request("unknown"))["status"], "rejected")
    def test_live_denied(self):
        self.assertEqual(run({"mode": "live"})["status"], "rejected")
    def test_missing_task(self):
        self.assertEqual(run({"mode": "synthetic", "tool": "studio.echo"})["status"], "rejected")

if __name__ == "__main__":
    unittest.main()
