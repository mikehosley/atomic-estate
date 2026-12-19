"""AT-MGMT-001: validate owner policy and project evidence-only executive metadata."""
import json
from pathlib import Path

POLICY_PATH = Path(__file__).with_name("managerial-policy.json")
EXPECTED = {"schema_version":"1.0.0","policy_id":"AT-MGMT-001","management_functions":["planning","organizing","staffing","directing","controlling"],"intelligence_functions":["observation","independent_deliberation","decision","execution_verification","learning","adaptation"],"beneficiary_channels":["family_succession","humanity","clients_and_audiences","founder_legacy","extended_beneficiaries"],"authority_mode":"HUMAN_RESERVED","execution_mode":"AUTHORIZED_CONCURRENT","reporting_checkpoints":["04:00","16:00"],"timezone":"Asia/Phnom_Penh","protected_boundary":"PRESERVE_DO_NOT_RETIRE","metric_status":"EVIDENCE_ONLY","benchmark":{"hypothetical":True,"assets_usd":50000000000,"annual_overhead_usd":1000000,"spending_authority":False}}

EXPECTED["operational_authority"] = {"automatic":["internal_ai_communication","authorized_gmail_dispatch","board_update","task_routing","scheduled_execution","event_driven_execution","approved_acquisition","asset_recovery","controlled_software_repair","independent_deliberation","bi_aggregation","performance_optimization","exception_reporting"],"conditional":["merge","deploy","distribute","commercialize"],"reserved":["new_expenditure","ownership_change","permission_change","unauthorized_disclosure","consequential_commitment","irreversible_action","production_release","protected_enterprise_change"],"mandatory_controls":["identity","scope","confidentiality","ownership","economics","integrity","concurrency","communication","duplication","validation","reversibility","security","capacity","independence","intervention"],"incremental_budget_usd":0,"unknown_action":"RESERVED","classification_grants_execution":False,"reporting_throttles_execution":False}

def classify_authority(activity, action_class, workers, policy=None):
    """Classify only; never grant execution or override existing release/claim gates."""
    p = validate_policy(json.loads(POLICY_PATH.read_text()) if policy is None else policy)
    a = p["operational_authority"]
    reserved = workers.get("human_only_actions") if isinstance(workers, dict) else None
    if not isinstance(reserved, list) or not all(isinstance(x,str) for x in reserved):
        return "RESERVED"
    if action_class != "ORDINARY" or action_class in reserved:
        return "RESERVED"
    if activity in a["automatic"]:
        return "AUTOMATIC"
    if activity in a["conditional"]:
        return "CONDITIONAL"
    return "RESERVED"

def validate_policy(policy):
    if not isinstance(policy, dict) or policy != EXPECTED:
        raise ValueError("AT-MGMT-001: missing or altered operating policy; review required")
    if type(policy["benchmark"]["hypothetical"]) is not bool or type(policy["benchmark"]["spending_authority"]) is not bool:
        raise ValueError("benchmark flags must be boolean")
    a = policy["operational_authority"]
    if type(a["incremental_budget_usd"]) is not int or any(type(a[k]) is not bool for k in ("classification_grants_execution","reporting_throttles_execution")):
        raise ValueError("invalid authority policy types")
    return policy

def executive_metadata(report, policy=None):
    policy = validate_policy(json.loads(POLICY_PATH.read_text()) if policy is None else policy)
    rows = report["entities"]
    def total(key):
        values = [r[key] for r in rows]
        return sum(values) if values and all(v is not None for v in values) else None
    return {
        "policy_id": policy["policy_id"],
        "authority_mode": policy["authority_mode"],
        "execution_mode": policy["execution_mode"],
        "operational_authority": policy["operational_authority"],
        "unnecessary_human_interventions": None,
        "communication_latency_seconds": None,
        "idle_capacity": None,
        "reporting_checkpoints": policy["reporting_checkpoints"],
        "beneficiary_channels": policy["beneficiary_channels"],
        "evidence_event_count": report["evidence_event_count"],
        "exception_count": report["exception_count"],
        "actual_cost_usd": total("actual_cost_usd"),
        "verified_revenue_usd": total("verified_revenue_usd"),
        "decision_latency_seconds": None,
        "human_attention_minutes": None,
        "provider_performance": None,
        "beneficiary_outcomes": None,
        "learning_outcomes": None,
        "unmeasured_status": "NO VERIFIED EVIDENCE",
        "evidence_scope": "Accepted existing BI events; not independently authenticated financial records",
        "execution_authorized_by_report": False,
        "source_files": report["source_files"] + ["ops/control-plane/managerial-policy.json"],
    }
