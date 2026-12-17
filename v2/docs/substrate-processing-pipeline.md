# Substrate processing pipeline

The first executable pipeline is `v2/tools/process_substrates.py`. It is deliberately conservative.

## Current adapter boundary

The initial extractor supports UTF-8 `.txt`, `.md`, `.rst`, `.html`, and `.htm` volumes. PDF, DOCX, scanned/OCR, spreadsheets, slide decks, tables, images, and complex page-layout formats require dedicated extractors that preserve page/region coordinates. They must not be silently skipped in a production estate-wide run: inventory them and report them as unsupported until an adapter exists.

## Required input registers

Rights register (`rights.json`) is keyed by path relative to the source directory:

```json
{
  "volume-a.md": {
    "status": "public_domain",
    "evidence": "Verified public-domain basis and jurisdiction"
  },
  "volume-b.html": {
    "status": "open_license",
    "license": "CC-BY-4.0",
    "evidence": "Publisher license statement URL or rights file reference"
  },
  "volume-c.md": {
    "status": "licensed_internal",
    "evidence": "Written permission record identifier"
  },
  "volume-d.md": {
    "status": "unknown",
    "evidence": null
  }
}
```

Allowed processing statuses are `public_domain`, `open_license`, and `licensed_internal`. `restricted`, `prohibited`, or `no_permission` volumes are excluded from instructional distribution. Missing, unknown, pending, or unrecognized statuses are quarantined. The script does not provide legal advice or infer permission from a file being publicly accessible.

Objectives register is a JSON array:

```json
[
  {
    "id": "SCSA-ENGLISH-10-OBJ-001",
    "code": "Example code",
    "title": "Objective title",
    "description": "Full objective statement",
    "keywords": ["analyse", "evidence", "purpose"]
  }
]
```

## Run

```bash
python v2/tools/process_substrates.py \
  --sources ./source-volumes \
  --rights ./rights.json \
  --objectives ./course-objectives.json \
  --out ./build/substrate-pass-001
```

## Output and controls

- `processing-report.json`: volume-level rights and processing outcomes, hashes, and counts.
- `supplemental/<objective-id>.md`: source excerpts grouped by machine-suggested objective.
- `unmatched-review.json`: a review queue; unmatched content is retained for review, never discarded by a weak similarity score.
- Every routed excerpt carries source path, source SHA-256, extraction sequence, excerpt SHA-256, rights status, and candidate objective IDs.
- Objective matching is lexical candidate generation, not authoritative alignment. Every candidate requires teacher/editor validation before it becomes an approved lesson supplement.
- Source volumes are read-only. The script writes only to the separate output directory.
- This first version splits text on blank lines. It is not yet a page-coordinate anchor extractor and must not be treated as satisfying full provenance reconstruction for PDF/complex formats.
- It does not delete or overwrite source volumes. “Replace” means replace the instructional distribution with the approved, rights-cleared, objective-aligned supplemental assembly while retaining immutable source snapshots and audit history.

## Production completion gates

Do not declare estate-wide processing complete until:
1. Inventory accounts for every file, including unsupported formats.
2. Every volume has an evidence-backed rights disposition.
3. Dedicated extractors preserve page, section, table, footnote, and OCR-region coordinates as applicable.
4. Objective coverage and unaligned content are reviewed by a qualified teacher/editor.
5. Each lesson's supplemental assembly is rebuilt and checked against its lesson manifest.
6. Provenance, rights, relationship integrity, and output hashes pass automated tests.
