"""Read-only notice eligibility. No credentials, sending, claims or approvals."""
import datetime as dt
import json
import re
import sys
from pathlib import Path
import engine

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "control-plane"))
from managerial_intelligence import classify_authority
ID = re.compile(r"[A-Z0-9][A-Z0-9._:-]{7,127}")
SHA = re.compile(r"[0-9a-f]{40}")
FIXED = {"schema_version":"1.0.0","policy_id":"AT-MGMT-001-COMMUNICATION",
         "default_deny":True,"transport":"GMAIL_INTERNAL","recipient_alias":"OWNER_MAILBOX",
         "incremental_budget_usd":0,"protected_boundary":"PRESERVE_DO_NOT_RETIRE",
         "execution_authority":False,"release_authority":False}
STATES = {"ENQUEUED":"READY","RETRY_RELEASED":"READY","FAILED":"FAILED",
          "ACKNOWLEDGED":"ACKNOWLEDGED","DEAD_LETTERED":"DEAD_LETTER"}
def valid_id(value):
    return isinstance(value,str) and ID.fullmatch(value) is not None

def validate_policy(p):
    if not isinstance(p,dict) or set(p)!=set(FIXED)|{"notice_routes"}:
        raise ValueError("unknown or missing policy fields")
    if any(type(p[k]) is not type(v) or p[k]!=v for k,v in FIXED.items()):
        raise ValueError("guardrail changed")
    routes=p["notice_routes"]
    if not isinstance(routes,dict): raise ValueError("invalid notice routes")
    for mid,r in routes.items():
        if not valid_id(mid) or not isinstance(r,dict) or set(r)!={"provider","classification","task_ref"}:
            raise ValueError("invalid notice route")
        if r["provider"]!="GEMINI" or r["classification"]!="PUBLIC_SAFE":
            raise ValueError("unapproved provider or classification")
        t=r["task_ref"]
        if not isinstance(t,dict) or set(t)!={"repository","path","commit_sha"}:
            raise ValueError("pinned task reference required")
        if t["repository"]!="mikehosley/atomic-estate" or not isinstance(t["commit_sha"],str) or not SHA.fullmatch(t["commit_sha"]):
            raise ValueError("invalid pinned repository")
        if t["path"]!="ops/jobs/"+mid:
            raise ValueError("only canonical job references are permitted")
    return routes

def plan_notices(policy,queue,workers,events,sent_ids,now):
    """Pure plan from validated snapshot. Caller must verify main, pin existence,
    authorized route provenance, recipient, quota and Sent state before dispatch."""
    routes=validate_policy(policy)
    if now.tzinfo is None: raise ValueError("timezone required")
    if engine.validate(queue,workers,events): raise ValueError("invalid routing snapshot")
    if not isinstance(sent_ids,set) or any(not valid_id(x) for x in sent_ids):
        raise ValueError("verified sent identifiers required")
    latest={}
    for e in events:
        if not valid_id(e.get("event_id")): raise ValueError("invalid event identifier")
        latest[e["message_id"]]=e
    notices=[]
    for m in queue["messages"]:
        mid=m["message_id"]; route=routes.get(mid); e=latest.get(mid)
        if not route or not e or e["event_id"] in sent_ids: continue
        if m.get("destination")!="gemini" or m.get("task_ref")!=route["task_ref"]: continue
        worker=next((w for w in workers["workers"] if w["worker_id"]=="gemini"),{})
        if worker.get("kind")!="AI" or worker.get("enabled") is not True or m["business_function"] not in worker.get("business_functions",[]): continue
        if classify_authority("authorized_gmail_dispatch",m.get("action_class"),workers)!="AUTOMATIC" or m.get("approval_required") is not False: continue
        if m.get("blocker") or m.get("board_signal") in {"BLOCKED","NEEDS_APPROVAL"}: continue
        if STATES.get(e["event_type"])!=m["status"]: continue
        if engine.parse_time(e["occurred_at"])>now: continue
        if m["status"]=="READY" and (m.get("board_signal")!="READY" or
            engine.parse_time(m["not_before"])>now or
            (m.get("expires_at") and engine.parse_time(m["expires_at"])<=now) or
            m["attempt_count"]>=m["max_attempts"]): continue
        notices.append({"event_id":e["event_id"],"message_id":mid,"state":m["status"],
                        "recipient_alias":"OWNER_MAILBOX","provider":"GEMINI",
                        "task_ref":route["task_ref"],"execution_authority":False})
    return notices

def snapshot_report():
    policy=json.loads((ROOT/"communication-policy.json").read_text())
    q=json.loads((ROOT/"queue.json").read_text())
    w=json.loads((ROOT/"workers.json").read_text())
    events=engine.read_events(ROOT/"events.jsonl")
    # Empty sent set here is for candidate counting only, not dispatch.
    candidates=plan_notices(policy,q,w,events,set(),dt.datetime.now(dt.timezone.utc))
    return {"policy_id":FIXED["policy_id"],"configured_notice_routes":len(policy["notice_routes"]),
            "snapshot_candidates_before_transport_dedup":len(candidates),
            "verified_deliveries":None,"verified_provider_acknowledgements":None,
            "execution_authority":False,"mode":"READ_ONLY"}

if __name__=="__main__":
    print(json.dumps(snapshot_report(),sort_keys=True))
