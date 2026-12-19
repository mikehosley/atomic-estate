import json, pathlib, tempfile, unittest
from unittest.mock import patch
import dispatcher, auth

class DispatcherTests(unittest.TestCase):
    def setUp(self):
        self.workers={"workers":[
          {"worker_id":"operator","kind":"HUMAN","enabled":True,"business_functions":["PUBLISHING","STUDIO","ASIA_OPERATIONS","HOLDING_COMPANY"],"allowed_transitions":["READY","LEASED","ACKNOWLEDGED","RETRY_WAIT","FAILED","CANCELLED"],"may_approve":True,"may_execute_human_only_actions":True},
          {"worker_id":"ai-worker","kind":"AI","enabled":True,"business_functions":["PUBLISHING","STUDIO","ASIA_OPERATIONS","HOLDING_COMPANY"],"allowed_transitions":["LEASED","ACKNOWLEDGED","RETRY_WAIT","FAILED","READY"],"may_approve":False,"may_execute_human_only_actions":False}
        ],"authenticated_identities":[{"github_login":"mikehosley","principal_id":"operator","role_ids":["operator"],"scopes":["trigger:MESSAGE_RECEIVED","trigger:FILE_RECEIVED","trigger:ATOM_REQUESTED","trigger:VOICE_REQUESTED","trigger:CI_FAILED","trigger:TASK_OVERDUE","trigger:AUDIT_PASSED","trigger:PRODUCTION_COMPLETED","ack:LEASED","ack:ACKNOWLEDGED","ack:RETRY_WAIT","ack:FAILED","ack:CANCELLED"],"enabled":True}]}
        self.queue={"schema_version":"1.0.0","queue_id":"atomic-taxonomy-primary","updated_at":"2026-12-19T00:00:00Z","revision":0,"messages":[]}
        self.tmp=tempfile.TemporaryDirectory(); root=pathlib.Path(self.tmp.name)
        self.registry=root/"trigger-registry.json"; self.registry.write_text(dispatcher.REGISTRY.read_text())
        self.q=root/"queue.json"; self.q.write_text(json.dumps(self.queue))
        self.w=root/"workers.json"; self.w.write_text(json.dumps(self.workers))
        self.events=root/"events.jsonl"; self.board=root/"BOARD.md"; self.jobs=root/"jobs"
        self.patch=patch.multiple(dispatcher,REGISTRY=self.registry,QUEUE=self.q,WORKERS=self.w,EVENTS=self.events,BOARD=self.board,JOBS=self.jobs)
        self.patch.start()
    def tearDown(self):
        self.patch.stop(); self.tmp.cleanup()
    def dispatch(self, actor="mikehosley", sender="mikehosley", payload=None):
        return dispatcher.dispatch("MESSAGE_RECEIVED",payload or {"message_id":"msg-0001"},actor,sender,"commit:abc;run:123")
    def test_registry_has_eight_triggers(self):
        self.assertEqual(len(json.loads(dispatcher.REGISTRY.read_text())["triggers"]),8)
    def test_unrecognized_sender_rejected_before_queue_or_ledger_write(self):
        with self.assertRaisesRegex(ValueError,"unrecognized"):
            self.dispatch(actor="outsider",sender="outsider")
        self.assertEqual(json.loads(self.q.read_text())["messages"],[])
        self.assertFalse(self.events.exists())
    def test_sender_mismatch_rejected(self):
        with self.assertRaisesRegex(ValueError,"sender"):
            self.dispatch(actor="mikehosley",sender="spoofed")
        self.assertEqual(json.loads(self.q.read_text())["messages"],[])
    def test_protected_payload_fields_rejected(self):
        with self.assertRaisesRegex(ValueError,"override protected"):
            self.dispatch(payload={"message_id":"x","principal_id":"operator"})
    def test_wrong_role_or_principal_rejected(self):
        with self.assertRaisesRegex(ValueError,"role_id"):
            auth.resolve_identity(self.workers,"mikehosley","mikehosley","operator","quality_auditor","trigger:MESSAGE_RECEIVED")
        with self.assertRaisesRegex(ValueError,"principal_id"):
            auth.resolve_identity(self.workers,"mikehosley","mikehosley","ai-worker","operator","trigger:MESSAGE_RECEIVED")
    def test_dispatch_is_idempotent_and_ledger_records_identity(self):
        first=self.dispatch()
        second=self.dispatch()
        self.assertEqual(first["status"],"dispatched")
        self.assertEqual(second["status"],"duplicate_skipped")
        q=json.loads(self.q.read_text()); event=dispatcher.read_events()[0]
        self.assertEqual(len(q["messages"]),1)
        self.assertEqual(event["authenticated_actor"],"mikehosley")
        self.assertEqual(event["principal_id"],"operator")
        self.assertEqual(event["authorized_scope"],"trigger:MESSAGE_RECEIVED")
        self.assertTrue(event["evidence"]["reference"])
        self.assertTrue((self.jobs/first["message_id"]/"outputs").is_dir())
    def test_acknowledgement_rejects_spoofed_principal(self):
        result=self.dispatch()
        with self.assertRaisesRegex(ValueError,"principal_id"):
            dispatcher.acknowledge(result["message_id"],"LEASED","mikehosley","mikehosley","ai-worker","operator","commit:abc")
    def test_acknowledgement_requires_authenticated_identity_and_evidence(self):
        result=self.dispatch()
        with self.assertRaisesRegex(ValueError,"unrecognized"):
            dispatcher.acknowledge(result["message_id"],"LEASED","not-registered","not-registered","operator","operator","commit:abc")
        leased=dispatcher.acknowledge(result["message_id"],"LEASED","mikehosley","mikehosley","operator","operator","commit:abc")
        done=dispatcher.acknowledge(result["message_id"],"ACKNOWLEDGED","mikehosley","mikehosley","operator","operator","artifact:sha256:abc")
        self.assertEqual(leased["status"],"LEASED")
        self.assertEqual(done["status"],"ACKNOWLEDGED")
        events=dispatcher.read_events()
        for event in events:
            for field in ("authenticated_actor","principal_id","authorized_scope","evidence"):
                self.assertTrue(event.get(field),field)
if __name__=="__main__": unittest.main()
