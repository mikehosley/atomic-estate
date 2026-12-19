"""Forecast lane starvation using measured rates and supply lead times."""
import math
def forecast(lane):
    fields=("ready_count","completion_per_hour","supply_lead_hours","ci_wait_hours")
    for k in fields:
        v=lane[k]
        if type(v) not in (int,float) or not math.isfinite(v) or v<0: raise ValueError(k)
    rate=lane["completion_per_hour"]
    horizon=lane["ready_count"]/rate if rate else None
    lead=lane["supply_lead_hours"]+lane["ci_wait_hours"]
    actions=[]
    if lane.get("unresolved_dependencies"): actions.append("ACQUIRE_OR_RESOLVE")
    if horizon is not None and horizon<=lead: actions.append("REPLENISH_AND_PREPARE_SWITCH")
    if not lane["ready_count"]: actions.append("SWITCH")
    if not rate: actions.append("MEASURE_THROUGHPUT")
    return {"lane":lane["id"],"hours_to_starvation":horizon,"replenishment_hours":lead,"actions":actions}
