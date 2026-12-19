"""Select commissioning work from existing evidence; no separate queue."""
ORDER=("engineering","acquisition","curriculum","editorial","audio","visual",
       "video","quality","publishing","commercial","onboarding","executive")

def next_bench(statuses, changed_dependencies=()):
    if set(statuses)-set(ORDER):
        raise ValueError("unknown workbench")
    deferred=[]
    for bench in ORDER:
        record=statuses.get(bench,{})
        status=record.get("status","pending")
        if status=="verified":
            if not record.get("evidence_ref"):
                raise ValueError("verified bench requires evidence")
            continue
        if status in ("blocked","partial"):
            if status=="partial" and not record.get("evidence_ref"):
                raise ValueError("partial bench requires usable capability evidence")
            if not record.get("blocker"):
                raise ValueError("blocked bench requires concrete blocker")
            deferred.append(bench)
            continue
        if status not in ("pending","working"):
            raise ValueError("unknown status")
        return {"bench":bench,"pass":"construction","deferred":deferred}
    for bench in deferred:
        if statuses[bench].get("dependency") in changed_dependencies:
            return {"bench":bench,"pass":"repair","deferred":deferred}
    return {"bench":None,"pass":"waiting_for_dependency" if deferred else "complete",
            "deferred":deferred}
