# USAS-001 — Universal Substrate Acquisition

USAS-001 governs acquisition, preservation, rights review, provenance, atomization, and publication of reusable source material across **all academic subjects and languages**.

## Two-output architecture

1. **Private source library** — immutable source collections, scans, OCR, native tables of contents, indexes, licensing evidence, and archive checksums. Preserve complete collections as `.tar.gz` or `.zip` where practical. Private storage paths and credentials never enter this public repository.
2. **Public Atomic Estate** — schemas, rights policy, approved metadata manifests, atom provenance/rights records keyed to existing canonical Atom IDs, verified atoms, and curriculum mappings. Public release archives contain only material whose redistribution has passed its rights gate.

A tarball is the frozen source-evidence package. An Atom is a separately verified, reusable knowledge unit. They are complementary outputs, not alternatives.

## Identity and storage boundary

The existing Atomic Estate Atom ID and atom record remain canonical. USAS-001 does not mint a second Atom ID namespace or create a parallel JSON atom corpus. JSON records under `acquisition/atom-register/` are rights/provenance sidecars keyed to the existing Atom ID.

Public collection manifests use opaque `archive_ref` values only. They must not disclose private paths, Drive IDs, credentials, or storage URLs.

## Rights and publication

Rights are assessed for the source collection and independently for each published Atom. A source's public-domain or open-license status does not automatically determine the rights status of a newly authored or adapted Atom. Record exact license identifiers, URIs, jurisdiction, evidence, verification date, and reviewer. Unknown or conflicting rights fail closed.

The publication gate is an enforceable decision, not a descriptive label. Restricted-reference material is metadata-only; unverified material is quarantined. Public-domain and open-license material still requires evidence and review.

## Acquisition selection

Select complete, authoritative, well-indexed collections where possible. Rank candidates using rights clarity and redistribution permission, completeness, authority, table of contents/index/annotations, OCR and machine readability, curriculum coverage, provenance quality, preservation quality, cost, and subject/language diversity. Apply the same standard across mathematics, sciences, English, history, geography, languages, computing, arts, economics, technology, and additional registered subjects.

## Validation

Run locally with Python 3.11+:

```bash
python -m pip install jsonschema pyyaml
python acquisition/acquisition-validator.py
```

The validator fails on schema errors, publication-gate mismatches, broken source references, missing canonical Atom IDs, prohibited rights combinations, and missing attribution. CI runs it on relevant pull requests and pushes.


## Source selection engine

Before intake, rank candidate editions and acquisition targets with `acquisition/tools/source_candidate_ranker.py` and the weighted policy in `acquisition/selection/selection-policy.yaml`. Rights eligibility is a hard gate; quality scores cannot override unknown or restricted rights. Subject codes are extensible through `acquisition/selection/subject-taxonomy.json`, and source language is independent of subject. Every published collection manifest should record the chosen target type and rationale.

## Provider-neutral acquisition (current operating method)

Internet Archive is no longer a required backend. Follow `USAS-001-SOURCE-ACQUISITION-STRATEGY.md`: discover through multiple catalogues, resolve the exact edition, then acquire from the holding institution's documented API/IIIF endpoint or an explicitly open direct-file repository. Use Google Books for bibliographic and TOC/index discovery, not scraping. Use Source Library for discovery and provenance navigation only; its own terms reserve commercial text-and-data mining and its OCR/transcriptions are CC BY-NC-SA 4.0 unless separately licensed. The MATH-VALIDATION-001 source route register and Commons Heath adapter demonstrate the new method.
