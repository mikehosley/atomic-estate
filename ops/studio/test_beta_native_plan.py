import unittest
from native_plan import plan
class NativePlanTests(unittest.TestCase):
    def test_allowlist(self):
        m=dict(message_id="a",status="READY",approval_required=False,action_class="ORDINARY",task_ref={"repository":"mikehosley/atomic-estate"})
        q=dict(queue_id="atomic-taxonomy-primary",messages=[m])
        self.assertEqual(plan(q,{"a":"studio.tests"},"2026-12-19T00:00:00Z")[0]["command_id"],"studio-tests")
        self.assertEqual(plan(q,{"a":"shell"},"2026-12-19T00:00:00Z"),[])
