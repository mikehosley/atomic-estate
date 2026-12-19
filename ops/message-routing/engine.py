#!/usr/bin/env python3
"""Zero-dependency Atomic Taxonomy message-routing control plane."""
import argparse, datetime as dt, json, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[2]
BASE=ROOT/"ops/message-routing"
Q=BASE/"queue.json"; W=BASE/"workers.json"; E=BASE/"events.jsonl"; B=BASE/"BOARD.md"
T={"READY":{"LEASED","CANCELLED"},"LEASED":{"ACKNOWLEDGED","RETRY_WAIT","FAILED","CANCELLED"},"RETRY_WAIT":{"READY","DEAD_LETTER","CANCELLED"},"ACKNOWLEDGED":set(),"FAILED":set(),"DEAD_LETTER":set(),"CANCELLED":set()}
ET={"READY":"ENQUEUED","LEASED":"LEASED","ACKNOWLEDGED":"ACKNOWLEDGED","RETRY_WAIT":"RETRY_SCHEDULED","FAILED":"FAILED","DEAD_LETTER":"DEAD_LETTERED","CANCELLED":"CANCELLED"}
REQ={"message_id","created_at","source","destination","business_function","decision_owner","subject","action","next_step","task_ref","idempotency_key","priority","status","attempt_count","max_attempts","not_before","approval_required"}
END={"ACKNOWLEDGED","FAILED","DEAD_LETTER","CANCELLED"}
HUMAN={"SPENDING","BUDGET_APPROVAL","PURCHASE","HIRING","LEGAL_COMMITMENT","PERMISSION_CHANGE","PRODUCTION_RELEASE","IRREVERSIBLE_ACTION","ASSETOS_CHANGE"}
def load(p): return json.loads(p.read_text(encoding="utf-8"))
def events():
 if not E.exists(): return []
 out=[]
 for n,line in enumerate(E.read_text(encoding="utf-8").splitlines(),1):
  if line.strip():
   try: x=json.loads(line)
   except json.JSONDecodeError as ex: raise ValueError(f"events.jsonl line {n}: {ex}")
   if not isinstance(x,dict): raise ValueError(f"events.jsonl line {n}: event must be object")
   out.append(x)
 return out
def validate(q,w,ev,oldq=None,olde=None):
 err=[]
 if q.get("schema_version")!="1.0.0" or q.get("queue_id")!="atomic-taxonomy-primary": err.append("invalid queue envelope")
 rev=q.get("revision")
 if not isinstance(rev,int) or rev<0: err.append("revision must be non-negative integer")
 ms=q.get("messages")
 if not isinstance(ms,list): return err+["messages must be an array"]
 reg={x["worker_id"]:x for x in w.get("workers",[])}; ids=set(); keys=set()
 for m in ms:
  miss=REQ-set(m)
  if miss: err.append(f"{m.get('message_id','?')}: missing {sorted(miss)}"); continue
  mid=m["message_id"]
  if mid in ids: err.append(f"duplicate permanent message_id: {mid}")
  ids.add(mid)
  if m["idempotency_key"] in keys: err.append(f"duplicate idempotency_key: {m['idempotency_key']}")
  keys.add(m["idempotency_key"])
  if m["status"] not in T: err.append(f"{mid}: invalid status")
  if m["business_function"] not in {"PUBLISHING","HOLDING_COMPANY","STUDIO","ASIA_OPERATIONS"}: err.append(f"{mid}: invalid business_function")
  if not isinstance(m["attempt_count"],int) or not isinstance(m["max_attempts"],int) or not 0<=m["attempt_count"]<=m["max_attempts"]<=20: err.append(f"{mid}: invalid attempt bounds")
  lease=m.get("lease",{}); worker=reg.get(lease.get("worker_id"))
  if m["status"]=="LEASED":
   if not worker or not worker.get("enabled"): err.append(f"{mid}: lease requires enabled registered worker")
   if not lease.get("leased_at") or not lease.get("lease_expires_at"): err.append(f"{mid}: lease timestamps required")
   if worker and m["business_function"] not in worker.get("business_functions",[]): err.append(f"{mid}: worker outside business-function scope")
  if m["approval_required"] and (not m.get("approval_ref") or not reg.get(m.get("approved_by"),{}).get("may_approve")): err.append(f"{mid}: human approval and authorized approver required")
  if m["status"]=="ACKNOWLEDGED" and not m.get("result_ref"): err.append(f"{mid}: completion requires result_ref")
  if m["status"] in {"FAILED","DEAD_LETTER"} and not m.get("last_error_ref"): err.append(f"{mid}: failure requires last_error_ref")
  task=m.get("task_ref",{}); path=task.get("path","")
  if task.get("repository")!="mikehosley/atomic-estate" or not path or path.startswith("/") or ".." in pathlib.PurePosixPath(path).parts: err.append(f"{mid}: invalid task_ref")
  if "assetos" in path.lower() or m.get("action_class")=="ASSETOS_CHANGE": err.append(f"{mid}: AssetOS isolation violation")
  if m.get("action_class") in HUMAN and m["status"] in {"LEASED","ACKNOWLEDGED"} and not (worker and worker.get("may_execute_human_only_actions")): err.append(f"{mid}: human-only action assigned to unauthorized worker")
 event_ids=set()
 for e in ev:
  for k in ("event_id","event_type","occurred_at","message_id","actor"):
   if not e.get(k): err.append(f"event missing {k}")
  if e.get("event_id") in event_ids: err.append(f"duplicate event_id: {e.get('event_id')}")
  event_ids.add(e.get("event_id"))
  if e.get("event_type") not in set(ET.values()): err.append(f"{e.get('event_id')}: invalid event_type")
  if e.get("event_type")=="ACKNOWLEDGED" and (not e.get("evidence_ref") or e.get("acknowledgement") not in {"ACCEPTED","COMPLETED","REJECTED"}): err.append(f"{e.get('event_id')}: acknowledgement requires evidence")
 if olde is not None and ev[:len(olde)]!=olde: err.append("event ledger history rewritten or reordered")
 if oldq is not None:
  old={m["message_id"]:m for m in oldq.get("messages",[])}; new={m["message_id"]:m for m in ms}; added=ev[len(olde or []):]
  for mid,before in old.items():
   after=new.get(mid)
   if after is None: err.append(f"{mid}: permanent message deleted"); continue
   for f in ("message_id","created_at","idempotency_key"):
    if before.get(f)!=after.get(f): err.append(f"{mid}: immutable field changed: {f}")
   if before.get("status")!=after.get("status"):
    target=after.get("status")
    if target not in T.get(before.get("status"),set()): err.append(f"{mid}: illegal transition {before.get('status')} -> {target}")
    if not any(x.get("message_id")==mid and x.get("event_type")==ET.get(target) for x in added): err.append(f"{mid}: missing matching event {ET.get(target)}")
  if rev!=oldq.get("revision",0)+(1 if q!=oldq else 0): err.append("revision must increment exactly once for changed queue")
 return err
