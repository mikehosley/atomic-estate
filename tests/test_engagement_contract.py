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
if __name__=="__main__": unittest.main()
