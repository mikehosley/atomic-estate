#!/usr/bin/env python3
"""Validate private VOICE-001 JSONL manifest and local WAV files."""
import argparse, json, sys, wave
from pathlib import Path

def validate(root, manifest, expected):
    errors=[]; ids=set(); paths=set(); count=0
    try: lines=manifest.read_text(encoding="utf-8").splitlines()
    except OSError as exc: return [f"cannot read manifest: {exc}"], 0
    for n,line in enumerate(lines,1):
        if not line.strip(): continue
        try: row=json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {n}: invalid JSON: {exc}"); continue
        keys=("segment_id","audio_path","transcript","source_recording_id")
        if any(not isinstance(row.get(k),str) or not row[k].strip() for k in keys):
            errors.append(f"line {n}: required fields missing or blank"); continue
        sid,rel=row["segment_id"],row["audio_path"]
        if sid in ids: errors.append(f"line {n}: duplicate segment_id {sid}")
        if rel in paths: errors.append(f"line {n}: duplicate audio_path {rel}")
        ids.add(sid); paths.add(rel)
        p=(root/rel).resolve()
        try: p.relative_to(root.resolve())
        except ValueError: errors.append(f"line {n}: path escapes dataset root"); continue
        if p.suffix.lower()!=".wav": errors.append(f"line {n}: not WAV: {rel}"); continue
        if not p.is_file(): errors.append(f"line {n}: missing file: {rel}"); continue
        try:
            with wave.open(str(p),"rb") as w:
                if w.getnchannels()<1 or w.getframerate()<1 or w.getnframes()<1: errors.append(f"line {n}: empty WAV: {rel}")
        except (wave.Error,OSError) as exc: errors.append(f"line {n}: unreadable WAV {rel}: {exc}")
        count+=1
    if count!=expected: errors.append(f"expected {expected} valid rows; found {count}")
    return errors,count

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",required=True,type=Path); ap.add_argument("--manifest",required=True,type=Path)
    ap.add_argument("--expected-segments",type=int,default=170); a=ap.parse_args()
    errors,count=validate(a.root,a.manifest,a.expected_segments)
    print(json.dumps({"valid":not errors,"valid_rows":count,"errors":errors},indent=2))
    return 1 if errors else 0
if __name__=="__main__": sys.exit(main())
