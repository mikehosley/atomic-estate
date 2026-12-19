import unittest
from learning_composition import compose

def atom(key,kind,deps=()):
    return {"id":key,"kind":kind,"purpose":"synthetic fixture","acceptance":"demonstrate "+key,"recovery":"revise fixture","provenance":"synthetic only","risk":"low","inputs":[],"outputs":[key],"dependencies":list(deps),"source":{"authority":"fixture","version":"1","locator":key,"rights":"synthetic"}}

class CompositionTests(unittest.TestCase):
    def setUp(self):
        self.atoms=[atom("L1","learnable"),atom("L2","learnable",["L1"]),atom("T1","teachable"),atom("T2","teachable")]
        self.pairs={"L1":"T1","L2":"T2"}
    def test_prerequisite_order(self):
        self.assertEqual([x["learnable"] for x in compose(self.atoms,self.pairs,["L2"],{})],["L1","L2"])
    def test_mastery_requires_evidence(self):
        self.assertEqual(len(compose(self.atoms,self.pairs,["L2"],{"L1":{"status":"mastered"}})),2)
        self.assertEqual(len(compose(self.atoms,self.pairs,["L2"],{"L1":{"status":"mastered","evidence_ref":"fixture-assessment"}})),1)
    def test_cycle(self):
        self.atoms[0]["dependencies"]=["L2"]
        with self.assertRaises(ValueError):
            compose(self.atoms,self.pairs,["L2"],{})
    def test_missing_pair(self):
        with self.assertRaises(KeyError):
            compose(self.atoms,{"L1":"T1"},["L2"],{})
