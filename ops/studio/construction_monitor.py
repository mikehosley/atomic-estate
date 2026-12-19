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
