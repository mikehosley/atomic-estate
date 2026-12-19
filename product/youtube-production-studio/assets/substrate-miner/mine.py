#!/usr/bin/env python3
"""Bounded source miner used by Atomic Estate's YouTube Production Studio."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

from selection import evaluate_candidate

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

MATH_TAG_RULES = {
    "number_and_operations": ("arithmetic", "number", "whole number", "multiplication", "division", "addition", "subtraction", "place value"),
    "fractions_decimals_percentages": ("fraction", "decimal", "percent", "ratio"),
    "algebra": ("algebra", "al-jabr", "equation", "equations", "polynomial", "cubic"),
    "geometry": ("geometry", "euclid", "geometric", "quadrant", "mensuration"),
    "measurement": ("measurement", "measure", "length", "area", "volume"),
    "trigonometry": ("trigonometry", "sine", "cosine", "tangent"),
    "functions_and_graphs": ("function", "graph", "coordinate"),
    "statistics": ("statistics", "mean", "median", "data"),
    "probability": ("probability", "chance"),
    "calculus": ("calculus", "derivative", "integral"),
    "number_theory": ("number theory", "prime", "divisibility"),
    "mathematical_astronomy": ("astronomy", "astrolabe", "quadrant"),
}
MATH_MARKERS = ("mathemat", "math ", "maths", "arithmetic", "algebra", "geometry", "euclid", "calculus", "trigonometry", "number theory", "fractions", "quadrant", "equation")


def apply_domain_tags(record: dict) -> dict:
    """Attach shared, language-neutral subject tags to every mathematics candidate."""
    raw_languages = record.get("languages") or record.get("language") or []
    if isinstance(raw_languages, str):
        raw_languages = [raw_languages]
    subjects = record.get("subjects") or []
    if isinstance(subjects, str):
        subjects = [subjects]
    query = record.get("query") or ""
    searchable = " ".join(str(value) for value in [
        record.get("title") or "", record.get("snippet") or "", query,
        *subjects, *(record.get("bookshelves") or []),
    ]).lower()
    topics = sorted({
        tag for tag, markers in MATH_TAG_RULES.items()
        if any(marker in searchable for marker in markers)
    })
    is_math = bool(topics) or any(marker in searchable for marker in MATH_MARKERS)
    if not is_math:
        return record
    record["tags"] = {
        "domain": ["mathematics"],
        "topics": topics or ["mathematics_unspecified"],
        "source_language": [str(value).lower() for value in raw_languages] or ["unknown"],
        "source_form": [record.get("asset_type") or "catalogue_record"],
        "stage_candidates": [],
        "rights_state": [record.get("rights_status") or "unknown"],
        "acquisition_state": ["acquired_to_quarantine" if record.get("content_acquired") else "discovery_only"],
        "completeness_state": "unknown",
        "evidence_confidence": "automated_metadata_tag; human_review_required",
    }
    record["domain_classification"] = "mathematics"
    record["tagging_policy"] = "AE-MATH-SUBSTRATE-REGISTRY-1.0"
    return record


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
                                "rights_status": "QUARANTINED_REQUIRES_ITEM_LEVEL_REVIEW",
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


def download_asset(url: str, target: Path, allowed_hosts: set[str], max_bytes: int = MAX_TEXT_BYTES * 4) -> dict:
    parsed = urlparse(url)
    if parsed.scheme != "https" or (parsed.hostname or "").lower() not in allowed_hosts:
        raise ValueError("Asset URL failed HTTPS host allowlist")
    response = SESSION.get(url, timeout=TIMEOUT_SECONDS, stream=True)
    response.raise_for_status()
    final = urlparse(response.url)
    if final.scheme != "https" or (final.hostname or "").lower() not in allowed_hosts:
        response.close()
        raise ValueError("Redirect target failed HTTPS host allowlist")
    content_type = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
    if not content_type.startswith("image/"):
        response.close()
        raise ValueError("Only image assets are accepted by the media acquisition path")
    target.parent.mkdir(parents=True, exist_ok=True)
    partial = target.with_suffix(target.suffix + ".part")
    total = 0
    hasher = hashlib.sha256()
    try:
        with partial.open("wb") as stream:
            for chunk in response.iter_content(262144):
                if not chunk:
                    continue
                total += len(chunk)
                if total > max_bytes:
                    raise ValueError(f"Asset exceeds {max_bytes} byte safety limit")
                hasher.update(chunk)
                stream.write(chunk)
        partial.replace(target)
    except Exception:
        partial.unlink(missing_ok=True)
        raise
    finally:
        response.close()
    return {
        "content_acquired": True,
        "content_path": str(target),
        "content_sha256": hasher.hexdigest(),
        "content_bytes": total,
        "content_type": content_type
    }

def discover_commons(source: dict, query: str, limit: int, acquire: bool, output: Path) -> list[dict]:
    payload = get_json(source['api_url'], {'action':'query','format':'json','generator':'search','gsrsearch':query,'gsrnamespace':6,'gsrlimit':min(limit,50),'prop':'imageinfo','iiprop':'url|extmetadata'})
    pages = (payload.get('query') or {}).get('pages') or {}
    records = []
    for page in pages.values():
        info = (page.get('imageinfo') or [{}])[0]
        meta = info.get('extmetadata') or {}
        license_name = (meta.get('LicenseShortName') or {}).get('value','').strip()
        if 'public domain' not in license_name.lower() and 'cc0' not in license_name.lower(): continue
        if not str(info.get('mime') or '').lower().startswith('image/'): continue
        rec = {'asset_type':'image_or_media_asset','source_id':source['source_id'],'source_record_id':str(page.get('pageid')),'title':page.get('title'),'source_url':info.get('descriptionurl'),'media_url':info.get('url'),'mime_type':info.get('mime'),'license_label':license_name,'license_url':(meta.get('LicenseUrl') or {}).get('value'),'creator':(meta.get('Artist') or {}).get('value'),'rights_status':'PD_OR_CC0_LABEL_CANDIDATE','reuse_status':'HOLD_FOR_REVIEW','content_acquired':False,'query':query,'discovered_at':datetime.now(timezone.utc).isoformat()}
        if acquire and info.get('url'):
            ext = Path(urlparse(info['url']).path).suffix[:10] or '.bin'
            try:
                saved = download_asset(info['url'], output/'quarantine'/'commons'/(str(page.get('pageid'))+ext), {'upload.wikimedia.org'})
                rec.update(saved)
                rec['content_path'] = str(Path(saved['content_path']).relative_to(output))
                rec['rights_status'] = 'QUARANTINED_PD_OR_CC0_CANDIDATE'
            except Exception as exc: rec['acquisition_error'] = str(exc)[:400]
        records.append(rec)
    return records

def discover_smithsonian(source: dict, query: str, limit: int, acquire: bool, output: Path) -> list[dict]:
    key = os.environ.get('SMITHSONIAN_API_KEY')
    if not key: raise RuntimeError('SMITHSONIAN_API_KEY secret is required for Smithsonian adapter')
    payload = get_json(source['api_url']+'/search', {'api_key':key,'q':query,'rows':min(limit,100),'online_media_type':'Images'})
    records = []
    for row in (payload.get('response') or {}).get('rows',[]):
        content = row.get('content') or {}
        desc = content.get('descriptiveNonRepeating') or {}
        indexed = content.get('indexedStructured') or {}
        usage = [str(x).upper() for x in indexed.get('usage_flag',[])]
        if 'CC0' not in usage: continue
        media = desc.get('online_media',{}).get('media',[])
        media_item = next((m for m in media if m.get('content')),None)
        rec = {'asset_type':'image_or_media_asset','source_id':source['source_id'],'source_record_id':row.get('id'),'title':(desc.get('title') or {}).get('content'),'source_url':desc.get('record_link'),'media_url':media_item.get('content') if media_item else None,'rights_status':'SMITHSONIAN_CC0_FLAGGED','reuse_status':'HOLD_FOR_REVIEW','content_acquired':False,'query':query,'discovered_at':datetime.now(timezone.utc).isoformat()}
        if acquire and rec['media_url']:
            ext = Path(urlparse(rec['media_url']).path).suffix[:10] or '.bin'
            try:
                saved = download_asset(rec['media_url'],output/'quarantine'/'smithsonian'/(slug(str(row.get('id')))+ext), {'ids.si.edu','si.edu'})
                rec.update(saved)
                rec['content_path'] = str(Path(saved['content_path']).relative_to(output))
                rec['rights_status'] = 'QUARANTINED_SMITHSONIAN_CC0'
            except Exception as exc: rec['acquisition_error'] = str(exc)[:400]
        records.append(rec)
    return records


def iiif_canvases(manifest: dict) -> list[dict]:
    """Read IIIF Presentation 2 or 3 canvases without assuming one version."""
    if manifest.get("sequences"):
        return (manifest.get("sequences") or [{}])[0].get("canvases", [])
    return manifest.get("items", []) or []


def iiif_image_service(canvas: dict) -> str | None:
    # IIIF Presentation 2
    images = canvas.get("images") or []
    if images:
        resource = images[0].get("resource") or {}
        services = resource.get("service") or {}
        if isinstance(services, list):
            services = services[0] if services else {}
        service_id = services.get("@id") or services.get("id")
        if service_id:
            return service_id.rstrip("/")
        body_id = resource.get("@id") or resource.get("id")
        if body_id:
            return body_id.rsplit("/", 1)[0]
    # IIIF Presentation 3
    for annotation_page in canvas.get("items") or []:
        for annotation in annotation_page.get("items") or []:
            body = annotation.get("body") or {}
            services = body.get("service") or []
            if isinstance(services, dict):
                services = [services]
            if services:
                service_id = services[0].get("id") or services[0].get("@id")
                if service_id:
                    return service_id.rstrip("/")
            body_id = body.get("id") or body.get("@id")
            if body_id:
                return body_id.rsplit("/", 1)[0]
    return None


def discover_qdl(source: dict, query: str, limit: int, acquire: bool, output: Path) -> list[dict]:
    query_terms = [term for term in re.findall(r"[a-z0-9]+", query.lower()) if term not in {"arabic", "mathematics", "math"}]
    records = []
    for seed in source.get("seed_records", []):
        haystack = " ".join([seed.get("title", ""), seed.get("description", ""), " ".join(seed.get("subjects", []))]).lower()
        if query_terms and not any(term in haystack for term in query_terms):
            continue
        rec = {
            "asset_type": "digitized_manuscript", "source_id": source["source_id"],
            "source_record_id": seed["record_id"], "title": seed["title"],
            "language": seed.get("language", "Arabic"), "date": seed.get("date"),
            "holding_institution": seed.get("holding_institution"),
            "source_url": seed["record_url"], "iiif_manifest_url": seed["manifest_url"],
            "subjects": seed.get("subjects", []), "rights_evidence": seed.get("rights_evidence"),
            "rights_evidence_url": seed["record_url"],
            "rights_status": "SOURCE_MARKED_PUBLIC_DOMAIN_CANDIDATE",
            "reuse_status": "HOLD_FOR_HUMAN_REVIEW", "content_acquired": False,
            "query": query, "discovered_at": datetime.now(timezone.utc).isoformat(),
            "rights_note": "QDL record states Public Domain. Each downloaded image remains quarantined; review exact record, page, embedded contributions, jurisdiction and QDL terms before release."
        }
        try:
            rec["acquired_pages"] = []
            if acquire and seed.get("smoke_test_image_url"):
                # QDL documents direct IIIF Image API delivery; use one explicit
                # page image for the first live transport test, without manifest access.
                target = output / "quarantine" / "qdl" / slug(seed["record_id"]) / "smoke-test-page.jpg"
                saved = download_asset(seed["smoke_test_image_url"], target, {"iiif.qdl.qa"}, max_bytes=20_000_000)
                rec["acquired_pages"].append({
                    "canvas_id": seed.get("smoke_test_image_url"),
                    "page_index": 1,
                    "content_path": str(Path(saved["content_path"]).relative_to(output)),
                    "content_sha256": saved["content_sha256"],
                    "content_bytes": saved["content_bytes"]
                })
                rec["content_acquired"] = True
                rec["rights_status"] = "QUARANTINED_QDL_PUBLIC_DOMAIN_MARKED"
                rec["acquisition_note"] = "Single-page QDL official IIIF Image API smoke test; image remains quarantined."
            else:
                manifest = get_json(seed["manifest_url"])
                canvases = iiif_canvases(manifest)
                rec["manifest_version"] = manifest.get("type") or manifest.get("@type")
                rec["manifest_canvas_count"] = len(canvases)
                if acquire:
                    for page_index, canvas in enumerate(canvases[:source.get("pilot_pages_per_record", 8)]):
                        service = iiif_image_service(canvas)
                        if not service:
                            continue
                        image_url = service + "/full/1600,/0/default.jpg"
                        target = output / "quarantine" / "qdl" / slug(seed["record_id"]) / f"page-{page_index+1:04d}.jpg"
                        saved = download_asset(image_url, target, {"www.qdl.qa", "qdl.qa", "iiif.qdl.qa"}, max_bytes=20_000_000)
                        rec["acquired_pages"].append({
                            "canvas_id": canvas.get("id") or canvas.get("@id"),
                            "page_index": page_index + 1,
                            "content_path": str(Path(saved["content_path"]).relative_to(output)),
                            "content_sha256": saved["content_sha256"],
                            "content_bytes": saved["content_bytes"]
                        })
                        time.sleep(PAUSE_SECONDS)
                    rec["content_acquired"] = bool(rec["acquired_pages"])
                    if rec["content_acquired"]:
                        rec["rights_status"] = "QUARANTINED_QDL_PUBLIC_DOMAIN_MARKED"
        except Exception as exc:
            rec["acquisition_error"] = str(exc)[:500]
            status_code = getattr(getattr(exc, "response", None), "status_code", None)
            rec["source_access_status"] = "HTTP_403_ACCESS_DENIED" if status_code == 403 else "SOURCE_REQUEST_FAILED"
        records.append(rec)
        if len(records) >= limit:
            break
    return records

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", action="append", required=True, help="Studio research topic; repeatable")
    parser.add_argument("--source", action="append", help="Source ID; default all enabled registry sources")
    parser.add_argument("--limit", type=int, default=15, help="Maximum results per source and query (1-50)")
    parser.add_argument("--acquire-text", action="store_true", help="Fetch eligible Gutendex plain text into quarantine")
    parser.add_argument("--acquire-media", action="store_true", help="Fetch PD/CC0-labelled media candidates into quarantine")
    parser.add_argument("--acquire-source-files", action="store_true", help="Acquire bounded QDL IIIF page images into quarantine")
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
                elif source["adapter"] == "commons":
                    batch = discover_commons(source, query, args.limit, args.acquire_media, output)
                elif source["adapter"] == "smithsonian":
                    batch = discover_smithsonian(source, query, args.limit, args.acquire_media, output)
                elif source["adapter"] == "qdl":
                    batch = discover_qdl(source, query, args.limit, args.acquire_source_files, output)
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
    math_candidate_count = 0
    for item in ordered:
        apply_domain_tags(item)
        if item.get("domain_classification") == "mathematics":
            math_candidate_count += 1
        item["selection_evaluation"] = evaluate_candidate(item)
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
                    "rights_status": "QUARANTINED_CANDIDATE_REQUIRES_REVIEW",
                })

    manifest = {
        "manifest_version": "AE-YT-STUDIO-SUBSTRATE-MINER-1.0",
        "asset_id": "youtube-studio.substrate-miner",
        "asset_version": "1.2.0",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "queries": args.query,
        "sources": selected,
        "candidate_count": len(ordered),
        "mathematics_candidate_count": math_candidate_count,
        "mathematics_tagging_policy": "AE-MATH-SUBSTRATE-REGISTRY-1.0",
        "error_count": len(errors),
        "acquisition_failure_count": sum(1 for item in ordered if item.get("acquisition_error")),
        "source_access_denied_count": sum(1 for item in ordered if item.get("source_access_status") == "HTTP_403_ACCESS_DENIED"),
        "candidate_file": records_path.name,
        "candidate_sha256": sha256(records_bytes),
        "acquired_source_files": acquired_files,
        "acquire_media_requested": args.acquire_media,
        "acquire_source_files_requested": args.acquire_source_files,
        "automatic_substrate_admission": False,
        "automatic_script_or_video_generation": False,
        "rights_review_required": True,
        "selection_policy": "AE-STUDIO-SOURCE-SELECTION-001",
        "selection_evaluation_applied": True,
    }
    (output / "acquisition-manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (output / "acquisition-errors.json").write_text(
        json.dumps(errors, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "candidate_count": len(ordered),
        "mathematics_candidate_count": math_candidate_count,
        "acquired_file_count": len(acquired_files),
        "acquisition_failure_count": sum(1 for item in ordered if item.get("acquisition_error")),
        "source_access_denied_count": sum(1 for item in ordered if item.get("source_access_status") == "HTTP_403_ACCESS_DENIED"),
        "error_count": len(errors),
        "manifest": str(output / "acquisition-manifest.json"),
    }, indent=2))
    return 0 if ordered else 1


if __name__ == "__main__":
    raise SystemExit(main())
