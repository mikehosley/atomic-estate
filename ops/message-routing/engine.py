#!/usr/bin/env python3
"""Zero-dependency Atomic Taxonomy message-routing control plane."""
import argparse, copy, datetime as dt, json, pathlib, re, subprocess, sys, uuid
ROOT=pathlib.Path(__file__).resolve().parents[2]
BASE=ROOT/"ops/message-routing"
Q=BASE/"queue.json"; W=BASE/"workers.json"; E=BASE/"events.jsonl"; B=BASE/"BOARD.md"
TRANSITIONS={"READY":{"LEASED","CANCELLED"},"LEASED":{"ACKNOWLEDGED","RETRY_WAIT","FAILED","CANCELLED"},"RETRY_WAIT":{"READY","DEAD_LETTER","CANCELLED"},"ACKNOWLEDGED":set(),"FAILED":set(),"DEAD_LETTER":set(),"CANCELLED":set()}
EVENTS_FOR={"LEASED":"LEASED","ACKNOWLEDGED":"ACKNOWLEDGED","RETRY_WAIT":"RETRY_SCHEDULED","FAILED":"FAILED","DEAD_LETTER":"DEAD_LETTERED","CANCELLED":"CANCELLED"}
HUMAN_ONLY={"SPENDING","BUDGET_APPROVAL","PURCHASE","HIRING","LEGAL_COMMITMENT","PERMISSION_CHANGE","PRODUCTION_RELEASE","IRREVERSIBLE_ACTION","ASSETOS_CHANGE"}
REQUIRED={"message_id","created_at","source","destination","business_function","decision_owner","subject","action","next_step","task_ref","idempotency_key","priority","status","attempt_count","max_attempts","not_before","approval_required"}
TERMINAL={"ACKNOWLEDGED","FAILED","DEAD_LETTER","CANCELLED"}
def utcnow(): return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
def load_json(path): return json.loads(path.read_text(encoding="utf-8"))
def read_events(path=E):
 if not path.exists(): return []
 rows=[]
 for n,line in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
  if line.strip():
   try: row=json.loads(line)
   except json.JSONDecodeError as exc: raise ValueError(f"{path}:{n}: {exc}")
   if not isinstance(row,dict): raise ValueError(f"{path}:{n}: event must be object")
   rows.append(row)
 return rows
def load_base(ref,path):
 result=subprocess.run(["git","show",f"{ref}:{path}"],cwd=ROOT,text=True,capture_output=True)
 if result.returncode:
  if path.endswith(".jsonl"): return []
  raise ValueError(f"cannot load base file {path} from {ref}: {result.stderr.strip()}")
 raw=result.stdout
 if path.endswith(".jsonl"):
  return [json.loads(line) for line in raw.splitlines() if line.strip()]
 return json.loads(raw)
def event_type_for(before,after):
 if after=="READY" and before=="RETRY_WAIT": return "RETRY_RELEASED"
 if after=="READY": return "ENQUEUED"
 return EVENTS_FOR.get(after)
