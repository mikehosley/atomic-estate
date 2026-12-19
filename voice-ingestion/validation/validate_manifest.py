#!/usr/bin/env python3
"""Validate voice ingestion manifests and Git-backed audio provenance.

Uses only the Python standard library. External audio is deliberately not
fetched: its declared digest and size are recorded, but require a separate
storage-side verification before an asset can be treated as present.
"""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath

REQUIRED_KEYS = {
    "schema_version", "job_id", "package_ref", "status", "retry_count",
    "max_retries", "generated_at", "source_commit", "provider",
    "source_audio", "output_audio", "usage", "release_approval",
}
PROVIDER_KEYS = {"name", "model_id", "voice_id"}
ASSET_KEYS = {
    "source_audio": {"asset_id", "path", "storage", "sha256", "size_bytes"},
    "output_audio": {"path", "storage", "format", "sample_rate_hz", "duration_sec", "sha256", "size_bytes"},
}
USAGE_KEYS = {"characters_processed", "cost_usd", "currency"}
APPROVAL_KEYS = {"approved", "approved_by", "approved_at"}
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
HEX40_RE = re.compile(r"^[0-9a-f]{40}$")
ID_RE = re.compile(r"^[a-z0-9-]+$")
VALID_STATUS = {"queued", "processing", "completed", "failed", "approved", "released"}
VALID_FORMATS = {"mp3", "wav", "flac", "ogg", "m4a"}


def valid_datetime(value):
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return "T" in value and parsed.tzinfo is not None
    except ValueError:
        return False


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_keys(label, value, expected, manifest_path, errors):
    if not isinstance(value, dict):
        errors.append(f"{manifest_path}: {label} must be an object")
        return False
    missing = expected - set(value)
    unknown = set(value) - expected
    if missing:
        errors.append(f"{manifest_path}: {label} missing keys {sorted(missing)}")
    if unknown:
        errors.append(f"{manifest_path}: {label} unknown keys {sorted(unknown)}")
    return not missing


def safe_target(relpath, repo_root):
    if not isinstance(relpath, str) or not relpath:
        return None
    posix = PurePosixPath(relpath)
    if posix.is_absolute() or ".." in posix.parts or "\\" in relpath:
        return None
    target = (repo_root / Path(*posix.parts)).resolve()
    root = repo_root.resolve()
    if target != root and root not in target.parents:
        return None
    return target


