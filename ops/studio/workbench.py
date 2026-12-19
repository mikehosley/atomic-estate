"""Departmental evaluation interface; live execution remains behind gateway."""
from gateway import discover, evaluate_candidate

def prepare(silo):
    matches=[s for s in discover() if s["silo"]==silo]
    if len(matches)!=1:
        raise ValueError("unknown department")
    return {"department":silo,"registry_status":matches[0]["status"],
            "registered_tools":matches[0]["tools"],
            "mode":"isolated_evaluation","live_execution_authorized":False,
            "required":["canonical_task_id","input_ref","output_ref",
                        "tool_version","evidence_ref","recovery"]}

def mount_candidate(silo, tool, version):
    bench=prepare(silo)
    if not isinstance(version,str) or not version.strip():
        raise ValueError("tool version required")
    result=evaluate_candidate(tool)
    if result["status"]!="evaluation_eligible":
        raise ValueError("invalid candidate")
    return {"department":bench["department"],"tool":tool,"version":version,
            "evaluation":result,"live_execution_authorized":False}

def compare(results):
    seen=set()
    for r in results:
        key=(r["tool"],r["version"],r["input_ref"])
        if key in seen or not all(key) or not r.get("evidence_ref"):
            raise ValueError("unique evidence-backed trial required")
        seen.add(key)
    if len({r["input_ref"] for r in results})>1:
        raise ValueError("comparison requires common input")
    return {"trials":results,"selection":"review_required"}
