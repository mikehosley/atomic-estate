import json, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
VALIDATOR=ROOT/"v2/engagement/tools/validate_engagement.py"
class EngagementContractTests(unittest.TestCase):
    def run_validator(self, root):
        return subprocess.run([sys.executable,str(VALIDATOR),"--root",str(root)],capture_output=True,text=True)
    def test_seed_records_validate(self):
        result=self.run_validator(ROOT/"v2/engagement")
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
    def test_duplicate_method_identity_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"engagement"
            for folder in ["schemas","methods","onboarding","experiments","registries"]: (root/folder).mkdir(parents=True)
            for p in (ROOT/"v2/engagement/schemas").glob("*.schema.json"): (root/"schemas"/p.name).write_bytes(p.read_bytes())
            method=json.loads((ROOT/"v2/engagement/methods/MTH-ENG-0001.json").read_text())
            (root/"methods/a.json").write_text(json.dumps(method))
            (root/"methods/b.json").write_text(json.dumps(method))
            result=self.run_validator(root)
            self.assertEqual(result.returncode,2)
            self.assertIn("duplicate identity",result.stdout)
    def test_student_identifying_field_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"engagement"
            for folder in ["schemas","methods","onboarding","experiments","registries"]: (root/folder).mkdir(parents=True)
            for p in (ROOT/"v2/engagement/schemas").glob("*.schema.json"): (root/"schemas"/p.name).write_bytes(p.read_bytes())
            method=json.loads((ROOT/"v2/engagement/methods/MTH-ENG-0001.json").read_text())
            method["student_name"]="Example Learner"
            (root/"methods/a.json").write_text(json.dumps(method))
            result=self.run_validator(root)
            self.assertEqual(result.returncode,2)
            self.assertIn("prohibited sensitive field",result.stdout)

    def test_pre_registered_experiments_validate_and_remain_planned(self):
        result=self.run_validator(ROOT/"v2/engagement")
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        exp_dir=ROOT/"v2/engagement/experiments"
        youtube=json.loads((exp_dir/"EXP-ENG-0001.json").read_text())
        classroom=json.loads((exp_dir/"EXP-ENG-0002.json").read_text())
        self.assertEqual(youtube["status"],"planned")
        self.assertEqual(classroom["status"],"planned")
        self.assertEqual(youtube["results"],[])
        self.assertEqual(classroom["results"],[])
        self.assertEqual(youtube["method_id"],"MTH-ENG-0004")
        self.assertEqual(classroom["method_id"],"MTH-ENG-0005")

    def test_representative_delivery_scenarios(self):
        methods_dir=ROOT/"v2/engagement/methods"
        classroom=json.loads((methods_dir/"MTH-ENG-0005.json").read_text())
        online=json.loads((methods_dir/"MTH-ENG-0003.json").read_text())
        video=json.loads((methods_dir/"MTH-ENG-0004.json").read_text())
        self.assertIn("classroom",classroom["contexts"])
        self.assertIn("online_learning",online["contexts"])
        self.assertIn("youtube_video",video["contexts"])
        self.assertEqual(set(video["measurement"]["outcomes"]),{"initial_attention","sustained_engagement","completion"})
        self.assertIn("do not prove learning",video["measurement"]["design_guidance"].lower())
        self.assertNotIn("knowledge_acquisition",video["measurement"]["outcomes"])
        self.assertNotIn("application_transfer",video["measurement"]["outcomes"])

if __name__=="__main__": unittest.main()
