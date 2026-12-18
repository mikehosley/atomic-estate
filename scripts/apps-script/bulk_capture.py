#!/usr/bin/env python3
"""Discover and clone every Apps Script project visible to the authenticated clasp account.

Run from the repository root after clasp login.
This tool never reads or writes OAuth credentials and never overwrites an existing snapshot.
"""
from __future__ import annotations
import hashlib, json, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path.cwd()
SNAPSHOT_ROOT = ROOT / "apps-script-snapshots"
INVENTORY_DIR = ROOT / "governance" / "apps-script" / "inventory"
MANIFEST_PATH = ROOT / "governance" / "apps-script" / "project-manifest.json"
ID_RE = re.compile(r"(?<![A-Za-z0-9_-])([A-Za-z0-9_-]{25,})(?![A-Za-z0-9_-])")

def run(args, cwd=None):
    p = subprocess.run(args, cwd=cwd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise RuntimeError(f"Command failed ({p.returncode}): {' '.join(args)}\n{p.stderr}")
    return p.stdout

def parse_projects(raw):
    try:
        data = json.loads(raw)
        if isinstance(data, list):
            rows = []
            for item in data:
                if isinstance(item, dict):
                    sid = item.get("scriptId") or item.get("id")
                    name = item.get("title") or item.get("name") or "unnamed-project"
                    if sid:
                        rows.append({"script_id": str(sid), "display_name": str(name)})
            if rows:
                return rows
    except json.JSONDecodeError:
        pass
    rows = []
    for line in raw.splitlines():
        ids = ID_RE.findall(line)
        if len(ids) == 1:
            sid = ids[0]
            name = line.replace(sid, "").strip(" \t-():")
            rows.append({"script_id": sid, "display_name": name or "unnamed-project"})
    unique = {r["script_id"]: r for r in rows}
    if not unique:
        raise RuntimeError("Could not safely parse clasp list output. No projects were cloned.")
    return sorted(unique.values(), key=lambda x: (x["display_name"].lower(), x["script_id"]))

def safe_name(value):
    value = re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip("-._")
    return (value or "unnamed-project")[:64]

def source_hash(folder):
    h = hashlib.sha256()
    for path in sorted(p for p in folder.rglob("*") if p.is_file()
                       and p.name not in {".clasp.json", ".clasprc.json"}):
        h.update(path.relative_to(folder).as_posix().encode())
        h.update(b"\0"); h.update(path.read_bytes()); h.update(b"\0")
    return h.hexdigest()

def main():
    if not MANIFEST_PATH.exists():
        raise RuntimeError(f"Required manifest not found: {MANIFEST_PATH}")
    INVENTORY_DIR.mkdir(parents=True, exist_ok=True)
    SNAPSHOT_ROOT.mkdir(parents=True, exist_ok=True)
    raw = run(["clasp", "list"])
    (INVENTORY_DIR / "clasp-list.raw.txt").write_text(raw, encoding="utf-8")
    projects = parse_projects(raw)
    (INVENTORY_DIR / "discovered-projects.json").write_text(
        json.dumps(projects, indent=2) + "\n", encoding="utf-8")
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    existing = {p.get("script_id"): p for p in manifest.get("projects", []) if p.get("script_id")}
    by_name = {p.get("display_name", "").strip().lower(): p for p in manifest.get("projects", [])}
    results = []
    for item in projects:
        sid, title = item["script_id"], item["display_name"]
        known = existing.get(sid) or by_name.get(title.strip().lower())
        key = known.get("project_key") if known else safe_name(title).lower()
        destination = SNAPSHOT_ROOT / f"{safe_name(key)}__{sid}"
        if destination.exists() and any(destination.iterdir()):
            status = "EXISTING_SNAPSHOT_NOT_OVERWRITTEN"
        else:
            destination.mkdir(parents=True, exist_ok=True)
            run(["clasp", "clone", sid], cwd=destination)
            status = "CLONED"
        record = {
            "project_key": key, "display_name": title, "script_id": sid,
            "domain": known.get("domain", "UNCLASSIFIED") if known else "UNCLASSIFIED",
            "purpose": known.get("purpose", "Purpose requires owner confirmation") if known else "Purpose requires owner confirmation",
            "lifecycle_state": known.get("lifecycle_state", "PENDING_CLASSIFICATION") if known else "PENDING_CLASSIFICATION",
            "retirement_eligible": known.get("retirement_eligible", "UNDETERMINED") if known else "UNDETERMINED",
            "inventory_verification": "VERIFIED_BY_CLASP_LIST", "source_capture": status,
            "snapshot_path": destination.relative_to(ROOT).as_posix(),
            "source_sha256": source_hash(destination),
            "triggers_audited": "NOT_EXPOSED_BY_CLASP_CAPTURE",
            "dependencies_audited": "PENDING", "runtime_parity": "PENDING"
        }
        if key == "assetos":
            record["lifecycle_state"] = "PRESERVE_DO_NOT_RETIRE"
            record["retirement_eligible"] = False
        results.append(record)
    discovered_ids = {p["script_id"] for p in projects}
    represented_keys = {p.get("project_key") for p in results}
    for old in manifest.get("projects", []):
        if old.get("script_id") and old["script_id"] not in discovered_ids:
            if old.get("project_key") not in represented_keys:
                old["inventory_verification"] = "NOT_VISIBLE_IN_CURRENT_CLASP_ACCOUNT"
                results.append(old)
                represented_keys.add(old.get("project_key"))
        elif not old.get("script_id") and old.get("project_key") not in represented_keys:
            # Retain unverified seed records, but never duplicate a record
            # already matched by display name to a discovered Script ID.
            results.append(old)
            represented_keys.add(old.get("project_key"))
    hashes = {}
    for record in results:
        digest = record.get("source_sha256")
        if digest:
            hashes.setdefault(digest, []).append({
                "project_key": record.get("project_key"),
                "display_name": record.get("display_name"),
                "script_id": record.get("script_id"),
                "snapshot_path": record.get("snapshot_path")
            })
    duplicate_groups = [items for items in hashes.values() if len(items) > 1]
    duplicate_report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "method": "SHA-256 of relative source paths and file bytes; clasp metadata excluded",
        "groups": duplicate_groups,
        "note": "Identical source hashes are review candidates, not authorization to merge or retire projects."
    }
    (INVENTORY_DIR / "duplicate-candidates.json").write_text(
        json.dumps(duplicate_report, indent=2) + "\n", encoding="utf-8")
    manifest["projects"] = results
    manifest["status"] = "SOURCE_CAPTURED_REVIEW_REQUIRED"
    manifest["last_reconciled_at"] = datetime.now(timezone.utc).isoformat()
    manifest["inventory_source"] = "clasp list; automated bulk capture"
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Discovered {len(projects)} projects; manifest updated.")
    print(f"Snapshots: {SNAPSHOT_ROOT}")
    print("Trigger, deployment, dependency, and runtime audits remain separate evidence tasks.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
