"""Evidence-only BI and capacity governor; never infers publication lifecycle."""
from __future__ import annotations
import json, math, os, sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "ops/validators"))
sys.path.insert(0, str(ROOT / "ops/control-plane"))
from managerial_intelligence import executive_metadata
POLICY_PATH = ROOT / "ops/control-plane/capacity-policy.json"
EVENTS_PATH = ROOT / "ops/message-routing/events.jsonl"
EVENT_TYPES = {"opportunity.discovered","opportunity.qualified","opportunity.execution_authorized","opportunity.revenue_verified","opportunity.completed","opportunity.rejected","resource.consumed","cost.recorded"}

def number(v: Any, integer: bool = False) -> bool:
    return (type(v) is int if integer else type(v) in (int,float)) and math.isfinite(v) and v >= 0

def validate_policy(p: Any) -> dict:
    if not isinstance(p,dict) or set(p)!={"schema_version","timezone","entities"} or p["schema_version"]!="1.0.0" or p["timezone"]!="Asia/Phnom_Penh" or not isinstance(p["entities"],dict):
        raise ValueError("invalid capacity policy envelope")
    required={"discovery_ceiling","backlog_ceiling","processing_budget_usd","min_conversion_efficiency","pause_condition"}
    for eid,c in p["entities"].items():
        if not isinstance(eid,str) or not eid.strip() or not isinstance(c,dict) or set(c)!=required: raise ValueError(f"{eid}: incomplete or unknown policy fields")
        if not number(c["discovery_ceiling"],True) or c["discovery_ceiling"]<1 or not number(c["backlog_ceiling"],True) or c["backlog_ceiling"]<1: raise ValueError(f"{eid}: ceilings must be positive integers")
        if not number(c["processing_budget_usd"]) or not number(c["min_conversion_efficiency"]) or c["pause_condition"]!="ANY_CEILING_REACHED": raise ValueError(f"{eid}: invalid budget, conversion threshold or pause condition")
    return p["entities"]

def parse_events(raw: str):
    accepted, errors, seen = [], [], set()
    required={"event_id","timestamp","event_type","entity_id","actor","evidence_ref"}
    for line_no,line in enumerate(raw.splitlines(),1):
        if not line.strip(): continue
        try:
            e=json.loads(line)
            if not isinstance(e,dict) or not required<=set(e): raise ValueError("event object missing required fields")
            if not all(isinstance(e[k],str) and e[k].strip() for k in required): raise ValueError("required event fields must be non-empty strings")
            if e["event_id"] in seen: raise ValueError("duplicate event_id")
            seen.add(e["event_id"])
            if e["event_type"] not in EVENT_TYPES: raise ValueError("unsupported event_type")
            dt=datetime.fromisoformat(e["timestamp"].replace("Z","+00:00"))
            if dt.tzinfo is None: raise ValueError("timestamp requires timezone")
            typ=e["event_type"]
            if typ.startswith("opportunity.") and (not isinstance(e.get("opportunity_id"),str) or not e["opportunity_id"].strip()): raise ValueError("opportunity event requires opportunity_id")
            if typ=="opportunity.qualified" and not number(e.get("qualified_usable_outputs"),True): raise ValueError("qualification requires qualified_usable_outputs")
            if typ=="resource.consumed" and not number(e.get("processing_resources_consumed")): raise ValueError("resource event requires processing_resources_consumed")
            if typ=="cost.recorded" and not number(e.get("cost_usd")): raise ValueError("cost event requires cost_usd")
            if typ=="opportunity.revenue_verified" and not number(e.get("revenue_usd")): raise ValueError("verified revenue requires revenue_usd")
            if typ=="opportunity.execution_authorized":
                from packet_validator import validate_execution_promotion
                validate_execution_promotion(e)
            accepted.append(e)
        except Exception as exc: errors.append(f"line {line_no}: {exc}")
    valid, stages = [], defaultdict(set)
    for e in accepted:
        typ=e["event_type"]
        if not typ.startswith("opportunity."):
            valid.append(e)
            continue
        key=(e["entity_id"],e["opportunity_id"])
        prior=stages[key]
        terminal={"opportunity.completed","opportunity.rejected"}
        prereq={
            "opportunity.discovered": set(),
            "opportunity.qualified": {"opportunity.discovered"},
            "opportunity.execution_authorized": {"opportunity.qualified"},
            "opportunity.revenue_verified": {"opportunity.execution_authorized"},
            "opportunity.completed": {"opportunity.discovered"},
            "opportunity.rejected": {"opportunity.discovered"},
        }[typ]
        if not prereq <= prior or typ in prior or (prior & terminal):
            errors.append(f"event {e['event_id']}: invalid or out-of-order opportunity transition")
            continue
        prior.add(typ)
        valid.append(e)
    return valid,errors

