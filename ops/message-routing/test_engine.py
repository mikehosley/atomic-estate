import copy, unittest
from engine import validate, render, transition

def fixture():
    workers={"principals":[{"principal_id":"at-ai-worker-01","status":"active","allowed_roles":["strategic_analyst","technical_engineer","research_analyst","quality_auditor","operations_controller","financial_analyst"]},{"principal_id":"mike-hosley","status":"active","allowed_roles":["human_operator"]}],"workers":[
      {"worker_id":"operator","principal_id":"mike-hosley","kind":"HUMAN","enabled":True,"business_functions":["PUBLISHING"],"allowed_transitions":["READY","LEASED","ACKNOWLEDGED","CANCELLED"],"may_approve":True,"may_execute_human_only_actions":True},
      {"worker_id":"ai-worker","principal_id":"at-ai-worker-01","kind":"AI","enabled":True,"business_functions":["PUBLISHING"],"allowed_transitions":["LEASED","ACKNOWLEDGED","RETRY_WAIT","FAILED"],"may_approve":False,"may_execute_human_only_actions":False}
    ]}
    message={"message_id":"ATMSG-TEST-0001","created_at":"2026-12-19T00:00:00Z","source":"operator","destination":"ai-worker","business_function":"PUBLISHING","decision_owner":"operator","subject":"Fixture","action":"Test","next_step":"Run tests","task_ref":{"repository":"mikehosley/atomic-estate","path":"README.md"},"idempotency_key":"test-key-0001","priority":"P2","status":"READY","attempt_count":0,"max_attempts":3,"not_before":"2026-12-19T00:00:00Z","approval_required":False}
    return workers,{"schema_version":"1.0.0","queue_id":"atomic-taxonomy-primary","revision":0,"messages":[message]}

