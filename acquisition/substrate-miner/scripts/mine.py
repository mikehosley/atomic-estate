#!/usr/bin/env python3
"""Atomic Estate Substrate Miner: allowlisted discovery and rights-gated text acquisition."""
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

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "sources" / "source-registry.json"
USER_AGENT = "AtomicEstateSubstrateMiner/0.1 (+https://github.com/mikehosley/atomic-estate; responsible educational research)"
TIMEOUT = 30
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json,text/plain;q=0.9,*/*;q=0.5"})

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def safe_name(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip("-._")
    return value[:100] or "untitled"

def get_json(url: str, params: dict | None = None) -> dict:
    response = SESSION.get(url, params=params, timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()

def gutendex_search(query: str, limit: int, acquire: bool, out: Path) -> list[dict]:
    results, seen = [], set()
    # Search titles/authors and subject/bookshelf topics separately, then union.
    for mode in ("search", "topic"):
        url = "https://gutendex.com/books/"
        params = {mode: query, "copyright": "false", "page": 1}
        while url and len(results) < limit:
            payload = get_json(url, params=params)
            params = None
            for book in payload.get("results", []):
                book_id = book.get("id")
                if book_id in seen:
                    continue
                seen.add(book_id)
                formats = book.get("formats") or {}
                text_url = next((v for k, v in formats.items() if k.startswith("text/plain") and isinstance(v, str)), None)
                record = {
                    "source_id": "gutendex-public-domain-us",
                    "source_platform": "Project Gutenberg catalog via Gutendex",
                    "source_record_id": str(book_id),
                    "title": book.get("title"),
                    "authors": book.get("authors", []),
                    "subjects": book.get("subjects", []),
                    "bookshelves": book.get("bookshelves", []),
                    "languages": book.get("languages", []),
                    "download_count": book.get("download_count"),
                    "catalog_url": f"https://www.gutenberg.org/ebooks/{book_id}",
                    "text_url": text_url,
                    "copyright": book.get("copyright"),
                    "rights_declaration": "PUBLIC_DOMAIN_US" if book.get("copyright") is False else "NOT_CLEARED",
                    "jurisdiction": "US",
                    "acquired_at": datetime.now(timezone.utc).isoformat(),
                    "content_acquired": False,
                    "rights_status": "CANDIDATE_PD_US" if book.get("copyright") is False else "QUARANTINE",
                    "use_policy": "NO_PUBLICATION_PENDING_JURISDICTION_AND_SOURCE_REVIEW"
                }
                if acquire and book.get("copyright") is False and text_url:
                    host = urlparse(text_url).hostname or ""
                    if urlparse(text_url).scheme == "https" and (host == "gutenberg.org" or host.endswith(".gutenberg.org")):
                        try:
                            response = SESSION.get(text_url, timeout=TIMEOUT)
                            response.raise_for_status()
                            body = response.content
                            if len(body) > 30_000_000:
                                raise ValueError("Text exceeds 30 MB safety limit")
                            name = f"gutendex-{book_id}-{safe_name(book.get('title') or 'book')}.txt"
                            target = out / "quarantine" / name
                            target.parent.mkdir(parents=True, exist_ok=True)
                            target.write_bytes(body)
                            record.update({
                                "content_acquired": True,
                                "content_path": str(target.relative_to(out)),
                                "content_sha256": sha256(body),
                                "content_bytes": len(body),
                                "source_branding_present": b"Project Gutenberg" in body[:12000],
                                "rights_status": "QUARANTINE_PD_US_CANDIDATE",
                                "acquisition_note": "Downloaded based on catalog copyright=false. Source header/trademark material is retained only in quarantine and must be handled separately; human review required before reuse or publication."
                            })
                        except Exception as exc:
                            record["acquisition_error"] = str(exc)[:400]
                results.append(record)
                if len(results) >= limit:
                    break
            url = payload.get("next")
            time.sleep(1.0)
    return results

def mediawiki_discover(source: dict, query: str, limit: int) -> list[dict]:
    payload = get_json(source["base_url"], {
        "action": "query", "format": "json", "list": "search",
        "srsearch": query, "srlimit": min(limit, 50),
        "srprop": "snippet|titlesnippet|timestamp"
    })
    records = []
    for item in payload.get("query", {}).get("search", []):
        records.append({
            "source_id": source["source_id"],
            "source_platform": source["name"],
            "source_record_id": str(item.get("pageid")),
            "title": item.get("title"),
            "snippet": re.sub(r"<[^>]+>", "", item.get("snippet", "")),
            "source_url": source["base_url"].replace("/w/api.php", "/wiki/") + item.get("title", "").replace(" ", "_"),
            "source_timestamp": item.get("timestamp"),
            "rights_status": "QUARANTINE_REVIEW_REQUIRED",
            "content_acquired": False,
            "use_policy": "DISCOVERY_ONLY_UNTIL_WORK_AND_TRANSCRIPTION_RIGHTS_VERIFIED"
        })
    return records

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", action="append", required=True, help="Subject/search phrase; repeatable")
    parser.add_argument("--source", action="append", choices=["gutendex-public-domain-us", "en-wikisource-discovery", "ar-wikisource-discovery", "wikibooks-discovery"], help="Source IDs; default all registry sources")
    parser.add_argument("--limit", type=int, default=20, help="Maximum records per query per source (1-50)")
    parser.add_argument("--acquire-text", action="store_true", help="Acquire eligible Gutendex plain text into quarantine; never auto-admit")
    parser.add_argument("--out", default="substrate-miner-output")
    args = parser.parse_args()
    if not 1 <= args.limit <= 50:
        parser.error("--limit must be 1-50")
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    selected = args.source or [s["source_id"] for s in registry["sources"]]
    sources = {s["source_id"]: s for s in registry["sources"]}
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    records, errors = [], []
    for source_id in selected:
        source = sources[source_id]
        for query in args.query:
            try:
                if source["adapter"] == "gutendex":
                    batch = gutendex_search(query, args.limit, args.acquire_text, out)
                else:
                    batch = mediawiki_discover(source, query, args.limit)
                for record in batch:
                    record["query"] = query
                records.extend(batch)
            except Exception as exc:
                errors.append({"source_id": source_id, "query": query, "error": str(exc)[:500]})
            time.sleep(1.0)
    # Deduplicate by source + source record ID; retain distinct source editions.
    unique = {}
    for record in records:
        unique[(record["source_id"], record["source_record_id"])] = record
    ordered = sorted(unique.values(), key=lambda x: (x["source_id"], x["source_record_id"]))
    payload = "".join(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n" for x in ordered).encode()
    (out / "candidate-records.jsonl").write_bytes(payload)
    manifest = {
        "manifest_version": "AE-SUBSTRATE-MINER-1.0",
        "acquired_at": datetime.now(timezone.utc).isoformat(),
        "queries": args.query,
        "sources": selected,
        "record_count": len(ordered),
        "error_count": len(errors),
        "candidate_records_sha256": sha256(payload),
        "candidate_records_file": "candidate-records.jsonl",
        "full_text_policy": "gutendex copyright=false only; stored in quarantine; human clearance required",
        "automatic_substrate_admission": False
    }
    (out / "acquisition-manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "acquisition-errors.json").write_text(json.dumps(errors, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"records": len(ordered), "errors": len(errors), "manifest": str(out / "acquisition-manifest.json")}, indent=2))
    return 0 if ordered else 1

if __name__ == "__main__":
    raise SystemExit(main())
