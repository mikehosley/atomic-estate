import copy,unittest
from engine import validate,render
def fixture():
 w={"workers":[{"worker_id":"operator","enabled":True,"business_functions":["PUBLISHING"],"may_approve":True,"may_execute_human_only_actions":True}]}
 m={"message_id":"ATMSG-TEST-0001","created_at":"2026-12-19T00:00:00Z","source":"operator","destination":"operator","business_function":"PUBLISHING","decision_owner":"operator","subject":"Fixture","action":"Test","next_step":"Run tests","task_ref":{"repository":"mikehosley/atomic-estate","path":"README.md"},"idempotency_key":"test-key-0001","priority":"P2","status":"READY","attempt_count":0,"max_attempts":3,"not_before":"2026-12-19T00:00:00Z","approval_required":False}
 return w,{"schema_version":"1.0.0","queue_id":"atomic-taxonomy-primary","revision":0,"messages":[m]}
class Tests(unittest.TestCase):
 def test_duplicate_ids_and_keys(self):
  w,q=fixture(); q["messages"].append(copy.deepcopy(q["messages"][0])); e=validate(q,w,[])
  self.assertTrue(any("duplicate permanent message_id" in x for x in e)); self.assertTrue(any("duplicate idempotency_key" in x for x in e))
 def test_assetos_isolation(self):
  w,q=fixture(); q["messages"][0]["task_ref"]["path"]="AssetOS/file.md"
  self.assertTrue(any("AssetOS isolation" in x for x in validate(q,w,[])))
 def test_completion_requires_evidence(self):
  w,q=fixture(); q["messages"][0]["status"]="ACKNOWLEDGED"
  self.assertTrue(any("completion requires result_ref" in x for x in validate(q,w,[])))
 def test_approval_requires_human(self):
  w,q=fixture(); m=q["messages"][0]; m.update(approval_required=True,approval_ref="approval.md",approved_by="ai-worker")
  self.assertTrue(any("authorized approver" in x for x in validate(q,w,[])))
 def test_lease_requires_registered_worker(self):
  w,q=fixture(); m=q["messages"][0]; m.update(status="LEASED",lease={"worker_id":"ghost","leased_at":"2026-12-19T00:00:00Z","lease_expires_at":"2026-12-19T01:00:00Z"})
  self.assertTrue(any("enabled registered worker" in x for x in validate(q,w,[])))
 def test_event_ledger_append_only(self):
  w,q=fixture(); self.assertTrue(any("rewritten or reordered" in x for x in validate(q,w,[],q,[{"event_id":"EVT-OLD"}])))
 def test_board_deterministic(self):
  w,q=fixture(); self.assertEqual(render(q,[]),render(copy.deepcopy(q),[]))
if __name__=="__main__": unittest.main()
