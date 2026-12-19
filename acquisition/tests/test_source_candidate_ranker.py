import importlib.util, pathlib, unittest, yaml
ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("ranker",ROOT/"tools"/"source_candidate_ranker.py")
ranker=importlib.util.module_from_spec(spec); spec.loader.exec_module(ranker)
POLICY=yaml.safe_load((ROOT/"selection"/"selection-policy.yaml").read_text())
class SourceRankerTests(unittest.TestCase):
 def candidate(self,cid,status,score=5,target="complete_collection"):
  return {"candidate_id":cid,"work_id":"work-1","target_type":target,"rights":{"status":status,"evidence_uri":"https://example.org/rights","jurisdiction":"US","exact_edition_verified":True},"scores":{k:score for k in ranker.FEATURES}}
 def test_rights_hard_gate(self):
  result=ranker.rank({"candidates":[self.candidate("unknown","unknown",5),self.candidate("pd","public_domain",1)]},POLICY)
  self.assertEqual(result["selected_candidate_id"],"pd")
  self.assertEqual(result["ranked_candidates"][1]["disposition"],"quarantine")
 def test_restricted_metadata_only(self):
  self.assertEqual(ranker.evaluate(self.candidate("r","restricted_reference"),POLICY)["disposition"],"metadata_only")
 def test_missing_evidence_quarantines(self):
  c=self.candidate("weak","public_domain"); c["rights"]["evidence_uri"]=""
  self.assertEqual(ranker.evaluate(c,POLICY)["disposition"],"quarantine")
 def test_invalid_score_rejected(self):
  c=self.candidate("bad","public_domain"); c["scores"]["toc_index_and_searchability"]=6
  with self.assertRaises(ValueError): ranker.evaluate(c,POLICY)
if __name__=="__main__": unittest.main()
