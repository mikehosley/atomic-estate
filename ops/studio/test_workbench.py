import unittest
from gateway import discover
from workbench import prepare, mount_candidate, compare

class WorkbenchTests(unittest.TestCase):
    def test_all_benches(self):
        expected={"acquisition","curriculum","editorial","audio","visual","video","publishing","commercial","engineering","quality","onboarding","executive"}
        self.assertEqual({s["silo"] for s in discover()},expected)
        for silo in expected:
            with self.subTest(silo=silo):
                self.assertEqual(prepare(silo)["department"],silo)
                self.assertFalse(mount_candidate(silo,"fixture.tool","1")["live_execution_authorized"])
    def test_unknown(self):
        with self.assertRaises(ValueError): prepare("unknown")
    def test_comparison(self):
        a={"tool":"a","version":"1","input_ref":"fixture","evidence_ref":"fixture:a"}
        b=dict(a,tool="b",evidence_ref="fixture:b")
        self.assertEqual(compare([a,b])["selection"],"review_required")
        with self.assertRaises(ValueError): compare([a,a])
        with self.assertRaises(ValueError): compare([a,dict(b,input_ref="other")])
