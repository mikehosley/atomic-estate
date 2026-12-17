import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from validate_skill_nodes import canonical_hash

VALID={
 "schema_version":"2.0.0","skill_id":"ENG-G3-PHON-014","status":"draft","content_hash":"",
 "identity":{"title":"Phoneme awareness","subject":"English","grade_band":"G3","domain":"phonology","language_locale":"en"},
 "curriculum":{"mappings":[{"framework":"TEST_FRAMEWORK","framework_version":"1.0","subject":"English","grade_or_stage":"Grade 3","standard_code":"TEST-001","descriptor":"Fixture descriptor only; not a real curriculum claim.","mapping_status":"provisional"}]},
 "learning_graph":{"prerequisites":[],"next_skills":[]},
 "source_provenance":{"source_refs":["fixture://source-1"],"rights_status":"unknown","extraction_method":"test fixture"},
 "mcp":{"access_mode":"read_only","allowed_agents":["chatgpt"]},
 "tracks":{"voice_coaching":{"enabled":False,"profile_ref":None,"rubric_ref":None},"distribution":{"availability_tier":"free_scsa","mastery_threshold":0.8,"youtube_asset_refs":[]}},
 "localization":{"overlay_refs":[]}
}

class SkillNodeTests(unittest.TestCase):
    def test_canonical_hash_is_stable_and_ignores_hash_field(self):
        node=dict(VALID); node["content_hash"]=canonical_hash(node); first=node["content_hash"]
        self.assertEqual(first,canonical_hash(node))
        node["content_hash"]="sha256:"+"0"*64
        self.assertEqual(first,canonical_hash(node))
    def test_schema_accepts_valid_fixture(self):
        import json
        from jsonschema import Draft202012Validator
        schema=json.loads((Path(__file__).resolve().parents[3]/"skills-bank/schemas/skill_node.schema.json").read_text())
        node=dict(VALID); node["content_hash"]=canonical_hash(node)
        self.assertEqual([],list(Draft202012Validator(schema).iter_errors(node)))
    def test_schema_rejects_unknown_root_field(self):
        import json
        from jsonschema import Draft202012Validator
        schema=json.loads((Path(__file__).resolve().parents[3]/"skills-bank/schemas/skill_node.schema.json").read_text())
        node=dict(VALID); node["unexpected"]="not allowed"; node["content_hash"]=canonical_hash(node)
        self.assertTrue(list(Draft202012Validator(schema).iter_errors(node)))
if __name__=="__main__":
    unittest.main()
