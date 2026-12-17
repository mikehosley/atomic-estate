# Substrate processing pipeline

The executable entry point is `v2/tools/process_substrates.py`. Its rights gate is fail-closed: unadjudicated material enters **Purgatory** and cannot reach instructional distribution.

## Purgatory and adjudication

Purgatory is a formal holding state, not a deletion queue. The original source remains untouched; the generated `PURGATORY.json` contains inventory metadata, source hashes, hold reasons and adjudication references.

The rights register is keyed by source-relative path. Every release or exclusion decision requires all of these fields:

- `status`: one of `JUDGED_APPROVED`, `JUDGED_CONDITIONAL`, or `JUDGED_RESTRICTED`
- `judge_id`: accountable human reviewer
- `decision_id`: stable decision record identifier
- `decided_at`: timestamp
- `rationale`: reasoned decision
- `evidence`: rights evidence or evidence reference
- `rights_status`: explicit classification: `public_domain`, `open_license`, `licensed_internal`, or `restricted`; it must agree with the adjudication status

Conditional approval additionally requires a non-empty `conditions` array. Conditions are carried into supplemental candidates for downstream enforcement and human review. This first version does not interpret arbitrary license conditions; if conditions cannot be operationalized, keep the volume in Purgatory pending a more specific rule.

Missing, pending, unrecognized or incomplete decisions remain in Purgatory. A restricted decision is excluded from instructional distribution but remains represented in the processing report. The script does not infer copyright status, judge legal questions or treat public accessibility as permission.

## Current extraction coverage — verified from code

The extension allow-list in `process_substrates.py` is not a guarantee that every file is fully interpreted. The actual adapters in `substrate_extractors.py` currently behave as follows:

| Format | Current behavior | Important limitation |
|---|---|---|
| TXT, Markdown, RST | UTF-8 text and paragraph/block extraction | No semantic atomization |
| HTML/HTM | Text blocks with heading path; script/style/noscript content skipped | Not a full browser layout or accessibility-tree reconstruction |
| PDF | Digital text extraction using pypdf, page and paragraph coordinates | No scanned-page rasterization, OCR confidence or bounding boxes |
| DOCX | Paragraphs and table cells | Does not establish complete coverage of headers, footers, comments, text boxes or every embedded object |
| XLSX/XLSM | Non-empty worksheet cell values and sheet/row/column coordinates | Formula text is read with `data_only=False`; workbook semantics and formatting are not reconstructed |
| PPTX | Text-frame paragraphs and table cells with slide/shape coordinates | Does not establish complete coverage of notes, masters, grouped/embedded objects or visual reading order |
| PNG/JPG/JPEG/TIF/TIFF/BMP | Tesseract image-to-string OCR | No confidence threshold, token confidence, bounding boxes, page layout or robust reading-order evidence |

The current image OCR call uses `pytesseract.image_to_string`; it does not collect the evidence required by OCR-PROV-01 or OCR-CONF-02. It is not an estate-wide OCR system. PDF scans are not converted to images and OCRed by this adapter. Empty extraction is held rather than treated as success.

Formats such as DOC, XLS, PPT, ODT and other unlisted types are unsupported by the current allow-list and are held as adapter-required when inventoried.

## OCR and layout release boundary

The following capabilities remain required before OCR can be called production-ready:

- source identity and raw image SHA-256;
- page number and bounding-box coordinates for extracted regions;
- token/page confidence and a deterministic confidence gate;
- preserved reading order, columns, tables, punctuation and structural relationships;
- clean UTF-8 normalization with artifacts normalized or explicitly flagged;
- engine/model/version, configuration, timestamp and raw-versus-normalized text lineage;
- human review and Purgatory adjudication for unsupported or low-confidence material.

The governance targets remain:
- OCR-PROV-01: source ID, page number, bounding box and raw image SHA-256;
- OCR-CONF-02: mean page confidence at least 96%; zero tokens below 80% in target instructional spans;
- OCR-STR-03: reading order, columns, tables and punctuation preserved;
- OCR-NORM-04: clean UTF-8; ligatures and OCR artifacts normalized or flagged.

These are acceptance requirements, not claims about the current implementation.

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

- `PURGATORY.json`: held volumes, unsupported formats and technical holds, with hashes and reasons.
- `substrates/sha256/`: content-addressed source snapshots copied without modifying the original source files.
- `registry/substrates.json`: substrate records with source hashes, rights-decision references and snapshot URIs.
- `registry/anchors.json`: stable anchor IDs bound to a substrate ID and source SHA-256, with extraction sequence and available format-specific coordinates.
- `registry/extracted-blocks.json`: recoverable extracted text and its SHA-256, keyed by anchor ID.
- `processing-report.json`: complete inventory and processing counts.
- `supplemental/<objective-id>.md`: rights-cleared candidate excerpts grouped by suggested objective, retaining source hash, excerpt hash, adjudication ID, judge and conditions.
- `unmatched-review.json`: blocks needing alignment review. Unmatched content is retained, never discarded due to a weak match.

A successful extraction is not yet a semantic instructional atom. Anchors identify extracted source blocks; atomization is a later stage. The snapshot directory is the preserved source copy for this build, and the registry records are build outputs rather than mutable source files.

The source directory is read-only. The output directory must be separate from the source tree. “Replace the volume” means replace its instructional distribution with an approved, rights-cleared, objective-aligned assembly—not overwrite or destroy the immutable substrate.

## Production completion gates

Do not declare a volume or estate complete until:
1. Every file is inventoried and has an explicit rights disposition.
2. Purgatory is empty or its outstanding holds are explicitly accepted as unresolved and excluded.
3. Dedicated extractors preserve required source coordinates and evidence for each supported format.
4. Every eligible instructional block is routed or placed in a documented unmatched-review queue.
5. Course-objective tags are teacher/editor approved.
6. Every lesson manifest is rebuilt with its approved supplemental pages.
7. Provenance, rights, relationship integrity, completeness and output hashes pass automated tests.
8. A new immutable build manifest records the source snapshot, adjudication register hash, objective register hash, tool version and output hashes.
