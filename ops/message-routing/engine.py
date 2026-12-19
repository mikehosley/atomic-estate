#!/usr/bin/env python3
"""Zero-dependency Atomic Taxonomy message-routing control plane."""
import argparse, copy, datetime as dt, json, pathlib, re, subprocess, sys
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
 ids=set(); keys=set()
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
   if worker and m["business_function"] not in worker.get("business_functions",[]): errors.append(f"{mid}: worker outside business-function scope")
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
  if et=="ARTIFACT_SUBMITTED" and event.get("action")!="submit_artifact": errors.append(f"{eid}: ARTIFACT_SUBMITTED requires submit_artifact action")
  if et=="QUALITY_AUDIT_PASSED" and (event.get("action")!="audit_pass" or event.get("verdict")!="PASS" or event.get("role_id")!="quality_auditor"): errors.append(f"{eid}: QUALITY_AUDIT_PASSED requires quality_auditor audit_pass PASS")
  if et not in {"ENQUEUED","LEASED","ACKNOWLEDGED","RETRY_SCHEDULED","RETRY_RELEASED","FAILED","DEAD_LETTERED","CANCELLED"}: errors.append(f"{eid}: invalid event_type")
  actor=registry.get(event.get("actor"),{})
  principal_id=event.get("principal_id"); role_id=event.get("role_id")
  identities={p["principal_id"]:p for p in workers.get("principals",[])}
  identity=identities.get(principal_id,{})
  if not principal_id or not role_id or not event.get("evidence"): errors.append(f"{eid}: principal_id, role_id, and evidence are required")
  if not identity or identity.get("status")!="active" or role_id not in identity.get("allowed_roles",[]): errors.append(f"{eid}: principal is not authorized for role_id")
  if event.get("actor")=="operator" and principal_id!="mike-hosley": errors.append(f"{eid}: operator principal mismatch")
  if event.get("actor")=="ai-worker" and principal_id!="at-ai-worker-01": errors.append(f"{eid}: AI principal mismatch")
  if not actor or not actor.get("enabled"): errors.append(f"{eid}: actor is not an enabled registered worker")
  target={"ENQUEUED":"READY","RETRY_RELEASED":"READY","LEASED":"LEASED","ACKNOWLEDGED":"ACKNOWLEDGED","RETRY_SCHEDULED":"RETRY_WAIT","FAILED":"FAILED","DEAD_LETTERED":"DEAD_LETTER","CANCELLED":"CANCELLED"}.get(et)
  if target is not None and actor and target not in actor.get("allowed_transitions",[]): errors.append(f"{eid}: actor is not authorized for transition {target}")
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
   if before.get("status")!=after.get("status"):
    target=after.get("status"); expected=event_type_for(before.get("status"),target)
    if target not in TRANSITIONS.get(before.get("status"),set()): errors.append(f"{mid}: illegal transition {before.get('status')} -> {target}")
    if not any(e.get("message_id")==mid and e.get("event_type")==expected for e in added): errors.append(f"{mid}: state change missing matching event {expected}")
    if target=="ACKNOWLEDGED":
     try: require_independent_quality_pass(events,mid,after.get("result_ref"))
     except ValueError as exc: errors.append(str(exc))
  for mid,after in new.items():
   if mid not in old and not any(e.get("message_id")==mid and e.get("event_type")=="ENQUEUED" for e in added): errors.append(f"{mid}: new message requires ENQUEUED event")
  changed=queue!=old_queue
  if rev!=old_queue.get("revision",0)+(1 if changed else 0): errors.append("revision must increment exactly once for changed queue")
 return errors
