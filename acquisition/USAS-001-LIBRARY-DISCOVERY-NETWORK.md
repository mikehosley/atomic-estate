# Library Discovery Network — USAS-001

## Purpose

Atomic Estate acquisition is a compounding library-discovery process, not a sequence of isolated book searches. Every source investigation must return both (1) candidate material and (2) reusable leads to the wider institutions, collections, catalogues, APIs, digitization programs, partner networks, and access routes that can yield further material.

The network is a durable research asset. A single useful work may reveal a collection containing thousands of additional works or an institution with holdings across many subjects. Preserve those leads even when the immediate work is rejected, unavailable, duplicated, or rights-restricted.

## Operating model

1. **Discover broadly.** Search subject guides, union catalogues, national libraries, university repositories, specialist libraries, digital humanities projects, manuscript portals, and institutional APIs. Search in multiple languages; language is metadata, not an exclusion criterion.
2. **Expand upward and sideways.** For every promising work, inspect its parent collection, institution, partner institutions, related digitization projects, subject taxonomies, collection pages, and technical access documentation.
3. **Resolve the work.** Identify exact title, creator, edition, date, publisher, volume, language, completeness, and source provenance. Distinguish original works from later editions, translations, annotations, OCR derivatives, and reprints.
4. **Select the acquisition route.** Prefer complete and structured institutional packages: original page images plus metadata, OCR, TOC/index, page sequence, and stable identifiers. Consider IIIF/API/OAI-PMH/bulk export before one-off PDFs. A PDF can be a useful fallback, not the default definition of a complete source package.
5. **Apply rights as a hard gate.** Verify the exact object, jurisdiction, edition, annotations, image/text terms, and intended commercial reuse. Public-domain metadata does not automatically make modern scans, OCR, translations, or editorial additions reusable. Unknown/conflicting rights are quarantined; restricted items remain discovery metadata only.
6. **Acquire privately and verify.** Preserve source binaries outside the public repository. Record original URLs, identifiers, timestamps, provider checksums, local SHA-256, file inventory, page counts, and archive verification. Never report an asset acquired until bytes exist and verification succeeds.
7. **Extract and reconcile.** Create OCR/text/index/TOC derivatives with provenance and confidence; identify candidate components; reconcile against existing Atom IDs; do not mint duplicate identity or promote unreviewed candidates.
8. **Feed discoveries back.** Every search updates the institution, collection, endpoint, rights, and lead graph. Record failed routes and reasons so future searches do not repeat dead ends.

## Source-selection hierarchy

For a given work, compare available routes rather than blindly preferring a provider:

- A. Complete institutional/API/IIIF package with scans, metadata, OCR and structural data.
- B. Complete institutional PDF or image package with strong bibliographic and rights metadata.
- C. Trusted aggregator full-view package with explicit reuse terms and source provenance.
- D. Catalogue/TOC/index-only record as a discovery lead.
- E. Individual page or excerpt only when no complete route exists.

The best route is the one that maximizes completeness, authenticity, structure, technical reliability, and lawful reuse. The weighted source ranker may compare quality, but no score overrides the rights gate.

## Subject scope and first search waves

- **Mathematics:** historical monographs, textbooks, journals, collected works, mathematical manuscripts, tables, diagrams, and teaching manuals.
- **Chemistry:** textbooks, laboratory manuals, chemical atlases, industrial chemistry, alchemy/history of chemistry, analytical chemistry, metallurgy, and chemical technology.
- **Science (cross-disciplinary):** physics, astronomy, biology, natural history, geology, medicine/history of science, engineering, scientific illustration, and primary-source collections.

Chemistry and science routes are exploratory leads until exact objects and rights are verified. Do not treat a repository's subject label as proof that all its holdings are downloadable or reusable.

## Required lead record

Each institution/collection/endpoint record should capture:
- stable lead ID, name, institution, parent/partner relationships;
- subject coverage and languages;
- collection scope, approximate scale where published, and example works;
- discovery URL and technical endpoint/documentation;
- access mode (API, IIIF, OAI-PMH, bulk export, direct download, viewer-only);
- metadata/OCR/TOC/index/page-image availability;
- rights policy and object-level rights verification status;
- acquisition feasibility, authentication requirements, known restrictions;
- source evidence, date checked, confidence, next action, and linked work/collection IDs.

Use explicit statuses: `verified_route`, `promising_lead`, `metadata_only`, `rights_review`, `access_blocked`, `rejected`. Never collapse a lead into an acquired asset.

## Initial execution standard

The first inventory is a seed, not an exhaustive global census. Continue expanding from each institution's collection directories and partner graph. Search mathematics first, then chemistry, then broad science. Record cross-subject holdings once and link them to multiple subject domains rather than creating duplicate institution records.

## Public/private boundary

Public GitHub may contain this policy, source-lead metadata, rights decisions, schemas, validators, safe indexes, and approved canonical atoms. Private source-library storage holds downloaded scans, OCR packages, tarballs, working derivatives, and any material not approved for public release. Never commit private source binaries or storage paths.
