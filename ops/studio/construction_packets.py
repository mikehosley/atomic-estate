"""Bounded construction packet scheduling; canonical queue remains authoritative."""
def batch(packets, completed=(), active=(), capacity=15):
    if type(capacity) is not int or capacity<0: raise ValueError("capacity")
    done=set(completed); busy=set(active); seen=set(); ready=[]; deferred=[]
    for p in packets:
        i=p["message_id"]
        if i in seen: raise ValueError("duplicate packet")
        seen.add(i)
        if i in done or i in busy: continue
        if p.get("status")=="READY" and p.get("approval_required") is False and p.get("action_class")=="ORDINARY" and set(p.get("dependencies",[]))<=done:
            ready.append(p)
        else: deferred.append(i)
    ready.sort(key=lambda p:(p.get("priority","P9"),p.get("created_at",""),p["message_id"]))
    return {"selected":ready[:capacity],"deferred":deferred+[p["message_id"] for p in ready[capacity:]],"queue_mutated":False}