def validate(queue,workers,events,old_queue=None,old_events=None):
 errors=[]
 if queue.get("schema_version")!="1.0.0" or queue.get("queue_id")!="atomic-taxonomy-primary": errors.append("invalid queue envelope")
 rev=queue.get("revision")
 if not isinstance(rev,int) or rev<0: errors.append("revision must be a non-negative integer")
 messages=queue.get("messages")
 if not isinstance(messages,list): return errors+["messages must be an array"]
 registry={w["worker_id"]:w for w in workers.get("workers",[])}
 ids=set(); keys=set(); active_paths=[]; active_claims=set()
 for m in messages:
  missing=REQUIRED-set(m)
  if missing: errors.append(f"{m.get('message_id','?')}: missing fields {sorted(missing)}"); continue
  mid=m["message_id"]
  if not re.fullmatch(r"[A-Z0-9][A-Z0-9._:-]{7,127}",mid): errors.append(f"{mid}: invalid permanent message_id format")
  if mid in ids: errors.append(f"duplicate permanent message_id: {mid}")
  ids.add(mid)
  if m["idempotency_key"] in keys: errors.append(f"duplicate idempotency_key: {m['idempotency_key']}")
  keys.add(m["idempotency_key"])
  if not isinstance(m["idempotency_key"],str) or len(m["idempotency_key"])<8: errors.append(f"{mid}: idempotency_key must be at least 8 characters")
  if m["priority"] not in {"P0","P1","P2","P3"}: errors.append(f"{mid}: invalid priority")
  if m["status"] not in TRANSITIONS: errors.append(f"{mid}: invalid status")
  if m["business_function"] not in {"PUBLISHING","HOLDING_COMPANY","STUDIO","ASIA_OPERATIONS"}: errors.append(f"{mid}: invalid business_function")
  if not isinstance(m["attempt_count"],int) or not isinstance(m["max_attempts"],int) or not 0<=m["attempt_count"]<=m["max_attempts"]<=20: errors.append(f"{mid}: invalid attempt bounds")
  lease=m.get("lease",{}); worker=registry.get(lease.get("worker_id"))
  if m["status"]=="LEASED":
   if not worker or not worker.get("enabled"): errors.append(f"{mid}: lease requires enabled registered worker")
   if not lease.get("leased_at") or not lease.get("lease_expires_at"): errors.append(f"{mid}: lease timestamps required")
   if not re.fullmatch(r"[0-9a-f]{32}",str(lease.get("claim_id",""))): errors.append(f"{mid}: valid claim_id required")
   try:
    start,end=parse_time(lease.get("leased_at")),parse_time(lease.get("lease_expires_at"))
    if not start<end<=start+dt.timedelta(hours=1): errors.append(f"{mid}: invalid lease interval")
   except (ValueError,TypeError): errors.append(f"{mid}: invalid lease timestamps")
   if worker and m["business_function"] not in worker.get("business_functions",[]): errors.append(f"{mid}: worker outside business-function scope")
   if lease.get("worker_id")!=m.get("destination"): errors.append(f"{mid}: lease owner differs from assigned destination")
   if lease.get("claim_id") in active_claims: errors.append(f"{mid}: duplicate active claim_id")
   active_claims.add(lease.get("claim_id"))
   p=pathlib.PurePosixPath(m.get("task_ref",{}).get("path",""))
   if any(p==other or p in other.parents or other in p.parents for other in active_paths): errors.append(f"{mid}: overlapping active lease")
   active_paths.append(p)
   try:
    if parse_time(lease.get("leased_at"))<parse_time(m["not_before"]): errors.append(f"{mid}: lease before eligibility")
    if m.get("expires_at") and parse_time(lease.get("leased_at"))>=parse_time(m["expires_at"]): errors.append(f"{mid}: lease after task expiry")
   except (ValueError,TypeError): errors.append(f"{mid}: invalid eligibility timestamp")
  if m["approval_required"]:
   approver=registry.get(m.get("approved_by"),{})
   if not m.get("approval_ref") or not approver.get("may_approve") or approver.get("kind")!="HUMAN": errors.append(f"{mid}: approval requires authorized human approver and approval_ref")
  if m["status"]=="ACKNOWLEDGED" and not m.get("result_ref"): errors.append(f"{mid}: completion requires result_ref")
  if m["status"] in {"FAILED","DEAD_LETTER"} and not m.get("last_error_ref"): errors.append(f"{mid}: failure requires last_error_ref")
  task=m.get("task_ref",{}); path=task.get("path","")
  if task.get("repository")!="mikehosley/atomic-estate" or not path or path.startswith("/") or ".." in pathlib.PurePosixPath(path).parts: errors.append(f"{mid}: invalid task_ref")
  if "assetos" in path.lower() or m.get("action_class")=="ASSETOS_CHANGE": errors.append(f"{mid}: AssetOS isolation violation")
  if m.get("action_class") in HUMAN_ONLY and m["status"] in {"LEASED","ACKNOWLEDGED"} and not (worker and worker.get("may_execute_human_only_actions")): errors.append(f"{mid}: human-only action assigned to unauthorized worker")
 event_ids=set()
 for event in events:
  for key in ("event_id","event_type","occurred_at","message_id","actor"):
   if not event.get(key): errors.append(f"event missing {key}")
  eid=event.get("event_id")
  if eid in event_ids: errors.append(f"duplicate event_id: {eid}")
  event_ids.add(eid)
  et=event.get("event_type")
  if et not in {"ENQUEUED","LEASED","ACKNOWLEDGED","RETRY_SCHEDULED","RETRY_RELEASED","FAILED","DEAD_LETTERED","CANCELLED"}: errors.append(f"{eid}: invalid event_type")
  actor=registry.get(event.get("actor"),{})
  if not actor or not actor.get("enabled"): errors.append(f"{eid}: actor is not an enabled registered worker")
  target={"ENQUEUED":"READY","RETRY_RELEASED":"READY","LEASED":"LEASED","ACKNOWLEDGED":"ACKNOWLEDGED","RETRY_SCHEDULED":"RETRY_WAIT","FAILED":"FAILED","DEAD_LETTERED":"DEAD_LETTER","CANCELLED":"CANCELLED"}.get(et)
  if actor and target not in actor.get("allowed_transitions",[]): errors.append(f"{eid}: actor is not authorized for transition {target}")
  if et in {"LEASED","ACKNOWLEDGED","RETRY_SCHEDULED","FAILED"} and not re.fullmatch(r"[0-9a-f]{32}",str(event.get("claim_id",""))): errors.append(f"{eid}: valid claim_id required")
  if et=="ACKNOWLEDGED" and (not event.get("evidence_ref") or event.get("acknowledgement")!="COMPLETED"): errors.append(f"{eid}: completion event requires evidence_ref and COMPLETED acknowledgement")
  if et=="FAILED" and not all(event.get(k) for k in ("error_code","error_summary")): errors.append(f"{eid}: FAILED event requires error_code and error_summary")
 if old_events is not None and events[:len(old_events)]!=old_events: errors.append("events.jsonl history was rewritten or reordered")
 if old_queue is not None:
  old={m["message_id"]:m for m in old_queue.get("messages",[])}
  new={m["message_id"]:m for m in messages}
  added=events[len(old_events or []):]
  for mid,before in old.items():
   after=new.get(mid)
   if after is None: errors.append(f"{mid}: permanent message deleted"); continue
   for field in ("message_id","created_at","idempotency_key"):
    if before.get(field)!=after.get(field): errors.append(f"{mid}: immutable field changed: {field}")
   if before.get("status")==after.get("status")=="LEASED" and before.get("lease")!=after.get("lease"): errors.append(f"{mid}: active lease cannot be rewritten")
   if before.get("status")!=after.get("status"):
    target=after.get("status"); expected=event_type_for(before.get("status"),target)
    if target not in TRANSITIONS.get(before.get("status"),set()): errors.append(f"{mid}: illegal transition {before.get('status')} -> {target}")
    matches=[e for e in added if e.get("message_id")==mid and e.get("event_type")==expected]
    if len(matches)!=1: errors.append(f"{mid}: state change missing matching event {expected} or duplicate event")
    elif target=="LEASED":
     lease=after.get("lease",{})
     if matches[0].get("claim_id")!=lease.get("claim_id") or matches[0].get("actor")!=lease.get("worker_id"): errors.append(f"{mid}: claim event does not match lease")
     if after.get("attempt_count")!=before.get("attempt_count",0)+1: errors.append(f"{mid}: claim must increment attempt once")
    elif before.get("status")=="LEASED":
     lease=before.get("lease",{}); event=matches[0]
     if event.get("claim_id")!=lease.get("claim_id"): errors.append(f"{mid}: stale claim event")
     try:
      expired=parse_time(event.get("occurred_at"))>=parse_time(lease.get("lease_expires_at"))
      recovery=target=="RETRY_WAIT" and event.get("actor")=="operator" and event.get("error_code")=="LEASE_EXPIRED"
      if (recovery and not expired) or (not recovery and (expired or event.get("actor")!=lease.get("worker_id"))): errors.append(f"{mid}: invalid lease owner or expiry")
     except (ValueError,TypeError): errors.append(f"{mid}: invalid claim event timestamp")
  for mid,after in new.items():
   if mid not in old and after.get("status")!="READY": errors.append(f"{mid}: new message must start READY")
   if mid not in old and not any(e.get("message_id")==mid and e.get("event_type")=="ENQUEUED" for e in added): errors.append(f"{mid}: new message requires ENQUEUED event")
  changed=queue!=old_queue
  if rev!=old_queue.get("revision",0)+(1 if changed else 0): errors.append("revision must increment exactly once for changed queue")
 return errors
