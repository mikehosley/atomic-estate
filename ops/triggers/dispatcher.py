#!/usr/bin/env python3
"""AT-OPS-001: idempotent event intake into the authoritative AT-MSG-001 queue."""
import argparse, datetime as dt, hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "ops/triggers/trigger-registry.json"
QUEUE = ROOT / "ops/message-routing/queue.json"
WORKERS = ROOT / "ops/message-routing/workers.json"
EVENTS = ROOT / "ops/message-routing/events.jsonl"
BOARD = ROOT / "ops/message-routing/BOARD.md"
JOBS = ROOT / "ops/jobs"
def now(): return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
def read(path): return json.loads(path.read_text(encoding="utf-8"))
def read_events():
    if not EVENTS.exists(): return []
    return [json.loads(x) for x in EVENTS.read_text(encoding="utf-8").splitlines() if x.strip()]
def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True); tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n",encoding="utf-8"); tmp.replace(path)
def append(event):
    EVENTS.parent.mkdir(parents=True,exist_ok=True)
    with EVENTS.open("a",encoding="utf-8") as f: f.write(json.dumps(event,sort_keys=True)+"\n")
def dispatch(trigger, payload, authenticated_actor, event_sender, evidence_ref):
    if not isinstance(payload,dict): raise ValueError("payload must be a JSON object")
    if not evidence_ref: raise ValueError("dispatch requires commit/run evidence")
    forbidden={"handler","principal_id","role_id","worker_id","task_ref","action_class"}
    if forbidden.intersection(payload): raise ValueError("payload attempts to override protected execution fields")
    spec=read(REGISTRY)["triggers"].get(trigger)
    if not spec: raise ValueError("unknown trigger: "+trigger)
    sys.path.insert(0,str(ROOT/"ops/triggers")); import auth
    identity=auth.authorize_trigger(read(WORKERS),authenticated_actor,event_sender,trigger,"operator","operator")
    key=payload.get(spec["idempotency_key"])
    if trigger=="TASK_OVERDUE": key=payload.get("idempotency_key") or (str(payload.get("task_id",""))+":"+str(payload.get("lease_expires_at","")))
    if not isinstance(key,(str,int)) or not str(key).strip(): raise ValueError("missing idempotency value for "+trigger)
    idem="ATOPS:"+trigger+":"+str(key); q=read(QUEUE); oldq=json.loads(json.dumps(q)); ev=read_events(); oldev=list(ev)
    found=next((m for m in q["messages"] if m["idempotency_key"]==idem),None)
    if found: return {"status":"duplicate_skipped","message_id":found["message_id"]}
    mid="ATOPS-"+hashlib.sha256(idem.encode()).hexdigest()[:20].upper(); path="ops/jobs/"+mid; stamp=now()
    message={"message_id":mid,"created_at":stamp,"source":spec["source"],"destination":"ai-worker","business_function":spec["business_function"],"decision_owner":"operator","subject":str(payload.get("subject") or trigger.replace("_"," ").title()+" intake")[:200],"action":str(payload.get("description") or payload.get("summary") or "Process "+trigger+" event.")[:4000],"next_step":"Worker ai-worker: inspect "+path+"/job.json, execute within scope, and submit evidence-backed acknowledgement.","task_ref":{"repository":"mikehosley/atomic-estate","path":path},"idempotency_key":idem,"priority":payload.get("priority","P2"),"status":"READY","attempt_count":0,"max_attempts":min(20,max(1,int(spec["max_retries"])+1)),"not_before":stamp,"approval_required":False,"action_class":"ORDINARY","board_signal":"READY"}
    q["messages"].append(message); q["revision"]+=1; q["updated_at"]=stamp
    event={"event_id":"EVT-%08d-%s"%(q["revision"],mid),"event_type":"ENQUEUED","occurred_at":stamp,"message_id":mid,"actor":identity["principal_id"],"authenticated_actor":identity["authenticated_actor"],"principal_id":identity["principal_id"],"role_id":identity["role_id"],"authorized_scope":identity["authorized_scope"],"evidence":{"reference":evidence_ref,"source_event_id":str(payload.get("event_id") or idem)},"trigger":trigger,"source_event_id":str(payload.get("event_id") or idem)}; ev.append(event)
    sys.path.insert(0,str(ROOT/"ops/message-routing")); import engine
    errors=engine.validate(q,read(WORKERS),ev,oldq,oldev)
    if errors: raise ValueError("AT-MSG-001 rejected task: "+"; ".join(errors))
    job={"schema_version":"1.0.0","initiative":"AT-OPS-001","message_id":mid,"trigger":trigger,"idempotency_key":idem,"received_at":stamp,"role_policy":spec["default_role"],"worker_policy_id":"ai-worker","source_event":payload,"status":"READY","required_evidence":spec["evidence_required"],"retry_policy":{"max_retries":spec["max_retries"],"backoff_seconds":spec["retry_backoff_sec"]},"outputs_directory":"outputs/","evidence_directory":"evidence/"}
    d=JOBS/mid; (d/"outputs").mkdir(parents=True,exist_ok=True); (d/"evidence").mkdir(exist_ok=True)
    write(d/"job.json",job); (d/"README.md").write_text("# Execution shell — "+mid+"\n\nOutputs go in outputs/. Verification records go in evidence/. AssetOS is out of scope. Completion requires an evidence reference in the AT-MSG-001 ledger.\n",encoding="utf-8")
    write(QUEUE,q); append(event); BOARD.write_text(engine.render(q,ev),encoding="utf-8")
    return {"status":"dispatched","message_id":mid,"task_path":path,"queue_revision":q["revision"]}