def build_report(policy: Any, raw: str, now: datetime | None = None) -> dict:
    configured=validate_policy(policy)
    events,errors=parse_events(raw)
    grouped=defaultdict(list)
    for e in events: grouped[e["entity_id"]].append(e)
    rows=[]
    for eid in sorted(set(configured)|set(grouped)):
        ev=grouped.get(eid,[]); cfg=configured.get(eid)
        def ids(kind): return {e["opportunity_id"] for e in ev if e["event_type"]==kind}
        discovered=ids("opportunity.discovered"); qualified=ids("opportunity.qualified"); authorized=ids("opportunity.execution_authorized")
        revenue_ids=ids("opportunity.revenue_verified"); terminal=ids("opportunity.rejected")|ids("opportunity.completed")
        backlog=len(discovered-qualified-terminal)
        outs=[e["qualified_usable_outputs"] for e in ev if e["event_type"]=="opportunity.qualified"]
        resources=[e["processing_resources_consumed"] for e in ev if e["event_type"]=="resource.consumed"]
        costs=[e["cost_usd"] for e in ev if e["event_type"]=="cost.recorded"]
        revenues=[e["revenue_usd"] for e in ev if e["event_type"]=="opportunity.revenue_verified"]
        out=sum(outs) if outs else None; res=sum(resources) if resources else None
        efficiency=out/res if out is not None and res not in (None,0) else None
        cost=sum(costs) if costs else None; revenue=sum(revenues) if revenues else None
        status="NO POLICY"; reasons=[]
        if cfg:
            hits=[]
            if len(discovered)>=cfg["discovery_ceiling"]: hits.append("discovery_ceiling")
            if backlog>=cfg["backlog_ceiling"]: hits.append("backlog_ceiling")
            if cost is not None and cost>=cfg["processing_budget_usd"]: hits.append("processing_budget_usd")
            if hits: status,reasons="PAUSED",hits
            elif efficiency is None: status,reasons="THROTTLED",["conversion efficiency: NO VERIFIED EVIDENCE"]
            elif efficiency<cfg["min_conversion_efficiency"]: status,reasons="THROTTLED",["conversion efficiency below policy minimum"]
            else: status="OK"
        rows.append({"entity_id":eid,"funnel":{"suspects":len(discovered-qualified-terminal),"prospects":len(qualified-authorized-terminal),"best_few":len(authorized-revenue_ids-terminal),"revenue":len(revenue_ids)},"discovery_count":len(discovered),"unprocessed_backlog":backlog,"qualified_usable_outputs":out,"processing_resources_consumed":res,"conversion_efficiency":efficiency,"actual_cost_usd":cost,"verified_revenue_usd":revenue,"governor_status":status,"governor_reasons":reasons,"policy_configured":cfg is not None})
    stamp=(now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    return {"report_version":"1.0.0","cycle_timestamp_utc":stamp.isoformat().replace("+00:00","Z"),"cycle_timestamp_ict":stamp.astimezone(__import__("zoneinfo").ZoneInfo("Asia/Phnom_Penh")).isoformat(),"source_files":["ops/control-plane/capacity-policy.json","ops/message-routing/events.jsonl"],"evidence_event_count":len(events),"exception_count":len(errors),"exceptions":errors,"entities":rows,"bottlenecks":[{"entity_id":r["entity_id"],"status":r["governor_status"],"reasons":r["governor_reasons"]} for r in rows if r["governor_status"] in {"PAUSED","THROTTLED"}],"repair_outcomes":[],"repair_mode":"RECOMMEND_ONLY","promotion_policy":"No automatic promotion; execution requires assigned_owner, budget_ceiling_usd, business_objective and acceptance_criteria."}

def main() -> int:
    report=build_report(json.loads(POLICY_PATH.read_text()),EVENTS_PATH.read_text())
    report["managerial_intelligence"]=executive_metadata(report)
    sys.path.insert(0, str(ROOT / "ops/message-routing"))
    from communication_guard import snapshot_report
    report["communication_guardrails"]=snapshot_report()
    rendered=json.dumps(report,indent=2,sort_keys=True)
    print(rendered)
    summary=os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a",encoding="utf-8") as f: f.write("# Atomic Taxonomy BI reporting cycle\n\n" + rendered + "\n")
    return 0

if __name__=="__main__": sys.exit(main())
