"""Combine forecast warnings and independent lane selection."""
from bottleneck_forecast import forecast
from autoswitch import select
def decide(lanes,active=(),previous=None):
    forecasts=[forecast(l) for l in lanes]
    selection=select(lanes,active,previous)
    return {"forecasts":forecasts,"selection":selection,"live_dispatch":False}
