#!/usr/bin/env python3
"""Validate curriculum package manifests and Git-tracked SHA-256 provenance.

Uses only the Python standard library. The JSON Schema is the published
contract; this executable validator enforces its supported constraints and
checks the bytes of every Git-backed asset.
"""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath

REQUIRED_KEYS = {
    "schema_version", "package_id", "version", "status", "generated_at",
    "source_commit", "assets", "release_approval",
}
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
HEX40_RE = re.compile(r"^[0-9a-f]{40}$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
VALID_STATUS = {"draft", "validated", "approved", "released"}
ASSET_KEYS = {"asset_id", "path", "storage", "sha256", "size_bytes"}
APPROVAL_KEYS = {"approved", "approved_by", "approved_at"}


def valid_datetime(value):
    if not isinstance(value, str):
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return "T" in value
    except ValueError:
        return False


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_manifest(manifest_path, repo_root):
    errors = []
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{manifest_path}: cannot read valid JSON: {exc}"]

    if not isinstance(data, dict):
        return [f"{manifest_path}: manifest must be a JSON object"]

    missing = REQUIRED_KEYS - set(data)
    unknown = set(data) - REQUIRED_KEYS
    if missing:
        errors.append(f"{manifest_path}: missing keys {sorted(missing)}")
    if unknown:
        errors.append(f"{manifest_path}: unknown keys {sorted(unknown)}")
    if missing:
        return errors

    if data["schema_version"] != "1.0.0":
        errors.append(f"{manifest_path}: unsupported schema_version")
    if not isinstance(data["package_id"], str) or not re.fullmatch(r"[a-z0-9-]+", data["package_id"]):
        errors.append(f"{manifest_path}: invalid package_id")
    if not isinstance(data["version"], str) or not SEMVER_RE.fullmatch(data["version"]):
        errors.append(f"{manifest_path}: invalid semver")
    if data["status"] not in VALID_STATUS:
        errors.append(f"{manifest_path}: invalid status")
    if not valid_datetime(data["generated_at"]):
        errors.append(f"{manifest_path}: generated_at must be an ISO-8601 date-time")
    if not isinstance(data["source_commit"], str) or not HEX40_RE.fullmatch(data["source_commit"]):
        errors.append(f"{manifest_path}: invalid source_commit")

    assets = data["assets"]
    if not isinstance(assets, list) or not assets:
        errors.append(f"{manifest_path}: assets must be a non-empty list")
    else:
        for idx, asset in enumerate(assets):
            prefix = f"{manifest_path}: asset[{idx}]"
            if not isinstance(asset, dict):
                errors.append(f"{prefix} must be an object")
                continue
            missing_asset = ASSET_KEYS - set(asset)
            unknown_asset = set(asset) - ASSET_KEYS
            if missing_asset:
                errors.append(f"{prefix} missing keys {sorted(missing_asset)}")
                continue
            if unknown_asset:
                errors.append(f"{prefix} unknown keys {sorted(unknown_asset)}")
            if not isinstance(asset["asset_id"], str) or not asset["asset_id"]:
                errors.append(f"{prefix} invalid asset_id")
            rel = asset["path"]
            if not isinstance(rel, str) or not rel:
                errors.append(f"{prefix} invalid path")
                continue
            posix_path = PurePosixPath(rel)
            if posix_path.is_absolute() or ".." in posix_path.parts:
                errors.append(f"{prefix} path must be relative and stay inside repository")
                continue
            if asset["storage"] not in {"git", "external"}:
                errors.append(f"{prefix} invalid storage")
            if not isinstance(asset["sha256"], str) or not HEX64_RE.fullmatch(asset["sha256"]):
                errors.append(f"{prefix} invalid sha256")
            if isinstance(asset["size_bytes"], bool) or not isinstance(asset["size_bytes"], int) or asset["size_bytes"] < 0:
                errors.append(f"{prefix} invalid size_bytes")
            if asset["storage"] == "git":
                target = (repo_root / Path(*posix_path.parts)).resolve()
                if repo_root.resolve() not in target.parents:
                    errors.append(f"{prefix} path escapes repository")
                elif not target.is_file():
                    errors.append(f"{prefix} missing file {rel}")
                elif HEX64_RE.fullmatch(str(asset["sha256"])) and sha256_file(target) != asset["sha256"]:
                    errors.append(f"{prefix} sha256 mismatch")

    approval = data["release_approval"]
    if not isinstance(approval, dict):
        errors.append(f"{manifest_path}: release_approval must be an object")
    else:
        missing_approval = APPROVAL_KEYS - set(approval)
        unknown_approval = set(approval) - APPROVAL_KEYS
        if missing_approval:
            errors.append(f"{manifest_path}: release_approval missing keys {sorted(missing_approval)}")
        if unknown_approval:
            errors.append(f"{manifest_path}: release_approval unknown keys {sorted(unknown_approval)}")
        if not isinstance(approval.get("approved"), bool):
            errors.append(f"{manifest_path}: release_approval.approved must be boolean")
        if approval.get("approved_by") is not None and not isinstance(approval.get("approved_by"), str):
            errors.append(f"{manifest_path}: release_approval.approved_by must be string or null")
        approved_at = approval.get("approved_at")
        if approved_at is not None and not valid_datetime(approved_at):
            errors.append(f"{manifest_path}: release_approval.approved_at must be date-time or null")
        if data["status"] in {"approved", "released"}:
            if approval.get("approved") is not True or not approval.get("approved_by") or not valid_datetime(approved_at):
                errors.append(f"{manifest_path}: approved/released status requires complete approval evidence")
        if approval.get("approved") is False and (approval.get("approved_by") is not None or approved_at is not None):
            errors.append(f"{manifest_path}: unapproved manifest must not carry approval identity/time")

    return errors


def main():
    repo_root = Path(__file__).resolve().parents[2]
    manifests = sorted((repo_root / "curriculum" / "manifests").glob("*.manifest.json"))
    if not manifests:
        print("No *.manifest.json files found under curriculum/manifests.", file=sys.stderr)
        return 1
    errors = [error for path in manifests for error in validate_manifest(path, repo_root)]
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Validated {len(manifests)} curriculum manifest(s) successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
