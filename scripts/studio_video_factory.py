#!/usr/bin/env python3
"""GitHub Actions control-plane helpers for the Atomic Estate video factory.

This script deliberately validates and schedules registered production shells only.
It never claims to render, synthesize, upload, publish, or delete media.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "studio/videos/registry.json"


def load_registry():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    videos = data.get("videos")
    if not isinstance(videos, list):
        raise ValueError("registry.videos must be an array")
    seen = set()
    for video in videos:
        video_id = video.get("video_id")
        if not video_id or video_id in seen:
            raise ValueError(f"missing or duplicate video_id: {video_id!r}")
        seen.add(video_id)
        shell = video.get("shell_path")
        if not shell:
            raise ValueError(f"{video_id}: shell_path is required")
        video["shell_path"] = shell.rstrip("/")
    return data


def build_matrix():
    data = load_registry()
    entries = []
    for video in data["videos"]:
        entries.append({
            "video_id": video["video_id"],
            "shell_path": video["shell_path"],
        })
    return {
        "include": entries,
        "registered_video_count": len(entries),
        "inventory_target_reported": data.get("inventory_target_reported"),
        "inventory_status": data.get("inventory_status", "unknown"),
    }


def validate_shell(video_id: str):
    data = load_registry()
    matches = [v for v in data["videos"] if v["video_id"] == video_id]
    if len(matches) != 1:
        raise ValueError(f"{video_id}: expected exactly one registry entry")
    video = matches[0]
    shell = ROOT / video["shell_path"]
    record = shell / "video.json"
    if not record.is_file():
        raise ValueError(f"{video_id}: missing {record.relative_to(ROOT)}")
    payload = json.loads(record.read_text(encoding="utf-8"))
    if payload.get("video_id") != video_id:
        raise ValueError(f"{video_id}: video.json identity mismatch")
    missing = []
    production = payload.get("production", {})
    for key, relative in production.items():
        if not isinstance(relative, str) or not relative:
            continue
        if not (shell / relative).is_file():
            missing.append(f"{key}:{relative}")
    if missing:
        raise ValueError(f"{video_id}: missing production records: {', '.join(missing)}")
    print(json.dumps({
        "video_id": video_id,
        "shell": video["shell_path"],
        "status": payload.get("status", "unknown"),
        "stages": payload.get("stages", {}),
        "shell_contract": "valid",
        "media_execution": "not_attempted",
        "note": "This control-plane pass validates records only; media engines are separate adapters.",
    }, indent=2))


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("matrix")
    check = sub.add_parser("validate-shell")
    check.add_argument("--video-id", required=True)
    args = parser.parse_args()
    try:
        if args.command == "matrix":
            matrix = build_matrix()
            encoded = json.dumps(matrix, separators=(",", ":"))
            print(encoded)
            output = os.environ.get("GITHUB_OUTPUT")
            if output:
                with open(output, "a", encoding="utf-8") as handle:
                    handle.write(f"matrix={json.dumps({'include': matrix['include']}, separators=(',', ':'))}\\n")
                    handle.write(f"registered_video_count={matrix['registered_video_count']}\\n")
                    handle.write(f"inventory_status={matrix['inventory_status']}\\n")
                    handle.write(f"inventory_target_reported={matrix['inventory_target_reported']}\\n")
        else:
            validate_shell(args.video_id)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
