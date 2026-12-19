import json, unittest
import dispatcher
class DispatcherTests(unittest.TestCase):
    def test_registry_has_eight_triggers(self):
        self.assertEqual(len(json.loads(dispatcher.REGISTRY.read_text())["triggers"]),8)
    def test_payload_cannot_override_execution_fields(self):
        with self.assertRaisesRegex(ValueError,"override protected"):
            dispatcher.dispatch("MESSAGE_RECEIVED",{"message_id":"x","worker_id":"operator"})
    def test_unknown_trigger_rejected(self):
        with self.assertRaisesRegex(ValueError,"unknown trigger"):
            dispatcher.dispatch("NOPE",{"message_id":"x"})
    def test_missing_idempotency_rejected(self):
        with self.assertRaisesRegex(ValueError,"missing idempotency"):
            dispatcher.dispatch("MESSAGE_RECEIVED",{"subject":"missing"})
    def test_assetos_is_not_a_generated_destination(self):
        self.assertEqual(str(dispatcher.JOBS.relative_to(dispatcher.ROOT)),"ops/jobs")
if __name__=="__main__": unittest.main()
