#!/usr/bin/env python3
"""Validate permanent per-lesson GitHub production shells.

A shell may be a source-intake record with virtual station homes. A station
folder is required only after that station has begun work.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIDEO_ROOT = ROOT / "studio" / "videos"
REQUIRED = ("video_id", "product", "subject", "grade", "lesson_id",
            "source", "version", "state", "stations", "commercial_release")
STATES = {"INTAKE", "ASSEMBLY", "REVIEW", "STUDIO_READY", "RECORDING", "EDITING",
          "THUMBNAIL", "CAPTIONING", "MEDIA_QA", "RELEASE_READY", "RELEASED",
          "BLOCKED", "SOURCE_INTAKE", "BLOCKED_SOURCE_REVIEW", "BLOCKED_SOURCE_ANCHORS"}
STATIONS = ("script", "storyboard", "recording", "thumbnail", "edit", "captions", "qa", "release")
NOT_STARTED = {"NOT_STARTED", "NOT_REQUIRED", "HELD"}


def station_state(entry):
    return entry.get("state", "NOT_STARTED") if isinstance(entry, dict) else entry


def validate(path: Path):
    errors = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path}: cannot parse video.json: {exc}"]
    for key in REQUIRED:
        if key not in data:
            errors.append(f"{path}: missing {key}")
    if errors:
        return errors
    if data["state"] not in STATES:
        errors.append(f"{path}: invalid state {data['state']}")
    if not data["video_id"]:
        errors.append(f"{path}: video_id must not be empty")
    if not (data.get("title") or data.get("lesson_title")):
        errors.append(f"{path}: title or lesson_title is required")
    if not isinstance(data["stations"], dict):
        errors.append(f"{path}: stations must be an object")
        return errors
    for station in STATIONS:
        if station not in data["stations"]:
            errors.append(f"{path}: missing station record {station}")
            continue
        status = station_state(data["stations"][station])
        if status not in NOT_STARTED and not (path.parent / station).is_dir():
            errors.append(f"{path}: active station directory missing: {station}")
    thumb = path.parent / "thumbnail" / "job.json"
    thumb_status = station_state(data["stations"].get("thumbnail"))
    if thumb.is_file():
        try:
            job = json.loads(thumb.read_text(encoding="utf-8"))
            linked_id = job.get("video_id") or job.get("video_packet_id")
            if linked_id != data["video_id"] and linked_id != data["video_id"].replace("AE-ENG-Y01-", "AE-ENG-Y1-"):
                errors.append(f"{thumb}: video_id does not match parent shell")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{thumb}: cannot parse thumbnail job: {exc}")
    elif thumb_status not in NOT_STARTED:
        errors.append(f"{path}: thumbnail station is active but job.json is missing")
    source = data["source"]
    if not isinstance(source, dict):
        errors.append(f"{path}: source must be an object")
    else:
        pinned_file = bool(source.get("path") and source.get("sha256"))
        pinned_registry = bool(source.get("registry") and source.get("occurrence_keys") and source.get("source_paths"))
        legacy_pin = bool(source.get("commit") and source.get("lesson_packet"))
        if not (pinned_file or pinned_registry or legacy_pin):
            errors.append(f"{path}: source must pin a source file/hash, lesson registry/group, or legacy commit/packet")
    if data.get("commercial_release") == "RELEASED" and data["state"] != "RELEASED":
        errors.append(f"{path}: commercial release status conflicts with lifecycle state")
    return errors


def main():
    shells = sorted(VIDEO_ROOT.glob("*/video.json"))
    errors = [e for shell in shells for e in validate(shell)]
    if not shells:
        errors.append("No per-video production shells found.")
    print(json.dumps({"valid": not errors, "video_shell_count": len(shells), "errors": errors}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