class ControlPlaneTests(unittest.TestCase):
    def test_duplicate_ids_and_keys(self):
        w,q=fixture(); q["messages"].append(copy.deepcopy(q["messages"][0])); errors=validate(q,w,[])
        self.assertTrue(any("duplicate permanent message_id" in x for x in errors))
        self.assertTrue(any("duplicate idempotency_key" in x for x in errors))
    def test_assetos_isolation(self):
        w,q=fixture(); q["messages"][0]["task_ref"]["path"]="AssetOS/file.md"
        self.assertTrue(any("AssetOS isolation" in x for x in validate(q,w,[])))
    def test_completion_requires_evidence(self):
        w,q=fixture(); q["messages"][0]["status"]="ACKNOWLEDGED"
        self.assertTrue(any("completion requires result_ref" in x for x in validate(q,w,[])))
    def test_approval_requires_human(self):
        w,q=fixture(); m=q["messages"][0]; m.update(approval_required=True,approval_ref="approval.md",approved_by="ai-worker")
        self.assertTrue(any("authorized human approver" in x for x in validate(q,w,[])))
    def test_lease_requires_registered_worker(self):
        w,q=fixture(); m=q["messages"][0]; m.update(status="LEASED",lease={"worker_id":"ghost","leased_at":"2026-12-19T00:00:00Z","lease_expires_at":"2026-12-19T01:00:00Z"})
        self.assertTrue(any("enabled registered worker" in x for x in validate(q,w,[])))
    def test_event_ledger_append_only(self):
        w,q=fixture(); self.assertTrue(any("rewritten or reordered" in x for x in validate(q,w,[],q,[{"event_id":"EVT-OLD"}])))
    def test_board_deterministic(self):
        w,q=fixture(); self.assertEqual(render(q,[]),render(copy.deepcopy(q),[]))
    def test_stale_version_rejected(self):
        w,q=fixture()
        with self.assertRaisesRegex(ValueError,"stale queue version"):
            transition(q,w,"ATMSG-TEST-0001","LEASED","ai-worker",9,lease_expires_at="2026-12-19T01:00:00Z")
    def test_worker_scope_and_transition_permission(self):
        w,q=fixture()
        with self.assertRaisesRegex(ValueError,"not authorized"):
            transition(q,w,"ATMSG-TEST-0001","CANCELLED","ai-worker",0)
    def test_lease_then_completion_requires_evidence(self):
        w,q=fixture()
        leased,event=transition(q,w,"ATMSG-TEST-0001","LEASED","ai-worker",0,lease_expires_at="2026-12-19T01:00:00Z")
        self.assertEqual(leased["messages"][0]["status"],"LEASED")
        with self.assertRaisesRegex(ValueError,"durable evidence"):
            transition(leased,w,"ATMSG-TEST-0001","ACKNOWLEDGED","ai-worker",1)
        with self.assertRaisesRegex(ValueError,"missing independent quality_auditor PASS event for ATMSG-TEST-0001"):
            transition(leased,w,"ATMSG-TEST-0001","ACKNOWLEDGED","ai-worker",1,evidence_ref="commit:abc123",events=[])
        events=[{"message_id":"ATMSG-TEST-0001","action":"submit_artifact","role_id":"technical_engineer","occurred_at":"2026-12-19T00:10:00Z","artifact_ref":"commit:abc123","artifact_version":"v1"},{"message_id":"ATMSG-TEST-0001","action":"audit_pass","role_id":"quality_auditor","verdict":"PASS","occurred_at":"2026-12-19T00:11:00Z","artifact_ref":"commit:abc123","artifact_version":"v1"}]
        done,ack=transition(leased,w,"ATMSG-TEST-0001","ACKNOWLEDGED","ai-worker",1,evidence_ref="commit:abc123",events=events,artifact_version="v1")
        self.assertEqual(done["messages"][0]["result_ref"],"commit:abc123")
        self.assertEqual(ack["event_type"],"ACKNOWLEDGED")
        self.assertEqual(ack["principal_id"],"at-ai-worker-01")
        self.assertEqual(ack["role_id"],"technical_engineer")
    def test_state_change_requires_matching_append_event(self):
        w,q=fixture()
        old=copy.deepcopy(q)
        q["revision"]=1
        q["messages"][0]["status"]="ACKNOWLEDGED"
        q["messages"][0]["result_ref"]="commit:abc"
        errors=validate(q,w,[],old,[])
        self.assertTrue(any("missing matching event ACKNOWLEDGED" in x for x in errors))

    def test_ledger_validation_rejects_ack_without_audit_pass(self):
        w,q=fixture(); old=copy.deepcopy(q)
        q["revision"]=1; q["messages"][0]["status"]="ACKNOWLEDGED"; q["messages"][0]["result_ref"]="commit:sha"
        ack={"event_id":"EVT-00000001-ATMSG-TEST-0001","event_type":"ACKNOWLEDGED","occurred_at":"2026-12-19T00:12:00Z","message_id":"ATMSG-TEST-0001","actor":"ai-worker","principal_id":"at-ai-worker-01","role_id":"technical_engineer","evidence":"commit:sha","evidence_ref":"commit:sha","acknowledgement":"COMPLETED"}
        submit={"event_id":"EVT-SUBMIT-0001","event_type":"ARTIFACT_SUBMITTED","occurred_at":"2026-12-19T00:10:00Z","message_id":"ATMSG-TEST-0001","actor":"ai-worker","principal_id":"at-ai-worker-01","role_id":"technical_engineer","evidence":"commit:sha","action":"submit_artifact","artifact_ref":"commit:sha","artifact_version":"v1"}
        self.assertTrue(any("missing independent quality_auditor PASS event" in x for x in validate(q,w,[submit,ack],old,[])))

    def test_legal_transition_with_event_and_revision_passes(self):
        w,q=fixture()
        old=copy.deepcopy(q)
        q["revision"]=1
        q["messages"][0]["status"]="LEASED"
        q["messages"][0]["lease"]={"worker_id":"ai-worker","leased_at":"2026-12-19T00:00:00Z","lease_expires_at":"2026-12-19T01:00:00Z"}
        event={"event_id":"EVT-00000001-ATMSG-TEST-0001","event_type":"LEASED","occurred_at":"2026-12-19T00:00:00Z","message_id":"ATMSG-TEST-0001","actor":"ai-worker","principal_id":"at-ai-worker-01","role_id":"technical_engineer","evidence":"task_ref:README.md"}
        self.assertEqual(validate(q,w,[event],old,[]),[])

    def test_quality_pass_must_follow_submission_and_match_version(self):
        from engine import require_independent_quality_pass
        submission={"message_id":"ATMSG-TEST-0001","action":"submit_artifact","role_id":"technical_engineer","occurred_at":"2026-12-19T00:10:00Z","artifact_ref":"commit:new","artifact_version":"v2"}
        stale={"message_id":"ATMSG-TEST-0001","action":"audit_pass","role_id":"quality_auditor","verdict":"PASS","occurred_at":"2026-12-19T00:09:00Z","artifact_ref":"commit:new","artifact_version":"v2"}
        with self.assertRaisesRegex(ValueError,"missing independent quality_auditor PASS"):
            require_independent_quality_pass([submission,stale],"ATMSG-TEST-0001","commit:new","v2")
        with self.assertRaisesRegex(ValueError,"completion evidence does not match latest submission"):
            require_independent_quality_pass([submission,dict(stale,occurred_at="2026-12-19T00:12:00Z")],"ATMSG-TEST-0001","commit:older","v2")
        wrong_version=dict(stale,occurred_at="2026-12-19T00:12:00Z",artifact_version="v1")
        with self.assertRaisesRegex(ValueError,"missing independent quality_auditor PASS"):
            require_independent_quality_pass([submission,wrong_version],"ATMSG-TEST-0001","commit:new","v2")

    def test_author_cannot_quality_approve_own_submission(self):
        from engine import require_independent_quality_pass
        events=[{"message_id":"ATMSG-TEST-0001","action":"submit_artifact","role_id":"quality_auditor","occurred_at":"2026-12-19T00:10:00Z","artifact_ref":"commit:x","artifact_version":"v1"},{"message_id":"ATMSG-TEST-0001","action":"audit_pass","role_id":"quality_auditor","verdict":"PASS","occurred_at":"2026-12-19T00:11:00Z","artifact_ref":"commit:x","artifact_version":"v1"}]
        with self.assertRaisesRegex(ValueError,"missing independent quality_auditor PASS"):
            require_independent_quality_pass(events,"ATMSG-TEST-0001","commit:x","v1")

    def test_principal_role_pairing_rejects_unassigned_role(self):
        w,q=fixture()
        with self.assertRaisesRegex(ValueError,"not authorized for role_id"):
            transition(q,w,"ATMSG-TEST-0001","LEASED","ai-worker",0,lease_expires_at="2026-12-19T01:00:00Z",role_id="human_operator")

    def test_human_only_action_denied_to_ai(self):
        w,q=fixture(); q["messages"][0]["action_class"]="SPENDING"
        with self.assertRaisesRegex(ValueError,"human-only"):
            transition(q,w,"ATMSG-TEST-0001","LEASED","ai-worker",0,lease_expires_at="2026-12-19T01:00:00Z")

if __name__=="__main__": unittest.main()
