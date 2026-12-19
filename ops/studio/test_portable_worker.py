import unittest
from unittest.mock import patch
import subprocess
from ops.studio import portable_worker as worker

class PortableWorkerTests(unittest.TestCase):
    def test_no_actions_dependency(self):
        self.assertFalse(worker.capabilities()["actions_required"])

    def test_unknown_operation_rejected(self):
        with self.assertRaises(ValueError):
            worker.execute("untrusted.command")

    def test_invalid_timeout(self):
        with self.assertRaises(ValueError):
            worker.execute("studio.tests", timeout=0)

    @patch("ops.studio.portable_worker.subprocess.run")
    def test_result_evidence(self, run):
        run.return_value = subprocess.CompletedProcess([], 0, "passed", "")
        result = worker.execute("studio.tests")
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["stdout"], "passed")
        self.assertEqual(result["exit_code"], 0)

    @patch("ops.studio.portable_worker.subprocess.run")
    def test_timeout(self, run):
        run.side_effect = subprocess.TimeoutExpired([], 1)
        self.assertEqual(worker.execute("studio.tests", timeout=1)["status"], "timeout")
