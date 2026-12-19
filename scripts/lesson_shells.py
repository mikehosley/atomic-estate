#!/usr/bin/env python3
"""Idempotent K-12 trilingual lesson-shell scaffolder and version controller."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from datetime import datetime, timezone
from pathlib import Path

SUBJECTS={"mathematics","english","arabic"}
GRADES={"K",*(str(n) for n in range(1,13))}
STATIONS=("script","storyboard","recording","thumbnail","edit","captions","assets","qa","release")

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists(): return False
    path.write_text(data, encoding="utf-8")
    return True

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def shell_id(lesson):
    return lesson.get("video_id") or f"AE-{lesson['subject'][:3].upper()}-{lesson['lesson_id']}-VIDEO-001"

def validate_lesson(item):
    errors=[]
    for key in ("lesson_id","subject","grade","title","atom_ids","source_paths","source_commit"):
        if not item.get(key): errors.append(f"missing {key}")
    if item.get("subject") not in SUBJECTS: errors.append("invalid subject")
    if str(item.get("grade")) not in GRADES: errors.append("grade outside K-12")
    if not isinstance(item.get("atom_ids"),list) or not item.get("atom_ids"): errors.append("atom_ids must be non-empty")
    if not isinstance(item.get("source_paths"),list) or not item.get("source_paths"): errors.append("source_paths must be non-empty")
    if item.get("source_commit") and not re.fullmatch(r"[0-9a-f]{40}",item["source_commit"]): errors.append("source_commit must be a full 40-char SHA")
    return errors

def make_shell(root,item):
    vid=shell_id(item); shell=root/"studio"/"videos"/vid
    vdir=shell/"versions"/"v0001"
    source_hashes={}
    for rel in item.get("source_paths",[]):
        p=root/rel
        if p.is_file(): source_hashes[rel]=digest(p)
    version={
      "version":"1.0.0","version_number":1,"lesson_id":item["lesson_id"],
      "subject":item["subject"],"grade":str(item["grade"]),"title":item["title"],
      "atom_ids":item["atom_ids"],"source":{"commit":item["source_commit"],"paths":item["source_paths"],"sha256":source_hashes},
      "packet":{"path":item.get("packet_path"),"version":item.get("packet_version")},
      "created_at":datetime.now(timezone.utc).isoformat(),"immutable":True
    }
    current={
      "schema_version":"1.0.0","video_id":vid,"lesson_id":item["lesson_id"],
      "product":"K-12 Masterclass","subject":item["subject"],"grade":str(item["grade"]),
      "title":item["title"],"atom_ids":item["atom_ids"],"current_version":"1.0.0",
      "current_version_path":"versions/v0001/version.json","source_commit":item["source_commit"],
      "state":"ASSEMBLY","commercial_release":"HOLD",
      "stations":{s:{"state":"NOT_STARTED"} for s in STATIONS},
      "change_control":{"next_version":2,"immutable_versions":True,"active_batch_pins_version":True},
      "blockers":[],"history":[{"event":"SHELL_CREATED","version":"1.0.0"}]
    }
    shell.mkdir(parents=True,exist_ok=True)
    (shell/"versions").mkdir(exist_ok=True)
    created=[]
    if write_new(vdir/"version.json",json.dumps(version,indent=2)+"\n"): created.append("version")
    if write_new(shell/"video.json",json.dumps(current,indent=2)+"\n"): created.append("pointer")
    for station in STATIONS:
        (shell/station).mkdir(parents=True,exist_ok=True)
        if write_new(shell/station/".gitkeep",""): created.append(station)
    write_new(shell/"assets"/"manifest.json",json.dumps({"schema_version":"1.0.0","video_id":vid,"assets":[]},indent=2)+"\n")
    write_new(shell/"README.md",f"# {item['title']}\n\n- Video ID: `{vid}`\n- Lesson: `{item['lesson_id']}`\n- Subject: {item['subject']}\n- Grade: {item['grade']}\n- Version pointer: `video.json`\n- Immutable snapshots: `versions/`\n\nUse the repository-level `scripts/lesson_shells.py` commands. Do not overwrite version snapshots.\n")
    return vid,created

def inventory(root):
    cat=read_json(root/"studio/lesson-shells/lesson-catalog.json")
    lessons=cat.get("lessons",[])
    return cat,lessons

def validate(root):
    cat,lessons=inventory(root); errors=[]; seen=set()
    for item in lessons:
        errors += [f"{item.get('lesson_id','?')}: {e}" for e in validate_lesson(item)]
        key=(item.get("subject"),str(item.get("grade")),item.get("lesson_id"))
        if key in seen: errors.append(f"duplicate lesson key: {key}")
        seen.add(key)
    for p in (root/"studio/videos").glob("*/video.json"):
        try:
            v=read_json(p); version=p.parent/v["current_version_path"]
            if not version.is_file(): errors.append(f"{p}: current version snapshot missing")
            if v.get("commercial_release")=="APPROVED" and v.get("state")!="RELEASED": errors.append(f"{p}: release approval/state conflict")
            if not v.get("atom_ids"): errors.append(f"{p}: atom_ids missing")
        except Exception as exc: errors.append(f"{p}: {exc}")
    return errors

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("command",choices=("inventory","scaffold","validate","report","snapshot"))
    ap.add_argument("--repo",default=".")
    ap.add_argument("--catalog",default="studio/lesson-shells/lesson-catalog.json")
    ap.add_argument("--shell")
    a=ap.parse_args(); root=Path(a.repo).resolve()
    if a.command=="snapshot":
        if not a.shell: ap.error("snapshot requires --shell")
        print("Snapshot operation is intentionally gated: use the reviewed version-bump workflow; immutable snapshots are never overwritten.")
        return 2
    cat,lessons=inventory(root)
    if a.command=="inventory":
        print(json.dumps({"catalog_lessons":len(lessons),"subjects":cat["scope"]["subjects"],"grades":cat["scope"]["grades"],"coverage_gaps":cat.get("coverage_gaps",[])},indent=2)); return 0
    if a.command=="scaffold":
        failures=[]; created=0
        for item in lessons:
            errs=validate_lesson(item)
            if errs: failures.append({"lesson_id":item.get("lesson_id"),"errors":errs}); continue
            vid,parts=make_shell(root,item); created+=bool(parts)
            print(f"{vid}: {'created '+','.join(parts) if parts else 'already exists'}")
        if failures: print(json.dumps(failures,indent=2),file=sys.stderr); return 1
        print(f"Catalog entries: {len(lessons)}; shells newly initialized: {created}")
        return 0
    if a.command=="validate":
        errors=validate(root)
        if errors: print("\n".join(errors),file=sys.stderr); return 1
        print(f"PASS: {len(lessons)} catalog entries; shell/version integrity valid."); return 0
    shells=list((root/"studio/videos").glob("*/video.json"))
    by_subject={}
    for p in shells:
        v=read_json(p); by_subject[v["subject"]]=by_subject.get(v["subject"],0)+1
    print(json.dumps({"shells":len(shells),"by_subject":by_subject,"catalog_entries":len(lessons),"coverage_gaps":cat.get("coverage_gaps",[])},indent=2))
    return 0
if __name__=="__main__": raise SystemExit(main())
