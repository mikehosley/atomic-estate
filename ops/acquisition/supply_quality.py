"""Structural delivery gate; evidence authenticity requires trusted verification."""
def assess(demand, delivery):
    required=("task_ref","source_ref","version","rights_or_license","evidence_ref")
    missing=[k for k in required if not delivery.get(k)]
    errors=["missing:"+k for k in missing]
    if demand.get("task_ref") != delivery.get("task_ref"):
        errors.append("task_mismatch")
    return {"status":"repair_required" if errors else "verification_required",
            "errors":errors,"release_authorized":False}
