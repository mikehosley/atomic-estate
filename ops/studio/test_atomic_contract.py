import unittest
from atomic_contract import validate, verification_policy

class AtomicContractTests(unittest.TestCase):
    def atom(self,**changes):
        return dict({"id":"fixture-1","kind":"construction","purpose":"fixture","acceptance":"assert output","recovery":"revert fixture","provenance":"fixture only","risk":"low","inputs":[],"outputs":["artifact"],"dependencies":[]},**changes)
    def test_risk(self):
        for risk,policy in (("low","audit_only"),("moderate","asynchronous_targeted"),("high","before_activation")):
            self.assertEqual(verification_policy(self.atom(risk=risk)),policy)
    def test_invalid(self):
        for changes in ({"outputs":[]},{"dependencies":["fixture-1"]},{"inputs":["x","x"]},{"risk":"unknown"},{"purpose":""},{"kind":"objective"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                validate(self.atom(**changes))
    def test_curriculum_source(self):
        source={"authority":"fixture authority","version":"fixture version","locator":"fixture locator","rights":"fixture only"}
        self.assertEqual(validate(self.atom(kind="teachable",source=source))["source"],source)

if __name__=="__main__":
    unittest.main()
