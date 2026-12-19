import copy
import importlib.util
import pathlib
import unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("managerial_intelligence", ROOT / "ops/control-plane/managerial_intelligence.py")
mi = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mi)

class ManagerialIntelligenceTests(unittest.TestCase):
    def test_policy_and_protected_boundary(self):
        import json
        p = mi.validate_policy(json.loads(mi.POLICY_PATH.read_text()))
        self.assertEqual(p["protected_boundary"], "PRESERVE_DO_NOT_RETIRE")
        self.assertFalse(p["benchmark"]["spending_authority"])
    def test_policy_drift_fails_closed(self):
        p = copy.deepcopy(mi.EXPECTED)
        p["authority_mode"] = "AUTO"
        with self.assertRaises(ValueError):
            mi.validate_policy(p)
    def test_empty_evidence_never_invents_value(self):
        result = mi.executive_metadata({"entities": [], "evidence_event_count": 0, "exception_count": 0, "source_files": []})
        self.assertIsNone(result["verified_revenue_usd"])
        self.assertIsNone(result["beneficiary_outcomes"])
        self.assertFalse(result["execution_authorized_by_report"])
    def test_partial_financial_evidence_remains_unknown(self):
        result = mi.executive_metadata({"entities": [{"actual_cost_usd": 2, "verified_revenue_usd": 10}, {"actual_cost_usd": None, "verified_revenue_usd": 3}], "evidence_event_count": 3, "exception_count": 1, "source_files": []})
        self.assertIsNone(result["actual_cost_usd"])
        self.assertEqual(result["verified_revenue_usd"], 13)
        self.assertEqual(result["exception_count"], 1)

    def test_operational_authority_never_overrides_reserved_action(self):
        workers={"human_only_actions":["PRODUCTION_RELEASE","SPENDING","ASSETOS_CHANGE"]}
        for action in workers["human_only_actions"]:
            self.assertEqual(mi.classify_authority("authorized_gmail_dispatch",action,workers),"RESERVED")
        self.assertEqual(mi.classify_authority("authorized_gmail_dispatch","ORDINARY",workers),"AUTOMATIC")
        self.assertEqual(mi.classify_authority("deploy","ORDINARY",workers),"CONDITIONAL")
        self.assertEqual(mi.classify_authority("unrecognized","ORDINARY",workers),"RESERVED")
        self.assertEqual(mi.classify_authority("authorized_gmail_dispatch","ORDINARY",{}),"RESERVED")
    def test_authority_policy_cannot_grant_execution_or_spending(self):
        for key,value in (("classification_grants_execution",True),("incremental_budget_usd",1),("reporting_throttles_execution",True)):
            p=copy.deepcopy(mi.EXPECTED)
            p["operational_authority"][key]=value
            with self.assertRaises(ValueError): mi.validate_policy(p)
