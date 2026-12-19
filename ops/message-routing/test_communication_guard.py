import copy
import datetime as dt
import json
import unittest
from pathlib import Path
from communication_guard import plan_notices, validate_policy

class CommunicationGuardTests(unittest.TestCase):
    def setUp(self):
        root=Path(__file__).resolve().parent
        self.p=json.loads((root/"communication-policy.json").read_text())
        self.q=json.loads((root/"queue.json").read_text())
        self.w=json.loads((root/"workers.json").read_text())
        self.m=copy.deepcopy(self.q["messages"][0])
        self.mid="AT-TEST-001"
        self.ref={"repository":"mikehosley/atomic-estate","path":"ops/jobs/"+self.mid,"commit_sha":"a"*40}
        self.m.update(message_id=self.mid,destination="gemini",task_ref=self.ref,
                      idempotency_key="TEST-KEY-001",created_at="2026-01-01T00:00:00Z",
                      not_before="2026-01-01T00:00:00Z",status="READY",board_signal="READY",
                      action_class="ORDINARY",approval_required=False,attempt_count=0,max_attempts=2)
        self.q["messages"]=[self.m]
        worker=copy.deepcopy(next(w for w in self.w["workers"] if w["worker_id"]=="ai-worker"))
        worker["worker_id"]="gemini"; self.w["workers"].append(worker)
        self.e=[{"event_id":"EVT-TEST-001","message_id":self.mid,"event_type":"ENQUEUED",
                 "actor":"ai-worker","occurred_at":"2026-01-01T00:00:00Z"}]
        self.p["notice_routes"]={self.mid:{"provider":"GEMINI","classification":"PUBLIC_SAFE","task_ref":self.ref}}
        self.now=dt.datetime(2026,1,2,tzinfo=dt.timezone.utc)
    def plan(self,sent=None):
        return plan_notices(self.p,self.q,self.w,self.e,set() if sent is None else sent,self.now)
    def test_safe_metadata_only(self):
        self.m["action"]="DO NOT COPY THIS RAW TEXT"
        n=self.plan()[0]
        self.assertFalse(n["execution_authority"])
        self.assertNotIn("DO NOT COPY",json.dumps(n))
        self.assertEqual(n["recipient_alias"],"OWNER_MAILBOX")
    def test_no_route(self):
        self.p["notice_routes"]={}; self.assertEqual(self.plan(),[])
    def test_generic_worker_is_not_gemini(self):
        self.m["destination"]="ai-worker"; self.assertEqual(self.plan(),[])
    def test_duplicate(self):
        self.assertEqual(self.plan({"EVT-TEST-001"}),[])
    def test_reserved_action(self):
        self.m["action_class"]="PRODUCTION_RELEASE"; self.assertEqual(self.plan(),[])
    def test_blocked(self):
        self.m["board_signal"]="BLOCKED"; self.assertEqual(self.plan(),[])
    def test_future_and_exhausted(self):
        self.m["not_before"]="2027-01-01T00:00:00Z"; self.assertEqual(self.plan(),[])
        self.m["not_before"]="2026-01-01T00:00:00Z"; self.m["attempt_count"]=2
        self.assertEqual(self.plan(),[])
    def test_policy_fail_closed(self):
        self.p["incremental_budget_usd"]=1
        with self.assertRaises(ValueError): self.plan()
    def test_protected_path(self):
        self.p["notice_routes"][self.mid]["task_ref"]={"repository":"mikehosley/atomic-estate","path":"AssetOS/secret","commit_sha":"a"*40}
        with self.assertRaises(ValueError): self.plan()
    def test_disabled_worker(self):
        self.w["workers"][-1]["enabled"]=False; self.assertEqual(self.plan(),[])
    def test_invalid_history(self):
        self.e.append(copy.deepcopy(self.e[0]))
        with self.assertRaises(ValueError): self.plan()
