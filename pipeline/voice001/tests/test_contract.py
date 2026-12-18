import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ContractTests(unittest.TestCase):
    def test_pinned_upstream(self):
        d=json.loads((ROOT/"voice001.contract.json").read_text())
        self.assertEqual(d["upstream"]["commit"],"6d51ffceafbf240145619af4c92408a6e54b7924")
        self.assertEqual(d["upstream"]["target"],"GPT-SoVITS v2")
    def test_training_not_authorized_or_claimed(self):
        d=json.loads((ROOT/"voice001.contract.json").read_text())
        self.assertEqual(d["status"],"execution_package_prepared_training_not_run")
        self.assertEqual(d["cost_approval"]["approval_status"],"not_authorized_in_this_commit")
        self.assertTrue(d["dataset_expectations"]["raw_audio_must_remain_private"])
if __name__=="__main__": unittest.main()
