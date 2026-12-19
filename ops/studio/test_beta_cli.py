import json,subprocess,sys,unittest
from pathlib import Path
class CliTests(unittest.TestCase):
    def test_mixed_batch(self):
        p=subprocess.run([sys.executable,str(Path(__file__).with_name("beta_cli.py"))],input=json.dumps([{},{"mode":"synthetic","canonical_task_id":"TEST","tool":"studio.echo"}]),text=True,capture_output=True)
        self.assertEqual(p.returncode,2)
        self.assertEqual(json.loads(p.stdout)["evidence"]["total"],2)
