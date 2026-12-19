import unittest
from ops.studio.runtime_worker import executor

class WorkerTests(unittest.TestCase):
    def setUp(self):
        self.assignment = {"message_id":"m1","command_id":"studio-tests"}
        self.lease = {"worker_id":"worker","message_id":"m1",
                      "status":"REMOTE_CONFIRMED","claim_id":"c1"}
    def test_execute(self):
        run = executor(lambda:"worker",lambda cmd:{"exit_code":0},
                       lambda *args:"evidence/1")
        self.assertEqual(run(self.assignment,self.lease)["status"],"COMPLETED")
    def test_wrong_actor(self):
        run = executor(lambda:"other",lambda cmd:self.fail("executed"),None)
        with self.assertRaises(RuntimeError):
            run(self.assignment,self.lease)
    def test_missing_evidence(self):
        run = executor(lambda:"worker",lambda cmd:{"exit_code":0},lambda *args:"")
        with self.assertRaises(RuntimeError):
            run(self.assignment,self.lease)