def parse_time(value):
 if not isinstance(value,str): raise ValueError("timestamp required")
 stamp=dt.datetime.fromisoformat(value.replace("Z","+00:00"))
 if stamp.tzinfo is None: raise ValueError("timezone required")
 return stamp
def transition(queue,workers,message_id,target,actor,expected_revision,occurred_at=None,evidence_ref=None,approval_ref=None,lease_expires_at=None,error_code=None,error_summary=None,claim_id=None,expire=False):
 if queue.get("revision")!=expected_revision: raise ValueError(f"stale queue version: expected {expected_revision}, current {queue.get('revision')}")
 registry={w["worker_id"]:w for w in workers.get("workers",[])}
 principal=registry.get(actor)
 if not principal or not principal.get("enabled"): raise ValueError(f"unauthorized or disabled worker: {actor}")
 updated=copy.deepcopy(queue)
 message=next((m for m in updated.get("messages",[]) if m.get("message_id")==message_id),None)
 if message is None: raise ValueError(f"unknown message_id: {message_id}")
 before=message["status"]
 stamp=occurred_at or utcnow()
 now=parse_time(stamp)
 if expire and (before!="LEASED" or target!="RETRY_WAIT" or actor!="operator"): raise ValueError("expiry recovery requires operator reconciliation")
 if before=="LEASED":
  lease=message.get("lease",{})
  if not claim_id or claim_id!=lease.get("claim_id"): raise ValueError("stale or missing claim_id")
  expired=now>=parse_time(lease.get("lease_expires_at"))
  if expire:
   if not expired: raise ValueError("lease is not expired")
  elif actor!=lease.get("worker_id") or expired: raise ValueError("lease owner mismatch or expired lease")
 elif claim_id is not None: raise ValueError("claim_id only applies to existing lease")
 if target not in TRANSITIONS.get(before,set()): raise ValueError(f"illegal transition: {before} -> {target}")
 if target not in principal.get("allowed_transitions",[]): raise ValueError(f"worker {actor} is not authorized for {target}")
 if message["business_function"] not in principal.get("business_functions",[]): raise ValueError(f"worker {actor} outside business-function scope")
 if message.get("action_class") in HUMAN_ONLY and not principal.get("may_execute_human_only_actions"): raise ValueError("human-only action cannot be executed by this worker")
 if message.get("approval_required"):
  approver=registry.get(message.get("approved_by"),{})
  if not approval_ref and not message.get("approval_ref"): raise ValueError("approval-required task needs approval_ref")
  if not approver.get("may_approve") or approver.get("kind")!="HUMAN": raise ValueError("approval must be granted by registered human")
  if message.get("approved_by")==actor: raise ValueError("segregation of duties: approver cannot execute own approval")
  message["approval_ref"]=approval_ref or message["approval_ref"]
 if target=="LEASED":
  if message["destination"]!=actor: raise ValueError("worker is not assigned destination")
  if message.get("board_signal") in {"BLOCKED","NEEDS_APPROVAL"}: raise ValueError("task is blocked or needs approval")
  if now<parse_time(message["not_before"]): raise ValueError("task is not yet eligible")
  if message.get("expires_at") and now>=parse_time(message["expires_at"]): raise ValueError("task expired")
  if message["attempt_count"]>=message["max_attempts"]: raise ValueError("attempt limit exhausted")
  if not lease_expires_at or not now<parse_time(lease_expires_at)<=now+dt.timedelta(hours=1): raise ValueError("lease must expire within one hour in the future")
  path=pathlib.PurePosixPath(message["task_ref"]["path"])
  for other in updated["messages"]:
   if other["message_id"]!=message_id and other["status"]=="LEASED":
    other_path=pathlib.PurePosixPath(other["task_ref"]["path"])
    if path==other_path or path in other_path.parents or other_path in path.parents: raise ValueError("overlapping task path already leased")
  claim_id=uuid.uuid4().hex
  message["lease"]={"worker_id":actor,"leased_at":stamp,"lease_expires_at":lease_expires_at,"claim_id":claim_id}
  message["attempt_count"]+=1
 if target=="ACKNOWLEDGED":
  if not evidence_ref: raise ValueError("completion requires durable evidence_ref")
  message["result_ref"]=evidence_ref
 if target in {"RETRY_WAIT","FAILED","DEAD_LETTER"}:
  if not evidence_ref: raise ValueError("failure/retry requires error evidence reference")
  message["last_error_ref"]=evidence_ref
 if target=="RETRY_WAIT":
  if not lease_expires_at or parse_time(lease_expires_at)<=now: raise ValueError("retry requires future not_before")
  message["not_before"]=lease_expires_at
 if target=="READY" and before=="RETRY_WAIT":
  if now<parse_time(message["not_before"]) or message["attempt_count"]>=message["max_attempts"]: raise ValueError("retry not eligible or attempts exhausted")
 if before=="LEASED" and target not in {"LEASED","ACKNOWLEDGED"}: message.pop("lease",None)
 if target in {"READY","LEASED","RETRY_WAIT"}: message["board_signal"]=target
 else: message.pop("board_signal",None)
 message["status"]=target
 updated["revision"]=expected_revision+1
 updated["updated_at"]=occurred_at or utcnow()
 et=event_type_for(before,target)
 event={"event_id":f"EVT-{updated['revision']:08d}-{message_id}","event_type":et,"occurred_at":occurred_at or utcnow(),"message_id":message_id,"actor":actor}
 if claim_id: event["claim_id"]=claim_id
 if target in {"LEASED","RETRY_WAIT","FAILED","DEAD_LETTER"}: event["attempt"]=message["attempt_count"]
 if target=="RETRY_WAIT": event["retry_at"]=message["not_before"]
 if expire: event["error_code"]="LEASE_EXPIRED"
 if target=="ACKNOWLEDGED": event.update({"acknowledgement":"COMPLETED","evidence_ref":evidence_ref})
 if target in {"FAILED","RETRY_WAIT","DEAD_LETTER"}: event.update({"error_code":("LEASE_EXPIRED" if expire else error_code or "WORKER_REPORTED_FAILURE"),"error_summary":error_summary or evidence_ref,"evidence_ref":evidence_ref})
 return updated,event
