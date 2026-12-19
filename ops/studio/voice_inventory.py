"""Normalize recovered asset references without copying private payloads."""
def inventory(records):
    seen=set(); out=[]
    for r in records:
        ref=r["source_ref"]
        if not isinstance(ref,str) or not ref: raise ValueError("source reference required")
        if ref in seen: continue
        seen.add(ref)
        out.append({"source_ref":ref,"kind":r.get("kind","unknown"),"verification":"pending","reuse":"review_required"})
    return out
