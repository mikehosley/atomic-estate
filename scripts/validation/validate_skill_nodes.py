#!/usr/bin/env python3
"""Validate v2 atomic skill YAML nodes and their immutable content hashes."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "skills-bank/schemas/skill_node.schema.json"
NODE_ROOT = ROOT / "skills-bank"
schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
validator = Draft202012Validator(schema, format_checker=FormatChecker())
files = sorted(p for p in NODE_ROOT.rglob("*.yaml") if "/schemas/" not in p.as_posix())
files += sorted(p for p in NODE_ROOT.rglob("*.yml") if "/schemas/" not in p.as_posix())
if not files:
    print("No skill-node YAML files found; schema check only.")
    sys.exit(0)
failed = False
seen = set()
for path in files:
    try:
        node = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(node, dict):
            raise ValueError("document root must be a mapping")
        errors = sorted(validator.iter_errors(node), key=lambda e: list(map(str, e.absolute_path)))
        if errors:
            failed = True
            for err in errors:
                loc = ".".join(map(str, err.absolute_path)) or "<root>"
                print(f"FAIL {path}:{loc}: {err.message}")
            continue
        sid = node["skill_id"]
        if sid in seen:
            failed = True
            print(f"FAIL {path}: duplicate skill_id {sid}")
            continue
        seen.add(sid)
        supplied = node["content_hash"]
        unhashed = dict(node)
        unhashed.pop("content_hash")
        canonical = json.dumps(unhashed, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        actual = "sha256:" + hashlib.sha256(canonical).hexdigest()
        if supplied != actual:
            failed = True
            print(f"FAIL {path}: content_hash mismatch; expected {actual}")
        else:
            print(f"PASS {path} ({sid})")
    except Exception as exc:
        failed = True
        print(f"FAIL {path}: {exc}")
sys.exit(1 if failed else 0)