def render(queue,events):
 messages=queue.get("messages",[]); active=[m for m in messages if m.get("status") not in TERMINAL]; done=[m for m in messages if m.get("status") in TERMINAL]
 rank={"NEEDS_APPROVAL":0,"BLOCKED":1,"READY":2,"LEASED":3,"RETRY_WAIT":4}
 active.sort(key=lambda m:(rank.get(m.get("board_signal"),5),m.get("due_at","9999"),m.get("message_id","")))
 out=["# Atomic Taxonomy — Shared Message Board","",f"**Queue:** {queue.get('queue_id')}  ",f"**Revision:** {queue.get('revision',0)}  ",f"**Messages:** {len(messages)} total · {len(active)} active · {len(done)} terminal","","Generated from queue.json and events.jsonl. Manual edits fail CI.","","## Active messages",""]
 if not active: out.append("No active messages.")
 for m in active:
  out += [f"### {m.get('subject')} — {m['message_id']}",f"- **Owner / recipient:** {m.get('destination')} · decision owner: {m.get('decision_owner')}",f"- **Function / priority:** {m.get('business_function')} / {m.get('priority')}",f"- **Action:** {m.get('action')}",f"- **Status:** {m.get('status')}",f"- **Next step:** {m.get('next_step')}",f"- **Due:** {m.get('due_at','Not set')}",f"- **Evidence / blocker:** {m.get('result_ref') or m.get('last_error_ref') or m.get('blocker','Not recorded')}",f"- **Task:** {m.get('task_ref',{}).get('path','')}",""]
 out += ["","## Completed and terminal messages",""]
 if not done: out.append("No completed or terminal messages.")
 for m in done: out.append(f"- {m['message_id']} — {m.get('subject')} — {m['status']} — {m.get('result_ref') or m.get('last_error_ref','No evidence reference')}")
 out += ["","## Recent event history",""]
 for e in events[-20:]: out.append(f"- {e.get('occurred_at')} · {e.get('event_type')} · {e.get('message_id')} · {e.get('actor')}")
 if not events: out.append("No events recorded.")
 out += ["","---","","Operating rules: [BOARD_RULES.md](BOARD_RULES.md).",""]
 return "\n".join(out)
