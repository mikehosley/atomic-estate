#!/usr/bin/env python3
"""Generate evidence-backed 04:00/16:00 Asia operations reports from repository state."""
import argparse, datetime as dt, json, pathlib, zoneinfo
ROOT=pathlib.Path(__file__).resolve().parents[2]
Q=ROOT/"ops/message-routing/queue.json"; E=ROOT/"ops/message-routing/events.jsonl"; W=ROOT/"ops/message-routing/workers.json"
OUT=ROOT/"ops/reports/generated"; TZ=zoneinfo.ZoneInfo("Asia/Phnom_Penh")
TERMINAL={"ACKNOWLEDGED","FAILED","DEAD_LETTER","CANCELLED"}
def read_json(p): return json.loads(p.read_text(encoding="utf-8"))
def read_events():
    if not E.exists(): return []
    return [json.loads(line) for line in E.read_text(encoding="utf-8").splitlines() if line.strip()]
def parse(s): return dt.datetime.fromisoformat(s.replace("Z","+00:00"))
def generate(cycle, now=None):
    now=now or dt.datetime.now(dt.timezone.utc)
    local=now.astimezone(TZ); queue=read_json(Q); workers=read_json(W); events=read_events()
    period_start=now-dt.timedelta(hours=12)
    period_events=[e for e in events if e.get("occurred_at") and period_start<=parse(e["occurred_at"])<=now]
    messages=queue.get("messages",[]); active=[m for m in messages if m.get("status") not in TERMINAL]
    overdue=[m for m in active if m.get("due_at") and parse(m["due_at"])<now]
    expired=[m for m in active if m.get("status")=="LEASED" and m.get("lease",{}).get("lease_expires_at") and parse(m["lease"]["lease_expires_at"])<now]
    failures=[e for e in events if e.get("event_type") in {"FAILED","DEAD_LETTER"}]
    awaiting=[m for m in active if m.get("approval_required") and not m.get("approval_ref")]
    data={"schema_version":"1.0.0","cycle":cycle,"timezone":"Asia/Phnom_Penh","issued_at_utc":now.replace(microsecond=0).isoformat().replace("+00:00","Z"),"issued_at_local":local.isoformat(),"period_start_utc":period_start.replace(microsecond=0).isoformat().replace("+00:00","Z"),"period_end_utc":now.replace(microsecond=0).isoformat().replace("+00:00","Z"),"queue_id":queue.get("queue_id"),"queue_revision":queue.get("revision"),"counts":{"messages":len(messages),"active":len(active),"terminal":len(messages)-len(active),"events":len(events),"events_in_reporting_period":len(period_events),"failures_in_reporting_period":sum(1 for e in period_events if e.get("event_type") in {"FAILED","DEAD_LETTER"}),"overdue":len(overdue),"expired_leases":len(expired),"failure_events":len(failures),"awaiting_approval":len(awaiting),"enabled_workers":sum(1 for x in workers.get("workers",[]) if x.get("enabled"))},"exceptions":{"overdue":[m.get("message_id") for m in overdue],"expired_leases":[m.get("message_id") for m in expired],"failure_events":[e.get("event_id") for e in failures[-30:]],"awaiting_approval":[m.get("message_id") for m in awaiting]},"source_files":["ops/message-routing/queue.json","ops/message-routing/events.jsonl","ops/message-routing/workers.json"]}
    title="American Morning Orientation" if cycle=="16:00" else "American Evening Wrap"
    lines=[f"# {local.strftime('%Y-%m-%d')} — {cycle} Asia Operations Report", "",f"**Report:** {title}","**Issued:** "+data["issued_at_utc"]+" UTC / "+local.strftime("%Y-%m-%d %H:%M %Z"),f"**Queue revision:** {data['queue_revision']}","", "## Verified operating indicators",""]
    for k,v in data["counts"].items(): lines.append(f"- **{k.replace('_',' ').title()}:** {v}")
    lines += ["","## Exceptions requiring action",""]
    if not any(data["exceptions"].values()): lines.append("No exceptions were detected in the source records.")
    for label,ids in data["exceptions"].items(): lines.append(f"- **{label.replace('_',' ').title()}:** "+(", ".join(ids) if ids else "None"))
    lines += ["","## Active work",""]
    if not active: lines.append("No active queue messages.")
    for m in active:
        lines.append(f"- **{m.get('message_id')} — {m.get('subject','(no subject)')}** · {m.get('status')} · owner {m.get('decision_owner','not recorded')} · next: {m.get('next_step','not recorded')}")
    lines += ["","## Evidence and limitations","", "All counts are calculated from the listed repository records at report time. No financial, time-spent, revenue, production-output, or delivery figures are inferred. A queued task is not proof of execution or completion. Exceptions are surfaced for authorized workers; this report does not independently authorize human-only actions.","","## Source records",""]+[f"- {x}" for x in data["source_files"]]
    OUT.mkdir(parents=True,exist_ok=True); stamp=local.strftime("%Y%m%d-%H%M")
    (OUT/f"{stamp}-{cycle.replace(':','')}.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    (OUT/f"{stamp}-{cycle.replace(':','')}.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    (OUT/"latest.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    (OUT/f"latest-{cycle.replace(':','')}.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    (OUT/"latest.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps(data,indent=2,sort_keys=True))
    return data
def main():
    p=argparse.ArgumentParser(); p.add_argument("--cycle",choices=["04:00","16:00"],required=True); a=p.parse_args(); generate(a.cycle)
if __name__=="__main__": main()
