import json, pathlib, tempfile, unittest
from unittest.mock import patch
import dispatcher

class DispatcherTests(unittest.TestCase):
    def test_registry_has_eight_triggers(self):
        self.assertEqual(len(json.loads(dispatcher.REGISTRY.read_text())["triggers"]), 8)

    def test_payload_cannot_override_execution_fields(self):
        with self.assertRaisesRegex(ValueError, "override protected"):
            dispatcher.dispatch("MESSAGE_RECEIVED", {"message_id":"x","worker_id":"operator"})

    def test_unknown_trigger_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown trigger"):
            dispatcher.dispatch("NOPE", {"message_id":"x"})

    def test_missing_idempotency_rejected(self):
        with self.assertRaisesRegex(ValueError, "missing idempotency"):
            dispatcher.dispatch("MESSAGE_RECEIVED", {"subject":"missing"})

    def test_assetos_is_not_a_generated_destination(self):
        self.assertEqual(str(dispatcher.JOBS.relative_to(dispatcher.ROOT)), "ops/jobs")

    def test_dispatch_is_idempotent_and_creates_job_shell(self):
        workers = {"workers":[
            {"worker_id":"operator","kind":"HUMAN","enabled":True,"business_functions":["PUBLISHING","STUDIO","ASIA_OPERATIONS","HOLDING_COMPANY"],"allowed_transitions":["READY","LEASED","ACKNOWLEDGED","CANCELLED"],"may_approve":True,"may_execute_human_only_actions":True},
            {"worker_id":"ai-worker","kind":"AI","enabled":True,"business_functions":["PUBLISHING","STUDIO","ASIA_OPERATIONS","HOLDING_COMPANY"],"allowed_transitions":["READY","LEASED","ACKNOWLEDGED","RETRY_WAIT","FAILED"],"may_approve":False,"may_execute_human_only_actions":False}
        ]}
        queue = {"schema_version":"1.0.0","queue_id":"atomic-taxonomy-primary","updated_at":"2026-12-19T00:00:00Z","revision":0,"messages":[]}
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp)
            registry=root/"trigger-registry.json"; registry.write_text(dispatcher.REGISTRY.read_text())
            q=root/"queue.json"; q.write_text(json.dumps(queue))
            w=root/"workers.json"; w.write_text(json.dumps(workers))
            events=root/"events.jsonl"; board=root/"BOARD.md"; jobs=root/"jobs"
            with patch.multiple(dispatcher, REGISTRY=registry, QUEUE=q, WORKERS=w, EVENTS=events, BOARD=board, JOBS=jobs):
                first=dispatcher.dispatch("MESSAGE_RECEIVED", {"message_id":"msg-0001","subject":"Test message"})
                second=dispatcher.dispatch("MESSAGE_RECEIVED", {"message_id":"msg-0001","subject":"Test message"})
                self.assertEqual(first["status"],"dispatched")
                self.assertEqual(second["status"],"duplicate_skipped")
                self.assertEqual(len(json.loads(q.read_text())["messages"]),1)
                self.assertEqual(len(dispatcher.read_events()),1)
                shell=jobs/first["message_id"]
                self.assertTrue((shell/"job.json").is_file())
                self.assertTrue((shell/"outputs").is_dir())
                self.assertTrue((shell/"evidence").is_dir())

    def test_acknowledgement_uses_message_routing_transitions(self):
        workers = {"workers":[
            {"worker_id":"operator","kind":"HUMAN","enabled":True,"business_functions":["PUBLISHING","STUDIO","ASIA_OPERATIONS","HOLDING_COMPANY"],"allowed_transitions":["READY","LEASED","ACKNOWLEDGED","CANCELLED"],"may_approve":True,"may_execute_human_only_actions":True},
            {"worker_id":"ai-worker","kind":"AI","enabled":True,"business_functions":["PUBLISHING","STUDIO","ASIA_OPERATIONS","HOLDING_COMPANY"],"allowed_transitions":["READY","LEASED","ACKNOWLEDGED","RETRY_WAIT","FAILED"],"may_approve":False,"may_execute_human_only_actions":False}
        ]}
        queue={"schema_version":"1.0.0","queue_id":"atomic-taxonomy-primary","updated_at":"2026-12-19T00:00:00Z","revision":0,"messages":[]}
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp); registry=root/"trigger-registry.json"; registry.write_text(dispatcher.REGISTRY.read_text())
            q=root/"queue.json"; q.write_text(json.dumps(queue)); w=root/"workers.json"; w.write_text(json.dumps(workers))
            events=root/"events.jsonl"; board=root/"BOARD.md"; jobs=root/"jobs"
            with patch.multiple(dispatcher, REGISTRY=registry, QUEUE=q, WORKERS=w, EVENTS=events, BOARD=board, JOBS=jobs):
                result=dispatcher.dispatch("ATOM_REQUESTED", {"atom_id":"atom-0001"})
                mid=result["message_id"]
                leased=dispatcher.acknowledge(mid,"LEASED","ai-worker")
                completed=dispatcher.acknowledge(mid,"ACKNOWLEDGED","ai-worker","ops/jobs/"+mid+"/evidence/verification.json")
                self.assertEqual(leased["status"],"LEASED")
                self.assertEqual(completed["status"],"ACKNOWLEDGED")
                self.assertEqual(json.loads(q.read_text())["messages"][0]["status"],"ACKNOWLEDGED")
                self.assertEqual(len(dispatcher.read_events()),3)

if __name__=="__main__": unittest.main()
