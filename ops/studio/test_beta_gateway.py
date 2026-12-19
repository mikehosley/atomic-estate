import unittest
import gateway

class GatewayTests(unittest.TestCase):
    def test_discovery_has_unique_tools(self):
        silos = gateway.discover()
        names = [t["name"] for s in silos for t in s["tools"]]
        self.assertTrue(names)
        self.assertEqual(len(names), len(set(names)))
    def test_invalid_requests(self):
        for request in (None, [], {}, {"canonical_task_id": " " }):
            self.assertEqual(gateway.preflight(request)["status"], "rejected")
    def test_claimed_identity_is_not_authentication(self):
        request = {"canonical_task_id":"TEST-001","idempotency_key":"test-1",
                   "tool":"studio.echo","authenticated_actor":"owner",
                   "verified_scope":"all"}
        self.assertEqual(gateway.preflight(request)["status"],"blocked")
    def test_unknown_tool_cannot_execute(self):
        request = {"canonical_task_id":"TEST-002","idempotency_key":"test-2","tool":"unknown"}
        self.assertIn(gateway.preflight(request)["status"],("blocked","rejected"))

if __name__ == "__main__":
    unittest.main()
