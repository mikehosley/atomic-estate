#!/usr/bin/env python3
"""Validate English studio packets and optionally write a recording slate.

This validator enforces packet structure and source-file presence. It does not
grant rights, approve instructional content, or certify a commercial release.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PACKET_ROOT = ROOT / "studio" / "english" / "packets"
REQUIRED_FIELDS = (
    "packet_id", "product", "subject", "grade", "lesson_id", "lesson_title",
    "atom_ids", "source_paths", "script_path", "scene_count", "scenes",
    "recording_scope", "studio_status", "commercial_release_status",
    "media_policy", "gates", "recording_handoff", "version",
)
ALLOWED_STUDIO_STATUSES = {"STUDIO_READY"}
ALLOWED_SCOPES = {"INTERNAL_PILOT_ONLY", "APPROVED_PRODUCTION"}
BLOCKING_GATE_VALUES = {"BLOCKED", "MISSING", "FAILED", "UNRESOLVED"}


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("packet root must be a JSON object")
    return value


def validate_packet(root: Path, manifest_path: Path) -> list[str]:
    errors: list[str] = []
    try:
        packet = _load_json(manifest_path)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return [f"{manifest_path}: cannot read packet JSON: {exc}"]

    for field in REQUIRED_FIELDS:
        if field not in packet:
            errors.append(f"{manifest_path}: missing required field: {field}")

    if errors:
        return errors

    if packet["studio_status"] not in ALLOWED_STUDIO_STATUSES:
        errors.append(f"{manifest_path}: studio_status is not STUDIO_READY")
    if packet["recording_scope"] not in ALLOWED_SCOPES:
        errors.append(f"{manifest_path}: unsupported recording_scope")
    if packet["commercial_release_status"] == "RELEASED":
        errors.append(f"{manifest_path}: studio packet cannot self-authorize release")

    script_path = root / packet["script_path"]
    if not script_path.is_file():
        errors.append(f"{manifest_path}: missing script file: {packet['script_path']}")

    for source in packet["source_paths"]:
        if not (root / source).is_file():
            errors.append(f"{manifest_path}: missing source file: {source}")

    scenes = packet["scenes"]
    if not isinstance(scenes, list) or not scenes:
        errors.append(f"{manifest_path}: scenes must be a non-empty array")
    else:
        scene_ids = [scene.get("scene_id") for scene in scenes if isinstance(scene, dict)]
        if len(scene_ids) != len(scenes):
            errors.append(f"{manifest_path}: every scene must be an object with scene_id")
        if len(set(scene_ids)) != len(scene_ids):
            errors.append(f"{manifest_path}: scene_id values must be unique")
        if packet["scene_count"] != len(scenes):
            errors.append(f"{manifest_path}: scene_count does not match scenes array")

    if not isinstance(packet["atom_ids"], list) or not packet["atom_ids"]:
        errors.append(f"{manifest_path}: atom_ids must be a non-empty array")
    if not isinstance(packet["gates"], dict) or not packet["gates"]:
        errors.append(f"{manifest_path}: gates must be a non-empty object")
    else:
        for gate, value in packet["gates"].items():
            if isinstance(value, str) and value.upper() in BLOCKING_GATE_VALUES:
                errors.append(f"{manifest_path}: blocking gate {gate}={value}")

    media = packet["media_policy"]
    if packet["recording_scope"] == "INTERNAL_PILOT_ONLY":
        if media.get("third_party_media") != "EXCLUDED":
            errors.append(f"{manifest_path}: internal pilot must explicitly exclude third-party media")
        if media.get("music") != "NONE":
            errors.append(f"{manifest_path}: internal pilot must explicitly set music to NONE")

    return errors


def discover_packets(root: Path) -> list[Path]:
    return sorted((root / "studio" / "english" / "packets").glob("*/packet.json"))


def build_recording_slate(root: Path, packet_paths: list[Path]) -> dict[str, Any]:
    items = []
    for path in packet_paths:
        packet = _load_json(path)
        if packet["studio_status"] == "STUDIO_READY":
            items.append({
                "packet_id": packet["packet_id"],
                "grade": packet["grade"],
                "lesson_id": packet["lesson_id"],
                "lesson_title": packet["lesson_title"],
                "script_path": packet["script_path"],
                "scene_count": packet["scene_count"],
                "recording_scope": packet["recording_scope"],
                "commercial_release_status": packet["commercial_release_status"],
            })
    items.sort(key=lambda item: (item["grade"], item["lesson_id"]))
    return {
        "slate_id": "AE-ENGLISH-STUDIO-BATCH-001",
        "packet_count": len(items),
        "recording_items": items,
        "instruction": "Record only the exact packet versions listed. Complete pre-session performer consent. Commercial release remains separately gated.",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write-slate", type=Path, default=None)
    args = parser.parse_args()

    packet_paths = discover_packets(args.root)
    all_errors: list[str] = []
    for path in packet_paths:
        all_errors.extend(validate_packet(args.root, path))

    if not packet_paths:
        all_errors.append("No English studio packet manifests found.")

    if all_errors:
        print(json.dumps({"valid": False, "packet_count": len(packet_paths), "errors": all_errors}, indent=2))
        return 1

    slate = build_recording_slate(args.root, packet_paths)
    if args.write_slate:
        args.write_slate.parent.mkdir(parents=True, exist_ok=True)
        args.write_slate.write_text(json.dumps(slate, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"valid": True, "packet_count": len(packet_paths), "recording_slate": slate}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