def check_asset(label, asset, repo_root, manifest_path, errors):
    if not check_keys(label, asset, ASSET_KEYS[label], manifest_path, errors):
        return
    target = safe_target(asset["path"], repo_root)
    if target is None:
        errors.append(f"{manifest_path}: {label}.path is unsafe or empty")
        return
    if asset["storage"] not in {"git", "external"}:
        errors.append(f"{manifest_path}: {label}.storage must be git or external")
    if not isinstance(asset["sha256"], str) or not HEX64_RE.fullmatch(asset["sha256"]):
        errors.append(f"{manifest_path}: {label}.sha256 invalid")
    if isinstance(asset["size_bytes"], bool) or not isinstance(asset["size_bytes"], int) or asset["size_bytes"] < 0:
        errors.append(f"{manifest_path}: {label}.size_bytes must be an integer >= 0")
    if asset["storage"] == "git":
        if not target.is_file():
            errors.append(f"{manifest_path}: {label} missing Git-backed file '{asset['path']}'")
        elif HEX64_RE.fullmatch(str(asset["sha256"])) and sha256_file(target) != asset["sha256"]:
            errors.append(f"{manifest_path}: {label} sha256 mismatch")
        if target.is_file() and isinstance(asset["size_bytes"], int) and not isinstance(asset["size_bytes"], bool):
            if target.stat().st_size != asset["size_bytes"]:
                errors.append(f"{manifest_path}: {label} size_bytes mismatch")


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
    if not isinstance(data["job_id"], str) or not ID_RE.fullmatch(data["job_id"]):
        errors.append(f"{manifest_path}: invalid job_id")
    if not isinstance(data["package_ref"], str) or not data["package_ref"].strip():
        errors.append(f"{manifest_path}: package_ref must be non-empty")
    if data["status"] not in VALID_STATUS:
        errors.append(f"{manifest_path}: invalid status")
    if isinstance(data["retry_count"], bool) or not isinstance(data["retry_count"], int) or data["retry_count"] < 0:
        errors.append(f"{manifest_path}: retry_count must be an integer >= 0")
    if isinstance(data["max_retries"], bool) or not isinstance(data["max_retries"], int) or data["max_retries"] < 0:
        errors.append(f"{manifest_path}: max_retries must be an integer >= 0")
    if isinstance(data["retry_count"], int) and isinstance(data["max_retries"], int):
        if data["retry_count"] > data["max_retries"]:
            errors.append(f"{manifest_path}: retry_count exceeds max_retries")
    if not valid_datetime(data["generated_at"]):
        errors.append(f"{manifest_path}: generated_at must be an ISO-8601 date-time with timezone")
    if not isinstance(data["source_commit"], str) or not HEX40_RE.fullmatch(data["source_commit"]):
        errors.append(f"{manifest_path}: invalid source_commit")

    if check_keys("provider", data["provider"], PROVIDER_KEYS, manifest_path, errors):
        for key in PROVIDER_KEYS:
            if not isinstance(data["provider"][key], str) or not data["provider"][key].strip():
                errors.append(f"{manifest_path}: provider.{key} must be a non-empty string")

    for label in ASSET_KEYS:
        check_asset(label, data[label], repo_root, manifest_path, errors)

    output = data["output_audio"]
    if isinstance(output, dict):
        if output.get("format") not in VALID_FORMATS:
            errors.append(f"{manifest_path}: unsupported output_audio.format")
        rate = output.get("sample_rate_hz")
        if isinstance(rate, bool) or not isinstance(rate, int) or rate < 8000:
            errors.append(f"{manifest_path}: output_audio.sample_rate_hz must be an integer >= 8000")
        duration = output.get("duration_sec")
        if isinstance(duration, bool) or not isinstance(duration, (int, float)) or duration < 0:
            errors.append(f"{manifest_path}: output_audio.duration_sec must be a number >= 0")

    if check_keys("usage", data["usage"], USAGE_KEYS, manifest_path, errors):
        usage = data["usage"]
        chars, cost = usage["characters_processed"], usage["cost_usd"]
        if isinstance(chars, bool) or not isinstance(chars, int) or chars < 0:
            errors.append(f"{manifest_path}: usage.characters_processed must be an integer >= 0")
        if isinstance(cost, bool) or not isinstance(cost, (int, float)) or cost < 0:
            errors.append(f"{manifest_path}: usage.cost_usd must be a number >= 0")
        if usage["currency"] != "USD":
            errors.append(f"{manifest_path}: usage.currency must be USD")

    if check_keys("release_approval", data["release_approval"], APPROVAL_KEYS, manifest_path, errors):
        approval = data["release_approval"]
        if not isinstance(approval["approved"], bool):
            errors.append(f"{manifest_path}: release_approval.approved must be boolean")
        if approval["approved_by"] is not None and not isinstance(approval["approved_by"], str):
            errors.append(f"{manifest_path}: release_approval.approved_by must be string or null")
        if approval["approved_at"] is not None and not valid_datetime(approval["approved_at"]):
            errors.append(f"{manifest_path}: release_approval.approved_at must be timezone-aware date-time or null")
        if data["status"] in {"approved", "released"}:
            if approval["approved"] is not True or not approval["approved_by"] or not valid_datetime(approval["approved_at"]):
                errors.append(f"{manifest_path}: approved/released status requires complete human approval evidence")
        if approval["approved"] is False and (approval["approved_by"] is not None or approval["approved_at"] is not None):
            errors.append(f"{manifest_path}: unapproved manifest must not carry approval identity/time")
    return errors


def main():
    repo_root = Path(__file__).resolve().parents[2]
    manifests = sorted((repo_root / "voice-ingestion" / "manifests").glob("*.manifest.json"))
    if not manifests:
        print("No *.manifest.json files found under voice-ingestion/manifests.", file=sys.stderr)
        return 1
    errors = [error for path in manifests for error in validate_manifest(path, repo_root)]
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Validated {len(manifests)} voice ingestion manifest(s) successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
