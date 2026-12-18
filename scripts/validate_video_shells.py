#!/usr/bin/env python3
"""Validate persistent per-video GitHub production shells."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIDEO_ROOT = ROOT / "studio" / "videos"
REQUIRED = ("video_id", "title", "product", "subject", "grade", "lesson_id", "source",
            "batch_id", "version", "state", "stations", "media_storage", "blockers")
STATES = {"INTAKE", "ASSEMBLY", "REVIEW", "STUDIO_READY", "RECORDING", "EDITING",
          "THUMBNAIL", "CAPTIONING", "MEDIA_QA", "RELEASE_READY", "RELEASED", "BLOCKED"}
STATION_PATHS = ("script", "storyboard", "recording", "thumbnail", "edit", "captions", "qa", "release")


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
    for station in STATION_PATHS:
        if station not in data["stations"]:
            errors.append(f"{path}: missing station record {station}")
        elif not (path.parent / station).is_dir():
            errors.append(f"{path}: station directory missing: {station}")
    thumb = path.parent / "thumbnail" / "job.json"
    if thumb.is_file():
        try:
            job = json.loads(thumb.read_text(encoding="utf-8"))
            if job.get("video_id") != data["video_id"]:
                errors.append(f"{thumb}: video_id does not match parent shell")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{thumb}: cannot parse thumbnail job: {exc}")
    elif data["stations"].get("thumbnail", {}).get("state") not in {"NOT_STARTED", "NOT_REQUIRED"}:
        errors.append(f"{path}: thumbnail station has no job.json")
    source = data["source"]
    if not isinstance(source, dict) or not source.get("commit") or not source.get("lesson_packet"):
        errors.append(f"{path}: source must pin commit and lesson_packet")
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
