#!/usr/bin/env python3
"""Validate voice-to-curriculum package references using only the stdlib.

This check proves that each voice manifest references exactly one curriculum
manifest by immutable package identity (package_id@version). It does not fetch
or verify external asset payloads; those remain storage-side evidence.
"""
import json
import re
import sys
from pathlib import Path

REF_RE = re.compile(r"^([a-z0-9-]+)@(\d+\.\d+\.\d+)$")
HEX40_RE = re.compile(r"^[0-9a-f]{40}$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


def read_json(path, errors):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{path}: cannot read valid JSON: {exc}")
        return None
    if not isinstance(value, dict):
        errors.append(f"{path}: manifest must be a JSON object")
        return None
    return value


def load_curriculum_manifests(root, errors):
    packages = {}
    paths = sorted((root / "curriculum" / "manifests").glob("*.manifest.json"))
    if not paths:
        errors.append("No curriculum manifests found")
    for path in paths:
        data = read_json(path, errors)
        if data is None:
            continue
        required = {"schema_version", "package_id", "version", "status",
                    "generated_at", "source_commit", "assets", "release_approval"}
        missing = required - set(data)
        if missing:
            errors.append(f"{path}: missing curriculum fields {sorted(missing)}")
            continue
        if data["schema_version"] != "1.0.0":
            errors.append(f"{path}: unsupported curriculum schema_version")
        if not isinstance(data["package_id"], str) or not re.fullmatch(r"[a-z0-9-]+", data["package_id"]):
            errors.append(f"{path}: invalid package_id")
            continue
        if not isinstance(data["version"], str) or not re.fullmatch(r"\d+\.\d+\.\d+", data["version"]):
            errors.append(f"{path}: invalid package version")
            continue
        if data["status"] not in {"draft", "validated", "approved", "released"}:
            errors.append(f"{path}: invalid package status")
        if not isinstance(data["source_commit"], str) or not HEX40_RE.fullmatch(data["source_commit"]):
            errors.append(f"{path}: invalid source_commit")
        if not isinstance(data["assets"], list) or not data["assets"]:
            errors.append(f"{path}: assets must be a non-empty array")
        else:
            for index, asset in enumerate(data["assets"]):
                if not isinstance(asset, dict):
                    errors.append(f"{path}: assets[{index}] must be an object")
                    continue
                for field in ("asset_id", "path", "storage", "sha256", "size_bytes"):
                    if field not in asset:
                        errors.append(f"{path}: assets[{index}] missing {field}")
                if asset.get("storage") not in {"git", "external"}:
                    errors.append(f"{path}: assets[{index}] invalid storage")
                if not isinstance(asset.get("sha256"), str) or not HEX64_RE.fullmatch(asset["sha256"]):
                    errors.append(f"{path}: assets[{index}] invalid sha256")
                size = asset.get("size_bytes")
                if isinstance(size, bool) or not isinstance(size, int) or size < 0:
                    errors.append(f"{path}: assets[{index}] invalid size_bytes")
        key = f'{data["package_id"]}@{data["version"]}'
        if key in packages:
            errors.append(f"{path}: duplicate curriculum package identity {key}")
        else:
            packages[key] = (path, data)
    return packages


def validate(root):
    errors = []
    packages = load_curriculum_manifests(root, errors)
    voice_paths = sorted((root / "voice-ingestion" / "manifests").glob("*.manifest.json"))
    if not voice_paths:
        errors.append("No voice manifests found")
    checked = 0
    for path in voice_paths:
        data = read_json(path, errors)
        if data is None:
            continue
        package_ref = data.get("package_ref")
        if not isinstance(package_ref, str):
            errors.append(f"{path}: package_ref must be a string")
            continue
        if not REF_RE.fullmatch(package_ref):
            errors.append(f"{path}: package_ref must use package-id@semver form")
            continue
        if package_ref not in packages:
            errors.append(f"{path}: unresolved package_ref '{package_ref}'")
            continue
        package_path, package = packages[package_ref]
        if package.get("package_id") != REF_RE.fullmatch(package_ref).group(1) or package.get("version") != REF_RE.fullmatch(package_ref).group(2):
            errors.append(f"{path}: package_ref does not match resolved curriculum identity at {package_path}")
            continue
        checked += 1
        print(f"LINK OK: {path} -> {package_path} ({package_ref}; package status={package.get('status')})")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Validated {checked} voice-to-curriculum provenance link(s).")
    print("External curriculum/audio payloads are not fetched or verified by this check.")
    return 0


def main():
    return validate(Path(__file__).resolve().parents[2])


if __name__ == "__main__":
    raise SystemExit(main())
