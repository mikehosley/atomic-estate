"""Summarize evidence-backed progress without treating commits as operability."""
def assess(records):
    seen=set(); counts={"passed":0,"failed":0,"pending":0}
    for r in records:
        key=(r["message_id"],r["attempt"])
        if key in seen: raise ValueError("duplicate attempt")
        seen.add(key)
        status=r.get("status")
        if status in ("passed","failed") and r.get("evidence_ref"):
            counts[status]+=1
        else: counts["pending"]+=1
    return {**counts,"verified_attempts":counts["passed"]+counts["failed"],"repair_required":counts["failed"]>0}


def canonical_capacity_report(events):
    """Derive durable BI from the existing canonical ledger, not a second log."""
    from scale_capacity import feedback
    mapped=[]
    seen=set()
    for event in events:
        key=event["event_id"]
        if key in seen:
            raise ValueError("duplicate canonical event")
        seen.add(key)
        kind=event.get("event_type")
        if event.get("error_code")=="LEASE_EXPIRED":
            status="LEASE_EXPIRED"
        elif event.get("acknowledgement")=="COMPLETED" and event.get("evidence_ref"):
            status="COMPLETED"
        elif event.get("evidence_ref") and event.get("error_code"):
            status="CHECKPOINT_CONFIRMED"
        else:
            continue
        mapped.append({"event_id":key,"status":status})
    report=feedback(mapped)
    report.pop("elapsed_seconds")
    report["canonical_events"]=len(seen)
    report["collision_count"]=None
    report["recovery_latency_seconds"]=None
    return report
