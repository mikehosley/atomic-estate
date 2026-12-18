#!/usr/bin/env python3
"""Deterministic FFmpeg renderer for Atomic Estate production shells.

A render is permitted only when edit-plan.json declares status=ready and every
referenced media asset exists inside the video shell. This module never invents
missing scenes, narration, captions, or rights clearance.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "studio/videos/registry.json"
VIDEO_SIZE = (1920, 1080)
FPS = 30


class RenderError(RuntimeError):
    pass


def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, check=False, text=True, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode:
        raise RenderError(f"Command failed ({p.returncode}): {' '.join(cmd)}\n{p.stderr[-4000:]}")
    return p.stdout


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise RenderError(f"Cannot read JSON {path}: {exc}") from exc


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def safe_asset(shell: Path, value: str | None, label: str, required: bool = True) -> Path | None:
    if not value:
        if required:
            raise RenderError(f"{label} is required")
        return None
    p = (shell / value).resolve()
    if shell.resolve() not in p.parents:
        raise RenderError(f"{label} must remain inside the video shell: {value}")
    if not p.is_file():
        raise RenderError(f"{label} does not exist: {value}")
    return p


def get_shell(video_id: str) -> tuple[Path, dict]:
    registry = load_json(REGISTRY)
    matches = [v for v in registry.get("videos", []) if v.get("video_id") == video_id]
    if len(matches) != 1:
        raise RenderError(f"{video_id}: expected exactly one registry entry")
    shell = (ROOT / matches[0]["shell_path"]).resolve()
    if ROOT.resolve() not in shell.parents:
        raise RenderError("Shell path escapes repository")
    record = load_json(shell / "video.json")
    if record.get("video_id") != video_id:
        raise RenderError("video.json identity mismatch")
    return shell, record


def probe(path: Path) -> dict:
    raw = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate",
               "-of", "json", str(path)])
    data = json.loads(raw)
    duration = float(data.get("format", {}).get("duration", 0))
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if duration <= 0 or not video:
        raise RenderError("Rendered file has no positive duration or video stream")
    if not audio:
        raise RenderError("Rendered file has no audio stream")
    if video.get("width") != VIDEO_SIZE[0] or video.get("height") != VIDEO_SIZE[1]:
        raise RenderError("Rendered dimensions do not match 1920x1080")
    return {"duration_seconds": round(duration, 3), "bytes": int(data["format"].get("size", 0)),
            "video_codec": video.get("codec_name"), "audio_codec": audio.get("codec_name"),
            "width": video.get("width"), "height": video.get("height")}


def render_plan(shell: Path, edit: dict, output: Path) -> dict:
    if edit.get("status") != "ready":
        raise RenderError("edit-plan.json must have status=ready; no production render started")
    scenes = edit.get("timeline")
    if not isinstance(scenes, list) or not scenes:
        raise RenderError("edit-plan.json timeline must contain at least one scene")
    if shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None:
        raise RenderError("ffmpeg and ffprobe must be installed on the runner")

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ae-render-") as tmp:
        work = Path(tmp)
        segment_files = []
        total = 0.0
        for i, scene in enumerate(scenes, 1):
            visual = safe_asset(shell, scene.get("visual"), f"scene {i} visual")
            duration = float(scene.get("duration_seconds", 0))
            if not math.isfinite(duration) or duration <= 0 or duration > 900:
                raise RenderError(f"scene {i}: duration_seconds must be >0 and <=900")
            total += duration
            segment = work / f"scene-{i:04d}.mp4"
            # Images are looped; videos are normalized and trimmed to the declared scene duration.
            ext = visual.suffix.lower()
            if ext in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}:
                cmd = ["ffmpeg", "-y", "-loop", "1", "-framerate", str(FPS), "-i", str(visual),
                       "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                       "-t", str(duration), "-vf",
                       "scale=1920:1080:force_original_aspect_ratio=decrease,"
                       "pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                       "-shortest", str(segment)]
            else:
                cmd = ["ffmpeg", "-y", "-i", str(visual), "-f", "lavfi", "-i",
                       "anullsrc=channel_layout=stereo:sample_rate=48000", "-t", str(duration),
                       "-map", "0:v:0", "-map", "1:a:0", "-vf",
                       "scale=1920:1080:force_original_aspect_ratio=decrease,"
                       "pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                       "-shortest", str(segment)]
            run(cmd)
            segment_files.append(segment)

        concat_list = work / "concat.txt"
        concat_list.write_text("".join(f"file '{p.as_posix()}'\n" for p in segment_files), encoding="utf-8")
        silent_video = work / "picture.mp4"
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
             "-c", "copy", str(silent_video)])

        voice = safe_asset(shell, edit.get("narration_audio"), "narration_audio", required=False)
        bed = safe_asset(shell, edit.get("background_audio"), "background_audio", required=False)
        captions = safe_asset(shell, edit.get("captions"), "captions", required=False)
        inputs = ["-i", str(silent_video)]
        filters = []
        maps = ["-map", "0:v:0"]
        audio_labels = []
        if voice:
            inputs += ["-i", str(voice)]
            filters.append("[1:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad,atrim=0:"
                           + str(total) + "[voice]")
            audio_labels.append("[voice]")
        if bed:
            bed_index = 2 if voice else 1
            inputs += ["-stream_loop", "-1", "-i", str(bed)]
            filters.append(f"[{bed_index}:a]volume={float(edit.get('background_audio_volume', 0.12))},"
                           f"aresample=48000,atrim=0:{total}[bed]")
            audio_labels.append("[bed]")
        if audio_labels:
            if len(audio_labels) == 1:
                filters.append(audio_labels[0] + "anull[aout]")
            else:
                filters.append("".join(audio_labels) + f"amix=inputs={len(audio_labels)}:duration=longest:normalize=0,"
                               f"alimiter=limit=0.95[aout]")
            maps += ["-map", "[aout]"]
        else:
            raise RenderError("At least one narration_audio or background_audio track is required")
        cmd = ["ffmpeg", "-y", *inputs]
        if filters:
            cmd += ["-filter_complex", ";".join(filters)]
        cmd += [*maps, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                "-t", str(total)]
        if captions:
            # Soft-burned captions are intentionally avoided; MP4 receives selectable mov_text subtitles.
            cmd += ["-i", str(captions), "-c:s", "mov_text", "-map", "0:v:0"]
            # Rebuild mapping to avoid relying on input index assumptions.
            cmd = ["ffmpeg", "-y", *inputs]
            if filters:
                cmd += ["-filter_complex", ";".join(filters)]
            cmd += ["-map", "0:v:0"]
            if audio_labels:
                cmd += ["-map", "[aout]"]
            cmd += ["-i", str(captions), "-map", f"{len(inputs)//2}:s:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-c:s", "mov_text", "-t", str(total)]
        cmd += ["-movflags", "+faststart", str(output)]
        run(cmd)

    report = probe(output)
    if report["duration_seconds"] > total + 1.0:
        raise RenderError("Output exceeds declared timeline duration")
    report.update({"output": str(output.relative_to(ROOT)) if ROOT in output.parents else output.name,
                   "sha256": sha256(output), "scene_count": len(scenes),
                   "timeline_duration_seconds": round(total, 3), "render_status": "rendered"})
    return report


def smoke_test(output: Path):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RenderError("ffmpeg and ffprobe are required")
    with tempfile.TemporaryDirectory(prefix="ae-render-smoke-") as tmp:
        d = Path(tmp)
        img = d / "frame.png"
        voice = d / "voice.wav"
        # Generate test media locally; no external assets or services are required.
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", "color=c=0x18324a:s=1920x1080:d=1",
             "-frames:v", "1", str(img)])
        run(["ffmpeg", "-y", "-f", "lavfi", "-i",
             "sine=frequency=440:duration=2:sample_rate=48000", "-c:a", "pcm_s16le", str(voice)])
        shell = d / "shell"
        shell.mkdir()
        (shell / "frame.png").write_bytes(img.read_bytes())
        (shell / "voice.wav").write_bytes(voice.read_bytes())
        edit = {"status": "ready", "timeline": [{"visual": "frame.png", "duration_seconds": 2}],
                "narration_audio": "voice.wav"}
        result = render_plan(shell, edit, output)
        if result["scene_count"] != 1 or result["width"] != 1920:
            raise RenderError("Smoke render acceptance failed")
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    smoke = sub.add_parser("smoke-test")
    smoke.add_argument("--output", default="build/renderer-smoke-test.mp4")
    render = sub.add_parser("render")
    render.add_argument("--video-id", required=True)
    render.add_argument("--output", default=None)
    args = parser.parse_args()
    try:
        if args.command == "smoke-test":
            result = smoke_test((ROOT / args.output).resolve())
        else:
            shell, _ = get_shell(args.video_id)
            edit_path = shell / "edit/edit-plan.json"
            edit = load_json(edit_path)
            out = Path(args.output).resolve() if args.output else (shell / "render/final.mp4")
            result = render_plan(shell, edit, out)
            report_path = shell / "render/render-report.json"
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2))
    except Exception as exc:
        print(f"RENDER ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
