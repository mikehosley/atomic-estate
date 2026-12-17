# Substrate processing pipeline

The executable entry point is `v2/tools/process_substrates.py`. Its rights gate is fail-closed: unadjudicated material enters **Purgatory** and cannot reach instructional distribution.

## Purgatory and adjudication

Purgatory is a formal holding state, not a deletion queue. The original source remains untouched; the generated `PURGATORY.json` contains only inventory metadata, source hashes, hold reasons, and adjudication references.

The rights register is keyed by source-relative path. Every release or exclusion decision requires all of these fields:

- `status`: one of `JUDGED_APPROVED`, `JUDGED_CONDITIONAL`, or `JUDGED_RESTRICTED`
- `judge_id`: accountable human reviewer
- `decision_id`: stable decision record identifier
- `decided_at`: timestamp
- `rationale`: reasoned decision
- `evidence`: rights evidence or evidence reference
- `rights_status`: explicit classification: `public_domain`, `open_license`, `licensed_internal`, or `restricted`; it must agree with the adjudication status

Conditional approval additionally requires a non-empty `conditions` array. The conditions are carried into each supplemental candidate for downstream enforcement and human review. This first version does not interpret arbitrary license conditions; if conditions cannot be operationalized, keep the volume in Purgatory pending a more specific rule.

Example:

```json
{
  "volume-a.md": {
    "status": "JUDGED_APPROVED",
    "judge_id": "rights-reviewer-01",
    "decision_id": "RIGHTS-2026-0001",
    "decided_at": "2026-12-17T08:00:00Z",
    "rationale": "Verified public-domain status in the applicable jurisdiction.",
    "evidence": ["evidence/public-domain-record-a.pdf"],
    "rights_status": "public_domain"
  },
  "volume-b.html": {
    "status": "JUDGED_CONDITIONAL",
    "judge_id": "rights-reviewer-01",
    "decision_id": "RIGHTS-2026-0002",
    "decided_at": "2026-12-17T08:05:00Z",
    "rationale": "Written license permits internal educational adaptation.",
    "evidence": ["evidence/license-b.pdf"],
    "conditions": ["internal educational use only", "retain attribution"],
    "rights_status": "licensed_internal"
  },
  "volume-c.pdf": {
    "status": "PURGATORY",
    "hold_reason": "Permission not established"
  },
  "volume-d.md": {
    "status": "JUDGED_RESTRICTED",
    "judge_id": "rights-reviewer-01",
    "decision_id": "RIGHTS-2026-0003",
    "decided_at": "2026-12-17T08:10:00Z",
    "rationale": "No permission for reproduction or adaptation.",
    "evidence": ["evidence/rights-review-d.pdf"],
    "rights_status": "restricted"
  }
}
```

Missing, pending, unrecognized, or incomplete decisions remain in Purgatory. A restricted decision is excluded from instructional distribution but remains represented in the audit report. The script does not infer copyright status, judge legal questions, or treat public accessibility as permission.

## Inventory and adapter boundary

The script inventories every file under the source root. Its current text adapter supports UTF-8 `.txt`, `.md`, `.rst`, `.html`, and `.htm`. Unsupported formats are explicitly listed in Purgatory with `ADAPTER_REQUIRED`; they are not silently skipped.

PDF, DOCX, scanned/OCR, spreadsheets, slide decks, image-based material, and complex page-layout formats require dedicated extractors that preserve page, region, table, footnote, and reading-order coordinates. Estate-wide completion is prohibited while unsupported files remain unresolved.

## Objective register

The objective register is a JSON array:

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

The current matcher generates lexical candidates only. It is not authoritative curriculum alignment. A teacher/editor must validate each candidate and assign its lesson and supplemental-page placement before publication.

## Run

```bash
python v2/tools/process_substrates.py \
  --sources ./source-volumes \
  --rights ./rights.json \
  --objectives ./course-objectives.json \
  --out ./build/substrate-pass-001
```

## Outputs

- `PURGATORY.json`: held volumes, unsupported formats, and technical holds, with hashes and reasons.
- `substrates/sha256/`: content-addressed source snapshots copied without modifying the original source files.
- `registry/substrates.json`: immutable substrate records with source hashes, rights-decision references, and snapshot URIs.
- `registry/anchors.json`: stable anchor IDs bound to a substrate ID and source SHA-256, with extraction sequence and format-specific coordinates.
- `registry/extracted-blocks.json`: recoverable extracted text and its SHA-256, keyed by anchor ID.

A successful extraction is not yet a semantic instructional atom. Anchors identify extracted source blocks; atomization is a later stage. The snapshot directory is the preserved source copy for this build, and the registry records are build outputs rather than mutable source files.
- `processing-report.json`: complete inventory and processing counts.
- `supplemental/<objective-id>.md`: rights-cleared candidate excerpts grouped by suggested objective, retaining source hash, excerpt hash, adjudication ID, judge, and conditions.
- `unmatched-review.json`: count of blocks needing alignment review. Unmatched content is retained, never discarded due to a weak match.

The source directory is read-only. The output directory must be separate from the source tree. “Replace the volume” means replace its instructional distribution with an approved, rights-cleared, objective-aligned assembly—not overwrite or destroy the immutable substrate.

## Production completion gates

Do not declare a volume or estate complete until:
1. Every file is inventoried and has an explicit rights disposition.
2. Purgatory is empty or its outstanding holds are explicitly accepted as unresolved and excluded.
3. Dedicated extractors preserve exact source coordinates for each supported format.
4. Every eligible instructional block is routed or placed in a documented unmatched-review queue.
5. Course-objective tags are teacher/editor approved.
6. Every lesson manifest is rebuilt with its approved supplemental pages.
7. Provenance, rights, relationship integrity, completeness, and output hashes pass automated tests.
8. A new immutable build manifest records the source snapshot, adjudication register hash, objective register hash, tool version, and output hashes.
