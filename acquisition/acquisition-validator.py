#!/usr/bin/env python3
"""USAS-001 fail-closed collection and Atom rights/provenance validator."""
from __future__ import annotations

import json
import pathlib
import re
import sys

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = pathlib.Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent
SCHEMAS = ROOT / "schemas"
SOURCE_REGISTER = ROOT / "source-register"
ATOM_REGISTER = ROOT / "atom-register"
ATOM_CORPUS = REPO_ROOT / "atoms"
POLICY_PATH = ROOT / "rights-register" / "rights-policy.yaml"
SUBJECT_TAXONOMY_PATH = ROOT / "selection" / "subject-taxonomy.json"
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", re.DOTALL)


def load_json(path: pathlib.Path) -> dict:
    with path.open("r", encoding="utf-8") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise ValueError("top-level JSON value must be an object")
    return value


def canonical_atom_ids() -> set[str]:
    found: set[str] = set()
    for path in ATOM_CORPUS.rglob("*.md"):
        try:
            match = FRONTMATTER.match(path.read_text(encoding="utf-8"))
            if not match:
                continue
            metadata = yaml.safe_load(match.group(1)) or {}
            atom_id = metadata.get("id") if isinstance(metadata, dict) else None
            if isinstance(atom_id, str) and atom_id.strip():
                found.add(atom_id.strip())
        except (OSError, UnicodeError, yaml.YAMLError):
            continue
    return found


def main() -> int:
    errors: list[str] = []
    try:
        manifest_validator = Draft202012Validator(
            load_json(SCHEMAS / "collection-manifest.schema.json"), format_checker=FormatChecker()
        )
        atom_validator = Draft202012Validator(
            load_json(SCHEMAS / "atom.schema.json"), format_checker=FormatChecker()
        )
        policy = yaml.safe_load(POLICY_PATH.read_text(encoding="utf-8"))
        taxonomy = load_json(SUBJECT_TAXONOMY_PATH)
        registered_subjects = {item.get("code") for item in taxonomy.get("subjects", []) if isinstance(item, dict)}
        if not registered_subjects:
            raise ValueError("subject taxonomy has no registered subject codes")
        if not isinstance(policy, dict) or policy.get("policy_version") != "USAS-001":
            raise ValueError("rights policy missing or has an unsupported policy_version")
    except (OSError, ValueError, json.JSONDecodeError, yaml.YAMLError) as exc:
        print(f"USAS-001 CONFIGURATION ERROR: {exc}", file=sys.stderr)
        return 2

    collections: dict[str, dict] = {}
    for path in sorted(SOURCE_REGISTER.rglob("*.json")) if SOURCE_REGISTER.exists() else []:
        try:
            data = load_json(path)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            errors.append(f"[MANIFEST READ] {path}: {exc}")
            continue
        for err in manifest_validator.iter_errors(data):
            errors.append(f"[MANIFEST SCHEMA] {path}: {err.message}")
        if data.get("subject") not in registered_subjects:
            errors.append("[UNKNOWN SUBJECT] " + str(path) + ": unregistered subject " + str(data.get("subject")))
        target = data.get("target_selection")
        if isinstance(target, dict) and target.get("selected_target_type") not in policy.get("target_types", {}):
            errors.append("[UNKNOWN TARGET TYPE] " + str(path) + ": unregistered target " + str(target.get("selected_target_type")))
        cid = data.get("collection_id")
        rights = data.get("rights", {})
        status = rights.get("rights_status") if isinstance(rights, dict) else None
        expected_gate = policy.get("collection_gates", {}).get(status)
        if data.get("publication_gate") != expected_gate:
            errors.append(f"[GATE MISMATCH] {path}: status={status!r} requires gate={expected_gate!r}")
        if status == "unverified" and data.get("publication_gate") != "quarantined":
            errors.append(f"[UNVERIFIED SOURCE] {path}: must be quarantined")
        if isinstance(cid, str):
            if cid in collections:
                errors.append(f"[DUPLICATE COLLECTION] {path}: duplicate collection_id {cid!r}")
            collections[cid] = data

    known_atom_ids = canonical_atom_ids()
    seen_atom_ids: set[str] = set()
    for path in sorted(ATOM_REGISTER.rglob("*.json")) if ATOM_REGISTER.exists() else []:
        try:
            atom = load_json(path)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            errors.append(f"[ATOM RECORD READ] {path}: {exc}")
            continue
        for err in atom_validator.iter_errors(atom):
            errors.append(f"[ATOM SCHEMA] {path}: {err.message}")
        atom_id = atom.get("atom_id")
        if isinstance(atom_id, str):
            if atom_id in seen_atom_ids:
                errors.append(f"[DUPLICATE ATOM RECORD] {path}: duplicate sidecar for {atom_id!r}")
            seen_atom_ids.add(atom_id)
            if atom_id not in known_atom_ids:
                errors.append(f"[UNKNOWN CANONICAL ATOM] {path}: {atom_id!r} does not exist in atoms/**/*.md")

        license_data = atom.get("atom_license", {})
        if isinstance(license_data, dict):
            if license_data.get("attribution_required") and not license_data.get("attribution_text"):
                errors.append(f"[MISSING ATTRIBUTION] {path}: attribution_text is required")
            if license_data.get("share_alike") and not license_data.get("downstream_compatibility_tag"):
                errors.append(f"[SHARE-ALIKE TAG] {path}: downstream compatibility tag is required")

        auth_type = atom.get("authorship_type")
        traces = atom.get("source_trace", [])
        if isinstance(traces, list):
            for trace in traces:
                if not isinstance(trace, dict):
                    continue
                cid = trace.get("collection_id")
                if cid not in collections:
                    errors.append(f"[BROKEN TRACE] {path}: unknown collection_id {cid!r}")
                    continue
                source = collections[cid]
                status = source.get("rights", {}).get("rights_status")
                for rule in policy.get("prohibited_combinations", []):
                    if rule.get("authorship_type") == auth_type and status in rule.get("forbidden_source_status", []):
                        errors.append(f"[PROHIBITED COMBINATION] {path}: {auth_type} cannot reference {cid!r} ({status})")
                if source.get("publication_gate") in {"quarantined", "metadata_only"} and auth_type != "independently_authored":
                    errors.append(f"[SOURCE GATE] {path}: {cid!r} is not approved for content extraction")
    if errors:
        print("USAS-001 VALIDATION FAILED:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(
        f"USAS-001 PASSED: {len(collections)} collection manifests, "
        f"{len(seen_atom_ids)} Atom rights/provenance records, "
        f"{len(known_atom_ids)} canonical Atom IDs inventoried."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
