#!/usr/bin/env python3
"""Bounded source miner used by Atomic Estate's YouTube Production Studio."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

HERE = Path(__file__).resolve().parent
REGISTRY = HERE / "source-registry.json"
USER_AGENT = "AtomicEstateYouTubeStudioSubstrateMiner/1.0 (+https://github.com/mikehosley/atomic-estate)"
TIMEOUT_SECONDS = 25
MAX_TEXT_BYTES = 25_000_000
PAUSE_SECONDS = 1.0
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json,text/plain;q=0.9,*/*;q=0.5"})


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip("-._")[:90] or "untitled"


def get_json(url: str, params: dict | None = None) -> dict:
    response = SESSION.get(url, params=params, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    return response.json()


def discover_gutendex(query: str, limit: int, acquire_text: bool, output: Path) -> list[dict]:
    found: dict[str, dict] = {}
    # Search title/author fields and subject/topic fields as separate catalog passes.
    for search_field in ("search", "topic"):
        url = "https://gutendex.com/books/"
        params = {search_field: query, "copyright": "false", "page": 1}
        while url and len(found) < limit:
            page = get_json(url, params=params)
            params = None
            for book in page.get("results", []):
                book_id = str(book.get("id") or "")
                if not book_id or book_id in found:
                    continue
                formats = book.get("formats") or {}
                text_url = next(
                    (value for key, value in formats.items()
                     if key.startswith("text/plain") and isinstance(value, str)),
                    None,
                )
                record = {
                    "asset_type": "source_text_candidate",
                    "source_id": "gutendex-pg",
                    "source_record_id": book_id,
                    "title": book.get("title"),
                    "authors": book.get("authors", []),
                    "subjects": book.get("subjects", []),
                    "bookshelves": book.get("bookshelves", []),
                    "languages": book.get("languages", []),
                    "download_count": book.get("download_count"),
                    "catalog_url": f"https://www.gutenberg.org/ebooks/{book_id}",
                    "text_format_available": bool(text_url),
                    "catalog_copyright_flag": book.get("copyright"),
                    "rights_status": "US_PUBLIC_DOMAIN_CANDIDATE" if book.get("copyright") is False else "NOT_CLEARED",
                    "rights_jurisdiction": "US_ONLY_CANDIDATE",
                    "reuse_status": "HOLD_FOR_HUMAN_RIGHTS_REVIEW",
                    "content_acquired": False,
                    "query": query,
                    "discovered_at": datetime.now(timezone.utc).isoformat(),
                    "studio_use": "RESEARCH_REFERENCE_PENDING_CLEARANCE",
                }
                if acquire_text and book.get("copyright") is False and text_url:
                    parsed = urlparse(text_url)
                    host = (parsed.hostname or "").lower()
                    allowed_host = host in {"gutenberg.org", "www.gutenberg.org", "aleph.gutenberg.org"}
                    if parsed.scheme != "https" or not allowed_host:
                        record["acquisition_error"] = "Text URL did not match the HTTPS Project Gutenberg host allowlist."
                    else:
                        try:
                            response = SESSION.get(text_url, timeout=TIMEOUT_SECONDS)
                            response.raise_for_status()
                            body = response.content
                            if len(body) > MAX_TEXT_BYTES:
                                raise ValueError(f"Text exceeds {MAX_TEXT_BYTES} byte safety limit")
                            target = output / "quarantine" / f"pg-{book_id}-{slug(book.get('title') or 'book')}.txt"
                            target.parent.mkdir(parents=True, exist_ok=True)
                            target.write_bytes(body)
                            record.update({
                                "content_acquired": True,
                                "content_path": str(target.relative_to(output)),
                                "content_sha256": sha256(body),
                                "content_bytes": len(body),
                                "source_branding_present": b"Project Gutenberg" in body[:15000],
                                "rights_status": "QUARANTINED_US_PD_CANDIDATE",
                                "acquisition_note": "Fetched from the allowlisted catalog format URL based on copyright=false. This is US-only candidate evidence, not global clearance. Human review of work, edition, headers, terms and jurisdiction is mandatory.",
                            })
                        except Exception as exc:
                            record["acquisition_error"] = str(exc)[:500]
                found[book_id] = record
                if len(found) >= limit:
                    break
            url = page.get("next")
            time.sleep(PAUSE_SECONDS)
    return list(found.values())


def discover_mediawiki(source: dict, query: str, limit: int) -> list[dict]:
    payload = get_json(source["api_url"], {
        "action": "query",
        "format": "json",
        "list": "search",
        "srsearch": query,
        "srlimit": min(limit, 50),
        "srprop": "snippet|timestamp",
    })
    records = []
    for hit in payload.get("query", {}).get("search", []):
        title = hit.get("title", "")
        records.append({
            "asset_type": "source_discovery_candidate",
            "source_id": source["source_id"],
            "source_record_id": str(hit.get("pageid")),
            "title": title,
            "snippet": re.sub(r"<[^>]+>", "", hit.get("snippet", "")),
            "source_url": source["article_base"] + title.replace(" ", "_"),
            "source_timestamp": hit.get("timestamp"),
            "rights_status": "WORK_AND_TRANSCRIPTION_REVIEW_REQUIRED",
            "reuse_status": "DISCOVERY_ONLY",
            "content_acquired": False,
            "query": query,
            "discovered_at": datetime.now(timezone.utc).isoformat(),
            "studio_use": "DISCOVERY_ONLY_PENDING_SEPARATE_RIGHTS_CHECK",
        })
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", action="append", required=True, help="Studio research topic; repeatable")
    parser.add_argument("--source", action="append", help="Source ID; default all enabled registry sources")
    parser.add_argument("--limit", type=int, default=15, help="Maximum results per source and query (1-50)")
    parser.add_argument("--acquire-text", action="store_true", help="Fetch eligible Gutendex plain text into quarantine")
    parser.add_argument("--out", default="studio-substrate-miner-output", help="Batch output directory")
    args = parser.parse_args()
    if not 1 <= args.limit <= 50:
        parser.error("--limit must be between 1 and 50")

    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    enabled = [item for item in registry["sources"] if item.get("enabled", True)]
    source_map = {item["source_id"]: item for item in enabled}
    selected = args.source or list(source_map)
    unknown = sorted(set(selected) - set(source_map))
    if unknown:
        parser.error("Unknown or disabled source ID(s): " + ", ".join(unknown))

    output = Path(args.out)
    output.mkdir(parents=True, exist_ok=True)
    candidates, errors = [], []
    for source_id in selected:
        source = source_map[source_id]
        for query in args.query:
            try:
                if source["adapter"] == "gutendex":
                    batch = discover_gutendex(query, args.limit, args.acquire_text, output)
                elif source["adapter"] == "mediawiki":
                    batch = discover_mediawiki(source, query, args.limit)
                else:
                    raise ValueError("No adapter implemented for " + source["adapter"])
                candidates.extend(batch)
            except Exception as exc:
                errors.append({"source_id": source_id, "query": query, "error": str(exc)[:500]})
            time.sleep(PAUSE_SECONDS)

    unique = {}
    for item in candidates:
        unique[(item["source_id"], item["source_record_id"])] = item
    ordered = sorted(unique.values(), key=lambda item: (item["source_id"], item["source_record_id"]))
    records_bytes = "".join(
        json.dumps(item, ensure_ascii=False, sort_keys=True) + "\n" for item in ordered
    ).encode("utf-8")
    records_path = output / "candidate-records.jsonl"
    records_path.write_bytes(records_bytes)

    acquired_files = []
    quarantine = output / "quarantine"
    if quarantine.exists():
        for file in sorted(quarantine.rglob("*")):
            if file.is_file():
                content = file.read_bytes()
                acquired_files.append({
                    "path": str(file.relative_to(output)),
                    "sha256": sha256(content),
                    "bytes": len(content),
                    "rights_status": "QUARANTINED_US_PD_CANDIDATE",
                })

    manifest = {
        "manifest_version": "AE-YT-STUDIO-SUBSTRATE-MINER-1.0",
        "asset_id": "youtube-studio.substrate-miner",
        "asset_version": "1.0.0",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "queries": args.query,
        "sources": selected,
        "candidate_count": len(ordered),
        "error_count": len(errors),
        "candidate_file": records_path.name,
        "candidate_sha256": sha256(records_bytes),
        "acquired_source_files": acquired_files,
        "automatic_substrate_admission": False,
        "automatic_script_or_video_generation": False,
        "rights_review_required": True,
    }
    (output / "acquisition-manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (output / "acquisition-errors.json").write_text(
        json.dumps(errors, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "candidate_count": len(ordered),
        "acquired_text_count": len(acquired_files),
        "error_count": len(errors),
        "manifest": str(output / "acquisition-manifest.json"),
    }, indent=2))
    return 0 if ordered else 1


if __name__ == "__main__":
    raise SystemExit(main())
