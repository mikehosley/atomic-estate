# Mathematics Validation 001 — scripted private acquisition

This script acquires the two selected mathematics source collections as private,
immutable source packages and prepares their discovered complete components and
pure elements for Skills Bank review.

## Collections

- `SL-MATH-0001`: Walsh graded arithmetic set (three volumes).
- `SL-MATH-0002`: Heath's 1908 Euclid set (three candidate volumes; item-level
  volume identity must be checked from title pages and metadata).

## Run in the private source-library environment

```bash
export AE_PRIVATE_SOURCE_ROOT="/private/path/atomic-estate-source-library"
python acquisition/tools/math_validation_001_bulk_intake.py --collection all
```

Metadata-only preflight:

```bash
python acquisition/tools/math_validation_001_bulk_intake.py --metadata-only
```

The script fetches Internet Archive metadata and source-bearing representations
(PDF/DjVu, OCR/text, scandata and control metadata where available), checks
reported byte sizes, computes per-file SHA-256 values, preserves item paths,
creates one tar.gz per collection, computes the archive SHA-256, and writes a
private intake run record.

It also emits `skills-bank-slot-candidates.json` for each collection. Source
headings and index/contents labels are tagged into:

- `MATHEMATICS.COMPONENTS.COMPLETE` — complete-component candidates such as
  contents, indexes, appendices, prefaces, answer/solution sections.
- `MATHEMATICS.ELEMENTS.PURE` — individual source element candidates such as
  definitions, propositions, chapter/section headings and exercises.

Every candidate carries source identifier, file hash, locator, collection ID,
and provisional rights state. Candidates remain staged and unverified; this
does not create Atom IDs, rewrite canonical Atoms, or claim curriculum coverage.
Promotion into canonical Skills Bank slots requires source review, rights
approval, content validation, and matching against existing Atom IDs. The
canonical Atom identity rule remains unchanged.

## Privacy and rights controls

- Source binaries, OCR and private paths are written only to the explicitly
  configured private destination. Never run this with the public repository as
  the destination.
- No archive, source scan, OCR, or private storage path is committed or uploaded.
- The two sets remain provisional public-domain candidates until exact edition,
  title page, translator/author, jurisdiction and redistribution evidence have
  been reviewed.
- A successful download and checksum prove byte integrity, not copyright status.
- The Euclid volume identities must be verified individually; identifier order
  is not evidence of volume identity.