def render(q,ev):
 ms=q.get("messages",[]); active=[m for m in ms if m.get("status") not in END]; done=[m for m in ms if m.get("status") in END]
 rank={"NEEDS_APPROVAL":0,"BLOCKED":1,"READY":2,"LEASED":3,"RETRY_WAIT":4}; active.sort(key=lambda m:(rank.get(m.get("board_signal"),5),m.get("due_at","9999"),m.get("message_id","")))
 out=["# Atomic Taxonomy — Shared Message Board","",f"**Queue:** {q.get('queue_id')}  ",f"**Revision:** {q.get('revision',0)}  ",f"**Messages:** {len(ms)} total · {len(active)} active · {len(done)} terminal","","Generated from queue.json and events.jsonl. Manual edits fail CI.","","## Active messages",""]
 if not active: out.append("No active messages.")
 for m in active:
  out += [f"### {m.get('subject')} — {m['message_id']}",f"- **Owner / recipient:** {m.get('destination')} · decision owner: {m.get('decision_owner')}",f"- **Function / priority:** {m.get('business_function')} / {m.get('priority')}",f"- **Action:** {m.get('action')}",f"- **Status:** {m.get('status')}",f"- **Next step:** {m.get('next_step')}",f"- **Due:** {m.get('due_at','Not set')}",f"- **Evidence / blocker:** {m.get('result_ref') or m.get('last_error_ref') or m.get('blocker','Not recorded')}",f"- **Task:** {m.get('task_ref',{}).get('path','')}",""]
 out += ["## Completed and terminal messages",""]
 if not done: out.append("No completed or terminal messages.")
 for m in done: out.append(f"- {m['message_id']} — {m.get('subject')} — {m['status']} — {m.get('result_ref') or m.get('last_error_ref','No evidence reference')}")
 out += ["","## Recent event history",""]
 for e in ev[-20:]: out.append(f"- {e.get('occurred_at')} · {e.get('event_type')} · {e.get('message_id')} · {e.get('actor')}")
 if not ev: out.append("No events recorded.")
 out += ["","---","Operating rules: BOARD_RULES.md.",""]
 return "\n".join(out)
def main():
 p=argparse.ArgumentParser(); p.add_argument("--check-board",action="store_true"); p.add_argument("--reconcile",action="store_true"); a=p.parse_args()
 q=load(Q); w=load(W); ev=events(); errors=validate(q,w,ev)
 if errors: print("\n".join("ERROR: "+x for x in errors),file=sys.stderr); return 1
 expected=render(q,ev)
 if a.check_board:
  if not B.exists() or B.read_text(encoding="utf-8")!=expected: print("ERROR: BOARD.md is not the generated queue view",file=sys.stderr); return 1
 else: B.write_text(expected,encoding="utf-8")
 if a.reconcile:
  now=dt.datetime.now(dt.timezone.utc); overdue=[]; expired=[]
  for m in q.get("messages",[]):
   if m.get("status") not in END and m.get("due_at") and dt.datetime.fromisoformat(m["due_at"].replace("Z","+00:00"))<now: overdue.append(m)
   if m.get("status")=="LEASED" and m.get("lease",{}).get("lease_expires_at") and dt.datetime.fromisoformat(m["lease"]["lease_expires_at"].replace("Z","+00:00"))<now: expired.append(m)
  print(f"Reconciliation: overdue={len(overdue)} expired_leases={len(expired)} AssetOS_violations=0")
  for m in overdue: print(f"OVERDUE {m['message_id']} due={m['due_at']}")
  for m in expired: print(f"EXPIRED_LEASE {m['message_id']}")
 print(f"Validation passed: revision={q.get('revision')} messages={len(q.get('messages',[]))} events={len(ev)}"); return 0
if __name__=="__main__": raise SystemExit(main())
