#!/usr/bin/env python3
"""Validate Atomic Skill Node v2 documents and protect published records."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "skills-bank/schemas/skill_node.schema.json"
NODE_ROOT = ROOT / "skills-bank/nodes"

def canonical_hash(node: dict) -> str:
    payload = dict(node)
    payload.pop("content_hash", None)
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return "sha256:" + hashlib.sha256(canonical).hexdigest()

def published_immutability_check(base_ref: str, root: Path = ROOT) -> list[str]:
    """Reject modification or deletion of any node published in base_ref."""
    errors=[]
    try:
        names=subprocess.run(["git","ls-tree","-r","--name-only",base_ref,"skills-bank/nodes/"],
                             cwd=root,text=True,capture_output=True,check=True).stdout.splitlines()
    except subprocess.CalledProcessError as exc:
        return [f"cannot inspect base ref {base_ref}: {exc.stderr.strip()}"]
    for name in names:
        if not name.endswith((".yaml",".yml")):
            continue
        prior=subprocess.run(["git","show",f"{base_ref}:{name}"],cwd=root,text=True,capture_output=True)
        if prior.returncode:
            continue
        try:
            old=yaml.safe_load(prior.stdout)
        except yaml.YAMLError:
            continue
        if not isinstance(old,dict) or old.get("status")!="read_only_published":
            continue
        current=root/name
        if not current.exists():
            errors.append(f"{name}: published node deletion is prohibited; create a superseding node instead")
        elif current.read_text(encoding="utf-8") != prior.stdout:
            errors.append(f"{name}: published node is immutable; create a new superseding skill_id and retain this record")
    return errors

def main() -> int:
    parser=argparse.ArgumentParser()
    parser.add_argument("--base-ref", help="Git ref to compare against for published-node immutability")
    args=parser.parse_args()
    schema=json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator=Draft202012Validator(schema,format_checker=FormatChecker())
    files=sorted(list(NODE_ROOT.rglob("*.yaml"))+list(NODE_ROOT.rglob("*.yml"))) if NODE_ROOT.exists() else []
    failed=False
    seen=set()
    if not files:
        print("FAIL: no node YAML files found under skills-bank/nodes/")
        failed=True
    for path in files:
        try:
            node=yaml.safe_load(path.read_text(encoding="utf-8"))
            if not isinstance(node,dict):
                raise ValueError("document root must be a mapping")
            errors=sorted(validator.iter_errors(node),key=lambda e:list(map(str,e.absolute_path)))
            if errors:
                failed=True
                for err in errors:
                    loc=".".join(map(str,err.absolute_path)) or "<root>"
                    print(f"FAIL {path.relative_to(ROOT)}:{loc}: {err.message}")
                continue
            sid=node["skill_id"]
            if sid in seen:
                failed=True
                print(f"FAIL {path.relative_to(ROOT)}: duplicate skill_id {sid}")
                continue
            seen.add(sid)
            expected=canonical_hash(node)
            if node["content_hash"]!=expected:
                failed=True
                print(f"FAIL {path.relative_to(ROOT)}: content_hash mismatch; expected {expected}")
            else:
                print(f"PASS {path.relative_to(ROOT)} ({sid})")
        except Exception as exc:
            failed=True
            print(f"FAIL {path.relative_to(ROOT)}: {exc}")
    if args.base_ref:
        immutability_errors=published_immutability_check(args.base_ref)
        for error in immutability_errors:
            print("FAIL IMMUTABILITY: "+error)
        failed=failed or bool(immutability_errors)
    return 1 if failed else 0

if __name__=="__main__":
    sys.exit(main())
