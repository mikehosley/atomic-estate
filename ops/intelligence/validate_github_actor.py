#!/usr/bin/env python3
"""Bind protected-path and reserved-action claims to the authenticated GitHub workflow actor."""
import json, os, subprocess, sys
RESERVED={"SPENDING","BUDGET_APPROVAL","PURCHASE","HIRING","LEGAL_COMMITMENT","PERMISSION_CHANGE","PRODUCTION_RELEASE","IRREVERSIBLE_ACTION","ASSETOS_CHANGE"}
actor=os.environ.get("GITHUB_ACTOR","")
event_name=os.environ.get("GITHUB_EVENT_NAME","")
event_path=os.environ.get("GITHUB_EVENT_PATH","")
if not actor or not event_path:
    raise SystemExit("ERROR: GitHub actor and event payload are required")
payload=json.load(open(event_path,encoding="utf-8"))
if event_name=="pull_request":
    base=payload["pull_request"]["base"]["sha"]
    head=payload["pull_request"]["head"]["sha"]
    diff=subprocess.run(["git","diff","--name-only",base+"..."+head],check=True,text=True,capture_output=True).stdout
elif event_name=="push":
    base=payload.get("before","")
    head=payload.get("after","")
    if not base or set(base)=={"0"}:
        diff=subprocess.run(["git","ls-tree","-r","--name-only",head],check=True,text=True,capture_output=True).stdout
    else:
        diff=subprocess.run(["git","diff","--name-only",base,head],check=True,text=True,capture_output=True).stdout
else:
    diff=""
paths=[p.strip() for p in diff.splitlines() if p.strip()]
protected=[p for p in paths if p.lower().startswith("assetos/")]
if protected and actor.lower()!="mikehosley":
    raise SystemExit("ERROR: AssetOS paths require authenticated GitHub actor mikehosley: "+", ".join(protected))
def read_events(ref):
    result=subprocess.run(["git","show",ref+":ops/message-routing/events.jsonl"],text=True,capture_output=True)
    if result.returncode: return []
    return [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
new_events=read_events(head)
old_events=read_events(base) if base and set(base)!={"0"} else []
old_ids={e.get("event_id") for e in old_events}
for event in new_events:
    if event.get("event_id") in old_ids: continue
    if event.get("action_class") in RESERVED:
        if actor.lower()!="mikehosley" or event.get("principal_id")!="mike-hosley" or event.get("role_id")!="human_operator":
            raise SystemExit("ERROR: reserved action requires GitHub actor mikehosley and principal mike-hosley with human_operator role")
print("Authenticated actor/path/action check passed.")