def require_independent_quality_pass(events,message_id,completion_evidence,completion_version=None):
 submissions=[e for e in events if e.get("message_id")==message_id and e.get("action")=="submit_artifact"]
 if not submissions:
  raise ValueError(f"missing independent quality_auditor PASS event for {message_id}: no submit_artifact event")
 submission=max(submissions,key=lambda e:e.get("occurred_at",e.get("timestamp","")))
 submit_time=submission.get("occurred_at",submission.get("timestamp",""))
 submit_role=submission.get("role_id")
 artifact_ref=submission.get("artifact_ref") or submission.get("evidence_ref") or submission.get("commit_sha")
 artifact_version=submission.get("artifact_version") or submission.get("commit_sha")
 if artifact_ref and completion_evidence!=artifact_ref:
  raise ValueError(f"missing independent quality_auditor PASS event for {message_id}: completion evidence does not match latest submission")
 if completion_version is not None and artifact_version!=completion_version:
  raise ValueError(f"missing independent quality_auditor PASS event for {message_id}: completion version does not match latest submission")
 if not artifact_ref and not artifact_version:
  raise ValueError(f"missing independent quality_auditor PASS event for {message_id}: submission lacks artifact/version reference")
 try:
  submit_dt=dt.datetime.fromisoformat(submit_time.replace("Z","+00:00"))
 except (ValueError,AttributeError):
  raise ValueError(f"missing independent quality_auditor PASS event for {message_id}: submission timestamp is invalid")
 passes=[]
 for event in events:
  if event.get("message_id")!=message_id or event.get("action")!="audit_pass": continue
  audit_time=event.get("occurred_at",event.get("timestamp",""))
  try: audit_dt=dt.datetime.fromisoformat(audit_time.replace("Z","+00:00"))
  except (ValueError,AttributeError): continue
  audit_ref=event.get("artifact_ref") or event.get("evidence_ref") or event.get("commit_sha")
  audit_version=event.get("artifact_version") or event.get("commit_sha")
  same_ref=(audit_ref==artifact_ref) if artifact_ref else True
  same_version=(audit_version==artifact_version) if artifact_version else True
  if event.get("role_id")=="quality_auditor" and event.get("verdict","PASS")=="PASS" and event.get("role_id")!=submit_role and audit_dt>=submit_dt and same_ref and same_version:
   passes.append(event)
 if not passes:
  raise ValueError(f"missing independent quality_auditor PASS event for {message_id}")
 return max(passes,key=lambda e:e.get("occurred_at",e.get("timestamp","")))
def transition(queue,workers,message_id,target,actor,expected_revision,occurred_at=None,evidence_ref=None,approval_ref=None,lease_expires_at=None,error_code=None,error_summary=None,role_id=None,events=None,artifact_version=None):
 if queue.get("revision")!=expected_revision: raise ValueError(f"stale queue version: expected {expected_revision}, current {queue.get('revision')}")
 registry={w["worker_id"]:w for w in workers.get("workers",[])}
 principal=registry.get(actor)
 if not principal or not principal.get("enabled"): raise ValueError(f"unauthorized or disabled worker: {actor}")
 principal_id=principal.get("principal_id")
 role_id=role_id or ("human_operator" if principal.get("kind")=="HUMAN" else "technical_engineer")
 identities={p["principal_id"]:p for p in workers.get("principals",[])}
 identity=identities.get(principal_id,{})
 if not identity or identity.get("status")!="active" or role_id not in identity.get("allowed_roles",[]): raise ValueError("principal is not authorized for role_id")
 updated=copy.deepcopy(queue)
 message=next((m for m in updated.get("messages",[]) if m.get("message_id")==message_id),None)
 if message is None: raise ValueError(f"unknown message_id: {message_id}")
 before=message["status"]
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
  if not lease_expires_at: raise ValueError("LEASED requires lease_expires_at")
  message["lease"]={"worker_id":actor,"leased_at":occurred_at or utcnow(),"lease_expires_at":lease_expires_at}
  message["attempt_count"]+=1
 if target=="ACKNOWLEDGED":
  if not evidence_ref: raise ValueError("completion requires durable evidence_ref")
  require_independent_quality_pass(events or [],message_id,evidence_ref,artifact_version)
  message["result_ref"]=evidence_ref
 if target in {"RETRY_WAIT","FAILED","DEAD_LETTER"}:
  if not evidence_ref: raise ValueError("failure/retry requires error evidence reference")
  message["last_error_ref"]=evidence_ref
 if target=="RETRY_WAIT": message["not_before"]=lease_expires_at or message["not_before"]
 message["status"]=target
 updated["revision"]=expected_revision+1
 updated["updated_at"]=occurred_at or utcnow()
 et=event_type_for(before,target)
 event={"event_id":f"EVT-{updated['revision']:08d}-{message_id}","event_type":et,"occurred_at":occurred_at or utcnow(),"message_id":message_id,"actor":actor,"principal_id":principal_id,"role_id":role_id,"evidence":evidence_ref or "task_ref:"+message.get("task_ref",{}).get("path","unspecified"),"action_class":message.get("action_class")}
 if target=="ACKNOWLEDGED": event.update({"acknowledgement":"COMPLETED","evidence_ref":evidence_ref})
 if target in {"FAILED","RETRY_WAIT","DEAD_LETTER"}: event.update({"error_code":error_code or "WORKER_REPORTED_FAILURE","error_summary":error_summary or evidence_ref,"evidence_ref":evidence_ref})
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
