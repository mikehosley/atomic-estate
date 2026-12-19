import unittest
from ops.studio.gateway import evaluate_candidate, preflight

class GatewayTests(unittest.TestCase):
    def test_registered_candidate(self):
        result = evaluate_candidate("studio.echo")
        self.assertTrue(result["registered"])
        self.assertEqual(result["status"], "evaluation_eligible")
        self.assertFalse(result["execution_authorized"])

    def test_unknown_candidate(self):
        result = evaluate_candidate("new.example.tool")
        self.assertFalse(result["registered"])
        self.assertEqual(result["status"], "evaluation_eligible")
        self.assertFalse(result["execution_authorized"])

    def test_invalid_candidate(self):
        for value in (None, "", " ", 42):
            self.assertEqual(evaluate_candidate(value)["status"], "rejected")

    def test_preflight_never_trusts_caller_identity(self):
        for tool in ("studio.echo", "new.example.tool"):
            result = preflight({"canonical_task_id": "fixture",
                                "idempotency_key": "fixture-1",
                                "tool": tool,
                                "authenticated_actor": "claimed"})
            self.assertEqual(result["status"], "blocked")
            self.assertFalse(result["evaluation"]["execution_authorized"])

    def test_missing_fields(self):
        self.assertEqual(preflight({})["status"], "rejected")

if __name__ == "__main__":
    unittest.main()
