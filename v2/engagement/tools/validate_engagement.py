#!/usr/bin/env python3
"""Fail-closed structural, identity, provenance and privacy-boundary checks."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
    "method": ROOT / "schemas/method.schema.json",
    "onboarding": ROOT / "schemas/onboarding.schema.json",
    "experiment": ROOT / "schemas/experiment.schema.json",
}
SENSITIVE_KEYS = {"student_name", "learner_name", "email", "phone", "raw_transcript", "raw_audio", "raw_video", "student_work"}
def load(path): return json.loads(path.read_text(encoding="utf-8"))
def validate_record(kind, path, errors):
    schema = load(SCHEMAS[kind]); record = load(path)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for error in sorted(validator.iter_errors(record), key=lambda e: list(map(str, e.path))):
        errors.append(f"{path}: {'.'.join(map(str,error.path)) or '<root>'}: {error.message}")
    def scan(value, location="$"):
        if isinstance(value, dict):
            for key, child in value.items():
                if key.lower() in SENSITIVE_KEYS:
                    errors.append(f"{path}: prohibited sensitive field at {location}.{key}")
                scan(child, f"{location}.{key}")
        elif isinstance(value, list):
            for i, child in enumerate(value): scan(child, f"{location}[{i}]")
    scan(record)
    return record
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,default=ROOT)
    args=parser.parse_args(); errors=[]; seen=set()
    schema_dir=args.root/"schemas"
    for schema_path in schema_dir.glob("*.schema.json"):
        try: Draft202012Validator.check_schema(load(schema_path))
        except Exception as exc: errors.append(f"{schema_path}: invalid schema: {exc}")
    records=[]
    for kind,folder in [("method","methods"),("onboarding","onboarding"),("experiment","experiments")]:
        for path in sorted((args.root/folder).glob("*.json")):
            try:
                record=validate_record(kind,path,errors); records.append((kind,path,record))
                key=(kind,record.get("method_id") or record.get("onboarding_id") or record.get("experiment_id"))
                if key in seen: errors.append(f"{path}: duplicate identity {key}")
                seen.add(key)
            except Exception as exc: errors.append(f"{path}: unreadable/invalid JSON: {exc}")
    for path in sorted((args.root/"registries").glob("*.json")):
        try:
            reg=load(path); ids=set()
            for item in reg.get("records",[]):
                ident=(item.get("method_id"),item.get("record_version"))
                if ident in ids: errors.append(f"{path}: duplicate registry entry {ident}")
                ids.add(ident)
                target=args.root.parent.parent/item["path"] if item.get("path","").startswith("v2/") else None
                if target is None or not target.is_file():
                    errors.append(f"{path}: missing method target {item.get('path')}")
                else:
                    target_record=load(target)
                    if target_record.get("method_id") != item.get("method_id"):
                        errors.append(f"{path}: method identity mismatch for {item.get('path')}")
                    if target_record.get("record_version") != item.get("record_version"):
                        errors.append(f"{path}: method version mismatch for {item.get('path')}")
            experiment_ids=set()
            for item in reg.get("experiments",[]):
                ident=item.get("experiment_id")
                if ident in experiment_ids: errors.append(f"{path}: duplicate experiment registry identity {ident}")
                experiment_ids.add(ident)
                target=args.root.parent.parent/item["path"] if item.get("path","").startswith("v2/") else None
                if target is None or not target.is_file():
                    errors.append(f"{path}: missing experiment target {item.get('path')}")
                else:
                    target_record=load(target)
                    if target_record.get("experiment_id") != ident:
                        errors.append(f"{path}: experiment identity mismatch for {item.get('path')}")
                    if target_record.get("method_id") != item.get("method_id"):
                        errors.append(f"{path}: experiment method mismatch for {item.get('path')}")
        except Exception as exc: errors.append(f"{path}: invalid registry: {exc}")
    if errors:
        print("\n".join("FAIL: "+e for e in errors)); return 2
    print(f"PASS: {len(list(schema_dir.glob('*.schema.json')))} schemas; {len(records)} records; identities unique; registry targets present; privacy scan clear.")
    return 0
if __name__=="__main__": sys.exit(main())
