# USAS-001 Source Acquisition Strategy — provider-neutral, rights-first

## Decision

Stop treating Internet Archive as the required acquisition backend. It is one catalogue and one delivery provider among many. The acquisition unit is a **source object with verified provenance and a permitted retrieval route**, not an Internet Archive identifier.

Use a two-layer process:

1. **Discovery and bibliographic control:** search catalogues, aggregators, specialist libraries and subject indexes to identify the best edition and locate its holding institution.
2. **Acquisition from the lawful source endpoint:** prefer the holding institution's IIIF manifest, repository API, direct downloadable file, or an explicitly open Commons file. Preserve the complete source package where terms permit.

Do not confuse discovery access with bulk-reuse permission.

## Provider roles and rules

| Provider / route | Role | Acquisition rule |
|---|---|---|
| Holding institution digital repository / IIIF | Preferred source of record | Use its documented API/IIIF manifest and obey item-level terms, rate limits and attribution. Preserve manifest and source identifiers. |
| Wikimedia Commons / Wikisource | Direct file distribution and rights evidence for specific files | Resolve the original file through the Commons API; capture file page, license templates, source, revision ID, dimensions, size and SHA-1 metadata. Compute our own SHA-256 after download. |
| Internet Archive | Discovery and optional delivery | Use metadata API and original files when reachable and allowed. Never make it a single point of failure. |
| Google Books | Bibliographic discovery, TOC/index evidence, user-directed full-view reading | Do not scrape page images or reverse-engineer bulk endpoints. Use only download controls and routes explicitly offered by Google. |
| Source Library | Discovery, contents/index, passage-level research and provenance leads | **Not a bulk-source mirror.** Its public guidance explicitly reserves commercial AI training and commercial text/data mining; its OCR/transcriptions/editorial outputs are CC BY-NC-SA 4.0. Do not crawl, bulk-download or ingest its OCR/translations into commercial Atomic Estate assets without a written license. Follow the record's provenance back to the original holding institution and independently verify that institution's license and access terms. |
| NDLI / library union catalogues / Open Library / Wikidata | Discovery and identity reconciliation | Use records to locate and disambiguate copies; do not treat an aggregator's "open" label as redistribution approval. |

## Selection sequence

1. Resolve work identity: title, author/editor/translator, edition, publisher, date, volume, language, pagination and identifiers (OCLC, LCCN, Open Library, IA, Google Books, shelfmark).
2. Search for all copies, not just the first search result. Prefer a complete set or collection where available.
3. Compare edition fidelity, title-page evidence, pagination, completeness, scan quality, diagrams, OCR, TOC, index and supplements.
4. Select a source endpoint that actually exposes the required files and permits the intended use.
5. Acquire scans and available OCR, ALTO/XML, hOCR, DjVu text, IIIF manifests, page labels, TOC/index, metadata and original directory structure as separate preserved files.
6. Record each component's own source, license, retrieval timestamp, byte count and SHA-256.
7. Build collection tarball and verify every member by reading the full archive stream; re-extract to a clean directory and compare hashes.
8. Derive candidate components/atoms from the acquired copy. Retain source page and printed-page locators. Reconcile to existing Atom IDs; never mint a duplicate identity during intake.
9. Rights and content review remain separate gates. A public-domain original does not automatically make a modern translation, OCR correction, editorial introduction, image enhancement or database export unrestricted.

## Rights gates

- `approved_public_domain`: evidence supports public-domain status for the exact work/edition and intended jurisdiction; record the basis.
- `approved_open_license`: exact license and obligations recorded; attribution/share-alike/noncommercial limits enforced.
- `metadata_only`: bibliographic discovery permitted, source bytes or derivative use not approved.
- `quarantined_unknown`: unclear, conflicting, inaccessible or incomplete rights evidence.
- Commercial text/data mining, model training and redistribution are distinct rights questions. A source may permit reading or classroom use but reserve bulk TDM or commercial AI use.
- Never infer rights from publication date alone without author/translator/editor terms and jurisdiction review.

## New default architecture

- `discovery_adapters/`: catalogue and provider searches.
- `source_adapters/`: documented direct-file, repository API and IIIF acquisition.
- `rights/`: source-specific rules and evidence.
- `preservation/`: immutable source package, manifests, file hashes and archive.
- `extraction/`: OCR normalization, page mapping, TOC/index parsing and candidate extraction.
- `reconciliation/`: match candidates to existing Atoms.
- `promotion/`: human review and gated Atom promotion.

Source binaries and OCR stay in private source storage. Public GitHub receives code, schemas, source metadata that may be published, rights decisions, checksums only where disclosure is permitted, and atom-level provenance. Do not publish private storage paths or source payloads.

## MATH-VALIDATION-001 pivot

The Heath 1908 three-volume set has an independently downloadable Commons/Wikisource PDF route. Use Commons' API to resolve original files and capture license/file metadata; do not depend on IA or Source Library for delivery.

Walsh's 1893 and 1894 volumes have Google Books full-view records with contents and index evidence; use platform-provided downloads only. The exact 1895 primary volume remains a source-resolution task. The 1900 *Mathematics for Common Schools: A primary arithmetic* and 1899 *Part 1* are later-edition candidates, not silent substitutes for the 1895 item. Compare title pages and contents before revising the selected edition.

## Completion language

A source is `discovered` when a reliable record and route are located; `downloaded` only after bytes exist; `verified` only after signature/format, page/component checks and locally computed SHA-256; `archived` only after verified tarball creation and full-member integrity check; `rights_approved` only after exact-item rights review. These states must never be collapsed.
