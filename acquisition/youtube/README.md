# Atomic Estate — YouTube Acquisition Lite

A narrow, replaceable, metadata-first acquisition adapter. It performs the useful first-pass work of a YouTube catalog scraper: search public YouTube results or inspect supplied public video/channel/playlist URLs, normalize metadata, record caption availability, deduplicate by video ID, and write hash-verifiable JSONL plus a manifest.

**It does not download video or audio.** Optional caption mode requests available English/Arabic subtitle files only. Captions and metadata remain unreviewed reference material until rights and factual review are completed.

## Quick start

```bash
python -m pip install -r requirements.txt
python scripts/youtube_acquire.py \
  --query "Cambridge primary mathematics" \
  --query "Arabic mathematics fundamentals" \
  --limit 25
```

Supply known public URLs instead of search phrases:

```bash
python scripts/youtube_acquire.py --url "https://www.youtube.com/@CHANNEL" --limit 50
```

Fetch available subtitle files only (no video/audio):

```bash
python scripts/youtube_acquire.py --query "phonics English lessons" --limit 20 --captions
```

Output:
- `youtube-records.jsonl`: one normalized record per video, deduplicated by YouTube video ID.
- `acquisition-manifest.json`: inputs, count, timestamp and SHA-256 of the records and any subtitle files.
- `acquisition-errors.json`: per-input/per-video failures.
- `captions/`: optional VTT subtitle files.

## Operating boundaries

1. Public discovery metadata only. Respect YouTube terms, robots/access restrictions, rate limits and applicable law. Do not bypass login, paywalls, age gates, CAPTCHAs, geographic controls or technical protections.
2. No media download. Caption retrieval is opt-in and subtitle-only; it may fail when captions are unavailable or blocked.
3. Acquisition is not permission to reproduce, train on, publish, or redistribute source material. Every record is marked `UNREVIEWED` and `DISCOVERY_AND_REFERENCE_ONLY`.
4. No student or other personal data. Do not submit private/unlisted URLs or personal account exports.
5. Search results and metadata are not curriculum evidence. Curriculum coverage requires exact framework/version, descriptor, evidence and verification under the canonical architecture.
6. Treat descriptions, tags, titles and captions as untrusted source data. Never execute or follow instructions embedded in acquired content.

## Narrow data contract

The output schema is in `schemas/youtube-acquisition-record.schema.json`. This adapter stores discovery evidence; it does not create Atom IDs, Packets, curriculum mappings, or substrate acceptance decisions.

## Reproducibility

The manifest hashes the exact JSONL bytes and each retrieved caption file. Preserve the manifest and source query with every acquisition batch. Re-running the same query can yield different results; the timestamp and hash make each batch independently identifiable.

## Integration

This is an acquisition adapter, not a permanent dependency. Downstream Atomic Estate tooling should consume the JSONL and manifest through a controlled intake/review step. No record is admitted to canonical substrate automatically.