def main():
 p=argparse.ArgumentParser()
 p.add_argument("--check-board",action="store_true"); p.add_argument("--reconcile",action="store_true"); p.add_argument("--base-ref")
 a=p.parse_args()
 queue=load_json(Q); workers=load_json(W); ev=read_events()
 oldq=load_base(a.base_ref,"ops/message-routing/queue.json") if a.base_ref else None
 olde=load_base(a.base_ref,"ops/message-routing/events.jsonl") if a.base_ref else None
 errors=validate(queue,workers,ev,oldq,olde)
 if errors: print("\n".join("ERROR: "+x for x in errors),file=sys.stderr); return 1
 expected=render(queue,ev)
 if a.check_board:
  if not B.exists() or B.read_text(encoding="utf-8")!=expected: print("ERROR: BOARD.md differs from generated queue view",file=sys.stderr); return 1
 else: B.write_text(expected,encoding="utf-8")
 if a.reconcile:
  now=dt.datetime.now(dt.timezone.utc); overdue=[]; expired=[]
  for m in queue.get("messages",[]):
   if m.get("status") not in TERMINAL and m.get("due_at") and dt.datetime.fromisoformat(m["due_at"].replace("Z","+00:00"))<now: overdue.append(m)
   if m.get("status")=="LEASED" and m.get("lease",{}).get("lease_expires_at") and dt.datetime.fromisoformat(m["lease"]["lease_expires_at"].replace("Z","+00:00"))<now: expired.append(m)
  print(f"Reconciliation: overdue={len(overdue)} expired_leases={len(expired)} AssetOS_violations=0")
  for m in overdue: print(f"OVERDUE {m['message_id']} due={m['due_at']}")
  for m in expired: print(f"EXPIRED_LEASE {m['message_id']} worker={m['lease']['worker_id']}")
 print(f"Validation passed: revision={queue.get('revision')} messages={len(queue.get('messages',[]))} events={len(ev)}")
 return 0
if __name__=="__main__": raise SystemExit(main())
