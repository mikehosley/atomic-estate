"""Evidence-driven capacity and business intelligence tests."""
import importlib.util
import json
import pathlib
import sys
import unittest
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "ops/validators"))
SPEC = importlib.util.spec_from_file_location("control_plane", ROOT / "ops/control-plane/control_plane.py")
cp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cp)

POLICY = {"schema_version":"1.0.0","timezone":"Asia/Phnom_Penh","entities":{"acquisition":{"discovery_ceiling":5,"backlog_ceiling":2,"processing_budget_usd":50.0,"min_conversion_efficiency":0.5,"pause_condition":"ANY_CEILING_REACHED"}}}
def event(event_id, event_type, **extra):
    return {"event_id":event_id,"timestamp":"2026-12-19T04:00:00Z","event_type":event_type,"entity_id":"acquisition","actor":"operator","evidence_ref":"ops/evidence.md",**extra}
def ledger(*events):
    return "\n".join(json.dumps(e) for e in events)

class PolicyValidationTests(unittest.TestCase):
    def test_empty_policy_is_valid_and_has_no_invented_entities(self):
        self.assertEqual(cp.validate_policy({"schema_version":"1.0.0","timezone":"Asia/Phnom_Penh","entities":{}}),{})
    def test_each_entity_requires_all_five_policy_fields(self):
        broken=json.loads(json.dumps(POLICY)); broken["entities"]["acquisition"].pop("backlog_ceiling")
        with self.assertRaises(ValueError): cp.validate_policy(broken)
    def test_negative_ceiling_rejected(self):
        broken=json.loads(json.dumps(POLICY)); broken["entities"]["acquisition"]["discovery_ceiling"]=-1
        with self.assertRaises(ValueError): cp.validate_policy(broken)
    def test_policy_schema_declares_all_five_controls(self):
        schema=json.loads((ROOT/"ops/control-plane/capacity-policy.schema.json").read_text())
        required=set(schema["properties"]["entities"]["additionalProperties"]["required"])
        self.assertEqual(required,{"discovery_ceiling","backlog_ceiling","processing_budget_usd","min_conversion_efficiency","pause_condition"})

class EventEvidenceTests(unittest.TestCase):
    def test_invalid_json_and_duplicate_event_ids_become_exceptions(self):
        raw='not-json\n'+ledger(event("same","opportunity.discovered",opportunity_id="o1"))+"\n"+ledger(event("same","opportunity.discovered",opportunity_id="o2"))
        accepted,errors=cp.parse_events(raw)
        self.assertEqual(len(accepted),1); self.assertEqual(len(errors),2)
    def test_timezone_required(self):
        e=event("e1","opportunity.discovered",opportunity_id="o1"); e["timestamp"]="2026-12-19T04:00:00"
        self.assertEqual(len(cp.parse_events(ledger(e))[1]),1)

    def test_out_of_order_funnel_transition_is_excluded(self):
        event_row=event("bad","opportunity.execution_authorized",opportunity_id="not-qualified",assigned_owner="operator",budget_ceiling_usd=10,business_objective="Objective",acceptance_criteria=["Criterion"])
        accepted,errors=cp.parse_events(ledger(event_row))
        self.assertEqual(accepted,[])
        self.assertIn("out-of-order",errors[0])

    def test_execution_authorization_requires_all_promotion_controls(self):
        e=event("e1","opportunity.execution_authorized",opportunity_id="o1")
        self.assertIn("assigned_owner",cp.parse_events(ledger(e))[1][0])

class BusinessMetricsTests(unittest.TestCase):
    def test_funnel_and_financial_metrics_derive_from_events_only(self):
        rows=[
            event("1","opportunity.discovered",opportunity_id="o1"),
            event("2","opportunity.qualified",opportunity_id="o1",qualified_usable_outputs=2),
            event("3","resource.consumed",processing_resources_consumed=4),
            event("4","opportunity.execution_authorized",opportunity_id="o1",assigned_owner="operator",budget_ceiling_usd=10,business_objective="Verified need",acceptance_criteria=["Evidence accepted"]),
            event("5","cost.recorded",cost_usd=7.5),
            event("6","opportunity.revenue_verified",opportunity_id="o1",revenue_usd=20.0),
        ]
        report=cp.build_report(POLICY,ledger(*rows),now=datetime(2026,12,19,tzinfo=timezone.utc))
        row=report["entities"][0]
        self.assertEqual(row["funnel"],{"suspects":0,"prospects":0,"best_few":0,"revenue":1})
        self.assertEqual(row["conversion_efficiency"],0.5)
        self.assertEqual(row["actual_cost_usd"],7.5)
        self.assertEqual(row["verified_revenue_usd"],20.0)
        self.assertEqual(row["governor_status"],"OK")

    def test_ceiling_hit_pauses_entity(self):
        events=[event(str(i),"opportunity.discovered",opportunity_id=f"o{i}") for i in range(1,6)]
        row=cp.build_report(POLICY,ledger(*events))["entities"][0]
        self.assertEqual(row["governor_status"],"PAUSED")
        self.assertIn("discovery_ceiling",row["governor_reasons"])

    def test_missing_metrics_are_null_not_zero(self):
        row=cp.build_report(POLICY,"")["entities"][0]
        self.assertIsNone(row["conversion_efficiency"])
        self.assertIsNone(row["actual_cost_usd"])
        self.assertIsNone(row["verified_revenue_usd"])
        self.assertEqual(row["governor_status"],"THROTTLED")

    def test_no_policy_is_not_falsely_reported_as_ok(self):
        report=cp.build_report({"schema_version":"1.0.0","timezone":"Asia/Phnom_Penh","entities":{}},"")
        self.assertEqual(report["entities"],[])

    def test_report_is_recommend_only_and_records_exceptions(self):
        report=cp.build_report(POLICY,"bad-json")
        self.assertEqual(report["repair_mode"],"RECOMMEND_ONLY")
        self.assertEqual(report["repair_outcomes"],[])
        self.assertEqual(report["exception_count"],1)

if __name__=="__main__": unittest.main(verbosity=2)
