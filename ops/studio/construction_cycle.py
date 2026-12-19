"""Combine packet scheduling, forecast routing and evidence monitoring."""
from construction_packets import batch
from construction_monitor import assess
from forecast_switch import decide
def cycle(packets,lanes,records,completed=(),active_packets=(),active_lanes=(),capacity=15):
    route=decide(lanes,active_lanes)
    lane=route["selection"]["lane"]
    candidates=[p for p in packets if p.get("lane")==lane] if lane else []
    return {"routing":route,"batch":batch(candidates,completed,active_packets,capacity),"assessment":assess(records),"live_dispatch":False}
