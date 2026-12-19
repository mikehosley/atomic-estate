import unittest
from ops.studio.runtime_manager import RuntimeManager

class Host:
    status = "stopped"
    starts = 0
    def inspect(self, service_id):
        return {"service_id":service_id,"status":self.status}
    def start(self, service_id):
        self.starts += 1
        self.status = "running"
    def stop(self, service_id):
        self.status = "stopped"

class ManagerTests(unittest.TestCase):
    def test_idempotent_start(self):
        host = Host()
        manager = RuntimeManager(host,"studio")
        manager.start()
        manager.start()
        self.assertEqual(host.starts,1)
        self.assertEqual(manager.stop()["status"],"stopped")
    def test_recovery(self):
        host = Host()
        manager = RuntimeManager(host,"studio")
        with self.assertRaises(RuntimeError):
            manager.recover(lambda:False)
        self.assertEqual(host.starts,0)
        self.assertEqual(manager.recover(lambda:True)["status"],"running")
