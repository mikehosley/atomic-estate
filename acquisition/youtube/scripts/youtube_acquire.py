#!/usr/bin/env python3
"""Metadata-first YouTube acquisition for Atomic Estate. Never downloads video/audio."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

try:
    import yt_dlp
except ImportError:
    print("Missing dependency: install requirements with python -m pip install -r requirements.txt", file=sys.stderr)
    raise SystemExit(2)

FIELDS = (
    "id", "title", "description", "webpage_url", "original_url", "channel",
    "channel_id", "channel_url", "uploader", "uploader_id", "playlist",
    "playlist_id", "playlist_title", "playlist_index", "duration",
    "view_count", "like_count", "comment_count", "average_rating",
    "categories", "tags", "language", "availability", "live_status",
    "upload_date", "release_date", "timestamp", "was_live", "is_live",
    "subtitles", "automatic_captions", "extractor", "extractor_key",
)

def clean(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean(v) for k, v in value.items() if k not in {"url", "data"}}
    if isinstance(value, list):
        return [clean(v) for v in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def record_for(info: dict[str, Any], query: str, acquired_at: str) -> dict[str, Any]:
    record = {key: clean(info.get(key)) for key in FIELDS if key in info}
    record.update({
        "record_type": "youtube_video_metadata",
        "source_platform": "youtube",
        "acquisition_query": query,
        "acquired_at": acquired_at,
        "rights_status": "UNREVIEWED",
        "use_policy": "DISCOVERY_AND_REFERENCE_ONLY",
        "media_downloaded": False,
        "caption_languages_available": {
            "creator_provided": sorted((info.get("subtitles") or {}).keys()),
            "auto_generated": sorted((info.get("automatic_captions") or {}).keys()),
        },
    })
    return record

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", action="append", default=[], help="YouTube search phrase; repeatable")
    parser.add_argument("--url", action="append", default=[], help="Public video, channel, or playlist URL; repeatable")
    parser.add_argument("--limit", type=int, default=25, help="Maximum videos per query/URL (1-100)")
    parser.add_argument("--out", default="acquisition-output", help="Output directory")
    parser.add_argument("--captions", action="store_true", help="Fetch available English/Arabic subtitle files only; never media")
    args = parser.parse_args()
    if not args.query and not args.url:
        parser.error("provide at least one --query or --url")
    if not 1 <= args.limit <= 100:
        parser.error("--limit must be between 1 and 100")

    out = Path(args.out)
    caption_dir = out / "captions"
    if args.captions:
        caption_dir.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    acquired_at = datetime.now(timezone.utc).isoformat()
    records: dict[str, dict[str, Any]] = {}
    errors: list[dict[str, str]] = []
    sources = [(f"ytsearch{args.limit}:{q}", q) for q in args.query]
    sources += [(u, u) for u in args.url]

    for source, label in sources:
        opts = {
            "quiet": True, "no_warnings": True, "skip_download": True,
            "extract_flat": "in_playlist", "playlistend": args.limit,
            "ignoreerrors": True, "noplaylist": False,
        }
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                result = ydl.extract_info(source, download=False)
            entries = result.get("entries", []) if isinstance(result, dict) else []
            if not entries and isinstance(result, dict):
                entries = [result]
            for entry in entries:
                if not entry:
                    continue
                video_url = entry.get("webpage_url") or entry.get("url")
                if not video_url:
                    continue
                if not str(video_url).startswith("http"):
                    video_url = "https://www.youtube.com/watch?v=" + str(video_url)
                try:
                    detail_opts = {
                        "quiet": True, "no_warnings": True, "skip_download": True,
                        "noplaylist": True, "ignoreerrors": True,
                        "writesubtitles": bool(args.captions),
                        "writeautomaticsub": bool(args.captions),
                        "subtitleslangs": ["en", "ar", "en-US", "ar-*"],
                        "subtitlesformat": "vtt/best",
                        "outtmpl": str(caption_dir / "%(id)s.%(language)s.%(ext)s"),
                    }
                    with yt_dlp.YoutubeDL(detail_opts) as detail_ydl:
                        detail = detail_ydl.extract_info(video_url, download=False)
                        if not detail:
                            continue
                        # Subtitle-only retrieval is a separate explicit opt-in. skip_download prevents media retrieval.
                        if args.captions:
                            detail_ydl.download([video_url])
                    video_id = str(detail.get("id") or video_url)
                    records[video_id] = record_for(detail, label, acquired_at)
                except Exception as exc:
                    errors.append({"source": label, "url": str(video_url), "error": str(exc)[:500]})
        except Exception as exc:
            errors.append({"source": label, "error": str(exc)[:500]})

    jsonl = "".join(json.dumps(records[k], ensure_ascii=False, sort_keys=True) + "\n" for k in sorted(records))
    raw = jsonl.encode("utf-8")
    data_path = out / "youtube-records.jsonl"
    data_path.write_bytes(raw)
    caption_manifest = []
    if args.captions:
        for path in sorted(caption_dir.glob("*")):
            if path.is_file():
                payload = path.read_bytes()
                caption_manifest.append({
                    "path": str(path.relative_to(out)),
                    "sha256": sha256_bytes(payload),
                    "bytes": len(payload),
                    "rights_status": "UNREVIEWED",
                    "use_policy": "DISCOVERY_AND_REFERENCE_ONLY",
                })
    manifest = {
        "manifest_version": "AE-YT-ACQ-1.0",
        "acquired_at": acquired_at,
        "tool": "atomic-estate-youtube-acquirer",
        "tool_version": "0.1.0",
        "inputs": {"queries": args.query, "urls": args.url, "limit_per_input": args.limit, "captions_requested": args.captions},
        "record_count": len(records),
        "error_count": len(errors),
        "records_file": data_path.name,
        "records_sha256": sha256_bytes(raw),
        "caption_files": caption_manifest,
        "media_downloaded": False,
        "rights_review_required": True,
    }
    (out / "acquisition-manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "acquisition-errors.json").write_text(json.dumps(errors, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"records": len(records), "errors": len(errors), "manifest": str(out / "acquisition-manifest.json")}, indent=2))
    return 0 if records else 1

if __name__ == "__main__":
    raise SystemExit(main())
