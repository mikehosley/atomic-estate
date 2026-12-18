#!/usr/bin/env python3
"""Apply the registered container-ID relabel on the isolated cutover branch."""
from __future__ import annotations
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "taxonomy/registries/container-identity-registry-v1.json"
MANIFEST = ROOT / "containers/manifest.json"
LEDGER = ROOT / "taxonomy/migrations/container-id-migration-2026-12-18.json"
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)

def fail(message: str) -> None:
    raise SystemExit(message)

def main() -> None:
    branch = os.environ.get("GITHUB_REF_NAME", "")
    if branch != "atomic-taxonomy-cutover":
        fail(f"Refusing to run on unexpected branch: {branch!r}")

    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    records = registry.get("records", [])
    entries = manifest.get("files", [])
    if len(records) != 256 or len(entries) != 256:
        fail(f"Expected exactly 256 registry and manifest records; got {len(records)} and {len(entries)}")

    by_path = {r["path"]: r for r in records}
    if len(by_path) != len(records):
        fail("Duplicate paths in identity registry")
    manifest_by_path = {r["path"]: r for r in entries}
    if set(by_path) != set(manifest_by_path):
        fail("Registry paths and manifest paths do not match exactly")

    seen_new_ids = set()
    seen_legacy_ids = set()
    changed_paths = []
    ledger_records = []

    for path_text, allocation in sorted(by_path.items()):
        entry = manifest_by_path[path_text]
        new_id = allocation["container_id"]
        legacy_id = allocation["legacy_container_id"]
        if new_id in seen_new_ids or legacy_id in seen_legacy_ids:
            fail(f"Duplicate new or legacy identity: {new_id} / {legacy_id}")
        seen_new_ids.add(new_id)
        seen_legacy_ids.add(legacy_id)
        path = ROOT / path_text
        raw = path.read_text(encoding="utf-8")
        match = FRONTMATTER.match(raw)
        if not match:
            fail(f"Missing supported YAML frontmatter: {path_text}")
        fm = match.group(1)
        id_match = re.search(r"(?m)^id:\s*[\"']?([^\"'\r\n#]+?)[\"']?\s*$", fm)
        if not id_match:
            fail(f"Missing simple id field: {path_text}")
        current_id = id_match.group(1).strip()
        legacy_field = re.search(r"(?m)^legacy_id:\s*[\"']?([^\"'\r\n#]+?)[\"']?\s*$", fm)
        if current_id == legacy_id:
            new_fm = fm[:id_match.start(1)] + new_id + fm[id_match.end(1):]
            if legacy_field:
                if legacy_field.group(1).strip() != legacy_id:
                    fail(f"Existing legacy_id conflicts with allocation: {path_text}")
            else:
                line_end = new_fm.find("\n", new_fm.find("id:"))
                if line_end < 0:
                    fail(f"Cannot locate id line end: {path_text}")
                new_fm = new_fm[:line_end+1] + f'legacy_id: "{legacy_id}"\n' + new_fm[line_end+1:]
            updated = raw[:match.start(1)] + new_fm + raw[match.end(1):]
            path.write_text(updated, encoding="utf-8", newline="")
            changed_paths.append(path_text)
        elif current_id == new_id:
            if not legacy_field or legacy_field.group(1).strip() != legacy_id:
                fail(f"Already relabeled record lacks correct legacy_id: {path_text}")
        else:
            fail(f"Unexpected current id {current_id!r} at {path_text}; expected {legacy_id!r} or {new_id!r}")

        manifest_entry = entry
        if str(manifest_entry.get("id")) == legacy_id:
            manifest_entry["legacy_id"] = legacy_id
            manifest_entry["id"] = new_id
        elif str(manifest_entry.get("id")) == new_id and str(manifest_entry.get("legacy_id")) == legacy_id:
            pass
        else:
            fail(f"Manifest ID conflict for {path_text}")
        # source_container_id is a source-native/legacy locator and is intentionally preserved.
        ledger_records.append({
            "container_id": new_id,
            "legacy_id": legacy_id,
            "source_container_id_preserved": manifest_entry.get("source_container_id"),
            "path": path_text,
            "operation": "frontmatter_id_relabel_only",
            "body_changed": False
        })

    if len(seen_new_ids) != 256:
        fail("New ID allocation is not one-to-one")
    manifest["identity_namespace"] = "CTN-"
    manifest["identity_registry"] = "taxonomy/registries/container-identity-registry-v1.json"
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    ledger = {
        "schema": "atomic-taxonomy-container-id-migration-v1",
        "branch": branch,
        "population": len(ledger_records),
        "operation": "One-shot frontmatter identity relabel; paths and body content retained.",
        "identity_policy": "id is now the permanent CTN identity; legacy_id preserves the prior code label; source_container_id remains unchanged as source provenance.",
        "records": ledger_records
    }
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Re-read and validate every file after mutation before creating a commit.
    registry_by_path = {r["path"]: r for r in records}
    manifest_by_path = {r["path"]: r for r in entries}
    for row in ledger_records:
        file_path = ROOT / row["path"]
        raw_bytes = file_path.read_bytes()
        raw = raw_bytes.decode("utf-8")
        match = FRONTMATTER.match(raw)
        fm = match.group(1) if match else ""
        id_value = re.search(r'(?m)^id:\s*["\']?([^"\'\r\n#]+?)["\']?\s*$', fm)
        legacy_value = re.search(r'(?m)^legacy_id:\s*["\']?([^"\'\r\n#]+?)["\']?\s*$', fm)
        if not id_value or id_value.group(1).strip() != row["container_id"]:
            fail(f"Post-migration ID validation failed: {row['path']}")
        if not legacy_value or legacy_value.group(1).strip() != row["legacy_id"]:
            fail(f"Post-migration legacy alias validation failed: {row['path']}")
        body = raw[match.end():]
        if body.startswith("\r\n"):
            body = body[2:]
        elif body.startswith("\n"):
            body = body[1:]
        body_digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
        whole_digest = hashlib.sha256(raw_bytes).hexdigest()
        allocation = registry_by_path[row["path"]]
        manifest_entry = manifest_by_path[row["path"]]
        method = str(manifest_entry.get("measurement_method") or "")
        local_scope = ("local file of record" in method.lower()) or ("no google docs source" in method.lower())
        if local_scope and body_digest != allocation["integrity"].get("legacy_body_sha256"):
            fail(f"Local file-of-record body hash mismatch: {row['path']}")
        allocation["integrity"]["whole_file_sha256"] = whole_digest
        allocation["integrity"]["whole_file_bytes"] = len(raw_bytes)
        allocation["integrity"]["whole_file_hash_status"] = "VERIFIED_POST_RELABEL"
        allocation["integrity"]["local_markdown_body_sha256"] = body_digest
        allocation["integrity"]["local_markdown_body_hash_status"] = (
            "VERIFIED_MATCHES_LEGACY_BODY_HASH" if local_scope else
            "NOT_COMPARABLE_TO_EXTERNAL_SOURCE_DOCUMENT_BODY_HASH"
        )
        manifest_entry["whole_file_sha256"] = whole_digest
        manifest_entry["whole_file_bytes"] = len(raw_bytes)
        row["whole_file_sha256"] = whole_digest

    REGISTRY.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ledger["records"] = ledger_records
    for row in ledger_records:
        row["whole_file_sha256"] = registry_by_path[row["path"]]["integrity"]["whole_file_sha256"]
    LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Commit the entire identity relabel as one atomic Git commit.
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], cwd=ROOT, check=True)
    subprocess.run(["git", "add", "containers", "taxonomy/registries/container-identity-registry-v1.json", "taxonomy/migrations/container-id-migration-2026-12-18.json"], cwd=ROOT, check=True)
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT)
    if diff.returncode == 0:
        print("No changes required; relabel already applied.")
        return
    subprocess.run(["git", "commit", "-m", "Relabel all containers into the CTN identity namespace"], cwd=ROOT, check=True)
    subprocess.run(["git", "push", "origin", "HEAD:atomic-taxonomy-cutover"], cwd=ROOT, check=True)
    print(json.dumps({"status":"APPLIED","records":len(ledger_records),"files_changed":len(changed_paths),"new_ids":len(seen_new_ids)},indent=2))

if __name__ == "__main__":
    main()
