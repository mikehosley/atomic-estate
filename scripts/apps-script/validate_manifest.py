#!/usr/bin/env python3
"""Fail-closed checks for the Atomic Taxonomy Apps Script project register."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "governance/apps-script/project-manifest.json"

def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

data = json.loads(MANIFEST.read_text(encoding="utf-8"))
if data.get("organization") != "Atomic Taxonomy":
    fail("organization must remain Atomic Taxonomy")

projects = data.get("projects")
if not isinstance(projects, list):
    fail("projects must be an array")

keys, script_ids = set(), set()
for p in projects:
    key = p.get("project_key")
    if not key or key in keys:
        fail(f"missing or duplicate project_key: {key!r}")
    keys.add(key)
    sid = p.get("script_id")
    if sid:
        if sid in script_ids:
            fail(f"duplicate Script ID: {sid}")
        script_ids.add(sid)
    if p.get("lifecycle_state") == "RETIRED_VERIFIED":
        required = ("source_capture", "triggers_audited", "dependencies_audited", "runtime_parity")
        if any(p.get(field) not in ("VERIFIED", "COMPLETE") for field in required):
            fail(f"{key}: cannot mark retired without source, trigger, dependency, and runtime verification")
        if p.get("retirement_eligible") is not True:
            fail(f"{key}: retirement requires explicit retirement_eligible=true")

asset = next((p for p in projects if p.get("project_key") == "assetos"), None)
if asset is None:
    fail("AssetOS preservation record is mandatory")
if asset.get("lifecycle_state") != "PRESERVE_DO_NOT_RETIRE":
    fail("AssetOS lifecycle_state must remain PRESERVE_DO_NOT_RETIRE")
if asset.get("retirement_eligible") is not False:
    fail("AssetOS retirement_eligible must remain false")
if asset.get("script_id") is None and asset.get("inventory_verification") != "PENDING_INVENTORY":
    fail("AssetOS cannot be marked inventory-verified without a Script ID")
print(f"PASS: {len(projects)} registered projects; AssetOS preservation invariant enforced.")