def acknowledge(mid,status,authenticated_actor,event_sender,principal_id,role_id,evidence=None,error_code=None,error_summary=None):
    q=read(QUEUE); w=read(WORKERS); ev=read_events(); sys.path.insert(0,str(ROOT/"ops/message-routing")); import engine
    sys.path.insert(0,str(ROOT/"ops/triggers")); import auth
    identity=auth.authorize_ack(w,authenticated_actor,event_sender,principal_id,role_id,status)
    if not evidence: raise ValueError("acknowledgement requires durable evidence reference")
    expiry=(dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=60)).replace(microsecond=0).isoformat().replace("+00:00","Z")
    updated,event=engine.transition(q,w,mid,status,principal_id,q["revision"],evidence_ref=evidence,lease_expires_at=expiry,error_code=error_code,error_summary=error_summary,authenticated_actor=identity["authenticated_actor"],principal_id=identity["principal_id"],role_id=identity["role_id"],authorized_scope=identity["authorized_scope"])
    errors=engine.validate(updated,w,ev+[event],q,ev)
    if errors: raise ValueError("AT-MSG-001 rejected acknowledgement: "+"; ".join(errors))
    write(QUEUE,updated); append(event); BOARD.write_text(engine.render(updated,ev+[event]),encoding="utf-8")
    return {"status":status,"message_id":mid,"queue_revision":updated["revision"],"evidence_ref":evidence}
def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True)
    d=s.add_parser("dispatch"); d.add_argument("trigger"); d.add_argument("--payload",required=True); d.add_argument("--authenticated-actor",required=True); d.add_argument("--event-sender",required=True); d.add_argument("--evidence",required=True)
    a=s.add_parser("ack"); a.add_argument("message_id"); a.add_argument("status",choices=["LEASED","ACKNOWLEDGED","RETRY_WAIT","FAILED","CANCELLED"]); a.add_argument("--authenticated-actor",required=True); a.add_argument("--event-sender",required=True); a.add_argument("--principal-id",required=True); a.add_argument("--role-id",required=True); a.add_argument("--evidence",required=True); a.add_argument("--error-code"); a.add_argument("--error-summary")
    s.add_parser("metrics"); x=p.parse_args()
    try:
        if x.cmd=="dispatch":
            raw=pathlib.Path(x.payload[1:]).read_text() if x.payload.startswith("@") else x.payload; result=dispatch(x.trigger,json.loads(raw),x.authenticated_actor,x.event_sender,x.evidence)
        elif x.cmd=="ack": result=acknowledge(x.message_id,x.status,x.authenticated_actor,x.event_sender,x.principal_id,x.role_id,x.evidence,x.error_code,x.error_summary)
        else:
            e=read_events(); result={"requests_received":sum(1 for z in e if z.get("event_type")=="ENQUEUED" and z.get("trigger")),"work_started":sum(1 for z in e if z.get("event_type")=="LEASED"),"work_completed":sum(1 for z in e if z.get("event_type")=="ACKNOWLEDGED"),"failures":sum(1 for z in e if z.get("event_type")=="FAILED"),"queue_revision":read(QUEUE)["revision"]}
        print(json.dumps(result,indent=2,sort_keys=True))
    except (ValueError,KeyError,OSError,json.JSONDecodeError) as exc: print("ERROR: "+str(exc),file=sys.stderr); return 1
    return 0
if __name__=="__main__": raise SystemExit(main())
