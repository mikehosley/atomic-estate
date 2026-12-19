import unittest
from native_plan import plan

class PlannerFrictionTests(unittest.TestCase):
    def test_skip_ineligible_and_continue(self):
        now="2026-12-19T12:00:00Z"
        base={"status":"READY","approval_required":False,"action_class":"ORDINARY",
              "task_ref":{"repository":"mikehosley/atomic-estate"}}
        variants=[{"board_signal":"BLOCKED"},{"board_signal":"NEEDS_APPROVAL"},
                  {"expires_at":now},{"attempt_count":2,"max_attempts":2},{}]
        messages=[dict(base,message_id=str(i),**v) for i,v in enumerate(variants)]
        queue={"queue_id":"atomic-taxonomy-primary","messages":messages}
        self.assertEqual(plan(queue,dict.fromkeys(map(str,range(5)),"studio.tests"),now),
                         [{"message_id":"4","command_id":"studio-tests"}])
