# Substrate Miner — YouTube Production Studio Asset

**Asset ID:** `youtube-studio.substrate-miner`  
**Version:** `1.2.0`  
**Owner:** Atomic Estate / YouTube Production Studio  
**Function:** Discover, acquire, quarantine and fingerprint reusable source substrate for lesson and video production.

## Rationale

The studio should not begin every video by manually searching the web, nor should it outsource its research memory to a third-party scraper. The Substrate Miner is an in-house research and acquisition function: a bounded spider that repeatedly searches approved catalogs, identifies source works relevant to curriculum and production themes, acquires eligible public-domain candidate text and media in bounded batches, and preserves source, rights, provenance and hash evidence for every item.

This is a production asset, not a separate product or a curriculum authority. Its job is to supply traceable raw material to the studio's later research, scripting and editorial stages. The same acquired source can support multiple videos and lesson formats, while the studio retains its own source inventory and does not repeatedly pay for or repeat discovery work.

## Operating model

```text
Studio topic queue
      |
      v
Allowlisted catalog adapters
      |
      v
Candidate discovery + deduplication
      |
      +----> discovery-only candidates ----> rights review queue
      |
      v
Rights-evidence gate
      |
      v
Eligible text and media acquisition
      |
      v
Quarantine + original file hash + provenance manifest
      |
      v
Human rights/content review
      |
      v
Cleared source asset pool
      |
      v
Studio research -> script -> storyboard -> voice -> render -> QA -> publish
```

## Same-work, best-source selection policy

For every target work, the miner must compare multiple repositories and digitizations of the **same underlying source document** before choosing an acquisition source. Do not default to the first catalogue result or treat separate manuscript witnesses as interchangeable.

Rank candidate copies using this order:

1. **Rights and intended-use clearance:** explicit Public Domain/CC0 or a license that permits the studio's intended commercial reuse, including the digitized images and any separate modern contributions. A Public Domain label paired with commercial-consent conditions is not an automatically cleared production source.
2. **Completeness and fidelity:** complete work, all relevant books/folios, legible high-resolution page images, diagrams, marginalia and supplements.
3. **Acquisition suitability:** official, stable, machine-accessible download or IIIF route; bulk/resumable access; no access-control circumvention; practical file sizes and documented limits.
4. **Scholarly metadata:** authoritative catalogue record, shelfmark, provenance, dating, contents/folio ranges, language/script and codicological notes.
5. **Processing suitability:** OCR/transcription potential, page sequence, stable page identifiers, image quality and machine-readable metadata.
6. **Operational resilience:** durable host, checksums or reproducible source identifiers, clear terms and low risk of endpoint failure.

Record the comparison and the reason the selected source wins. Keep alternate copies as linked witnesses with their own rights and provenance records. If one copy has the best scholarship but another has the best commercially reusable digital reproduction, distinguish the **research reference** from the **production acquisition source**. Do not transfer rights status from one copy, edition, repository or witness to another.

For each work, store:
- canonical work identity and alternate titles/transliterations;
- all located repository records and exact file/manifest URLs;
- manuscript/edition identity and relationship (same witness, alternate witness, later edition, translation or commentary);
- per-copy rights evidence and commercial-use status;
- completeness, image count/resolution and metadata richness;
- access test result and acquisition constraints;
- selected source, rejected alternatives and selection rationale.

This is a core acquisition rule, not an optional research note. The goal is to acquire the **best usable source for the same document**, not merely the easiest or earliest result found.


## Studio-wide, cross-domain selection decision tree

The same-work, best-source comparison applies across **all studio domains**, not only Arabic mathematics: mathematics, science, technology, engineering, languages, literature, history, geography, maps, civics, arts, music, reference works and educational media.

The controlling policy is [SELECTION-DECISION-TREE.json](SELECTION-DECISION-TREE.json). It establishes a rights-first sequence: identify the work and exact copy; define intended commercial uses and territories; apply hard rights/access/provenance gates; compare alternate repositories and witnesses; score eligible candidates; acquire to quarantine; then index and review.

**Commercial rights are a hard gate and a heavy selection factor.** A candidate with unresolved consent, noncommercial-only terms, unclear rights or an unverified claim cannot win because it has better scans, richer annotations or superior metadata. It is held as a research reference or rejected for the intended production use until the condition is resolved. The score then gives 25/100 to rights-evidence confidence, followed by completeness (20), fidelity (15), authority (10), metadata (10), processing suitability (10), acquisition reliability (5) and cross-domain reuse value (5). The hard gate cannot be offset by the score.

Rights must be evaluated separately for the underlying work, digitized file, transcription/OCR, translation, editorial notes, diagrams, illustrations, recordings and embedded third-party material. A catalogue's CC0 metadata does not make its linked images CC0. A Public Domain label does not erase separate contractual consent conditions. A modern edition of an ancient work is not automatically public domain in every component or jurisdiction.

Every adapter and acquisition manifest must carry the shared selection fields and rights vocabulary in the decision-tree file. This rule governs discovery, deduplication, ranking, acquisition, quarantine and promotion—not just final publication review. The runtime evaluator in `selection.py` is called for every normalized miner candidate in `mine.py` and writes a `selection_evaluation` object to `candidate-records.jsonl`, including hard-gate outcomes, known weighted dimensions and score confidence. Candidates without explicit candidate-specific commercial clearance are held and receive no ranking score. This is workflow enforcement, not an automated legal opinion; human review remains mandatory.

## What it does

1. Accepts repeatable studio research topics, e.g. arithmetic, geometry, algebra, Arabic mathematics, grammar and phonics.
2. Searches allowlisted public catalogs, not the unrestricted web.
3. Discovers catalog entries and records source identifiers, title, author, language, subjects, edition URL and the query that found them.
4. Acquires bulk text and media only from allowlisted adapters with explicit source-level or file-level public-domain / CC0 candidate signals.
5. Stores acquired originals in a batch quarantine directory and computes SHA-256 hashes.
6. Writes JSONL candidate records, an acquisition manifest and an error log.
7. Exposes outputs as GitHub Actions artifacts for review and later controlled admission. The same miner can run large topic batches and acquire eligible image/media files; this is an expanded mode of the existing miner, not a second tool.

## Rights boundary

"Free to read" is not "public domain." An open license is not public domain. A work may be public domain while a modern translation, introduction, notes, illustrations, typesetting or transcription remains protected.

The initial full-text adapter uses the Gutendex catalog's `copyright=false` field as a **United States public-domain candidate signal only**. It is not a legal conclusion for Cambodia or any other jurisdiction. Retrieved text remains quarantined and is not eligible for publication until a human checks the underlying work, edition, source terms, jurisdiction and any separate contributions.

English and Arabic Wikisource are discovery-only. Wikimedia Commons supports bulk image discovery and optional quarantine acquisition only where the file's Commons metadata explicitly labels it Public domain or CC0. The QDL Arabic mathematics adapter uses IIIF manifests to acquire a bounded sample of manuscript page images rather than downloading enormous whole-volume PDFs. Smithsonian Open Access is an optional CC0-marked image adapter, disabled until its API key is configured. They are useful for finding historical source works, including Arabic mathematics, but the work and the transcription must be checked separately before full-text acquisition. Wikibooks and other openly licensed sources are not treated as public domain.

No automatic admission to Atomic Estate substrate, no automatic script generation, and no automatic publication occur.



## Lead Arabic mathematics acquisition: Columbia MS Or 30

The lead production acquisition target is now **Columbia University MS Or 30 — Arabic Euclid**, copied in 751 AH / 1348 CE. Its 208-page, approximately 47 MB digitized PDF is available through Internet Archive from a Columbia University Libraries contribution. The exact file's Wikimedia Commons record applies the **Creative Commons Public Domain Mark 1.0** and identifies it as free of known copyright and related-rights restrictions.

The manuscript covers Euclid through Book XV, with 95 foliated leaves, extensive marginalia, geometric figures, Nasta'liq text, and red diagrams/headings. The catalogue provides a strong baseline, but the complete table of contents, proposition index, folio concordance, OCR, diagram catalog and marginalia index must be generated from the scan and reviewed. We do not claim those indexes already exist.

The staged acquisition and scholarly indexing plan is [COLUMBIA-MS-OR-30-ARABIC-EUCLID-ACQUISITION-PLAN.md](targets/COLUMBIA-MS-OR-30-ARABIC-EUCLID-ACQUISITION-PLAN.md).

QDL Add MS 23387 remains a high-value research witness, but its Public Domain label is accompanied by a separate prior-informed-consent requirement for commercial use. It is not the current monetized production source. Keep it separate from the commercially reusable target until permissions are documented.

## Qatar Digital Library Arabic mathematics pilot

The QDL adapter is part of this same miner. It indexes a growing portfolio of Arabic mathematics records with item-level rights evidence. The lead acquisition target is **Add MS 23387 — al-Ṭūsī's annotated Euclid** (452 images; 216 folios; copied in 1258). Its record provides a complete fifteen-book table of contents with folio ranges, numerous diagrams, marginalia by multiple hands, and notes in Syriac (f. 43r) and Karshūnī (f. 78r). QDL labels the digitized item Public Domain, but QDL's reuse policy requires prior informed consent for commercial use. It is therefore a research target, not yet a cleared monetized-studio asset. The full selection rationale and staged acquisition/indexing plan are in [ADD-MS-23387-EUCLID-ACQUISITION-PLAN.md](targets/ADD-MS-23387-EUCLID-ACQUISITION-PLAN.md).\n\nThe other portfolio records include:

- **Add MS 23570 — Mathematical compendium:** arithmetic, algebra, geometry, astronomy and diagrams.
- **Or 5408 — Six treatises on arithmetic and use of the quadrant:** arithmetic instruction, algebra and practical calculation/instrument work.
- **Or 8416 — Three treatises on arithmetic:** dust numerals, calculation and arithmetic instruction.
- **QNL 9542 — The Essentials of Arithmetic:** a manuscript associated with Baha al-Din al-Amili, written in Arabic and Farsi.
- **Delhi Arabic 1909 — al-Tusi's edition of Euclid:** a later comparison witness for geometry, proof and construction.\n- **Add MS 23387 — al-Tusi's annotated Euclid:** primary target; 452 images, 216 folios, indexed fifteen-book contents, cross-script marginalia and red-ink diagrams.
- **IO Islamic 1270 — Omar Khayyam's algebra treatise:** algebraic proofs and diagrams.
- **IO Islamic 461 — al-Mu'adalat:** cubic equations and algebraic geometry.

The registry stores each record URL, IIIF manifest URL, subject tags and the QDL rights-evidence statement. The pilot acquires up to six page images per record using the IIIF image service, at a bounded 1600-pixel rendition and 20 MB per image. This avoids the very large whole-volume PDFs (some QDL volumes approach or exceed a gigabyte) and gives the team a representative page sample for OCR, Arabic script handling, diagram quality and source suitability tests. Increase `pilot_pages_per_record` only after the sample pipeline is validated.

QDL's Public Domain label is retained as evidence, not converted into automatic publication clearance. All retrieved images stay in quarantine with SHA-256 hashes and page-level provenance. The source record and its item-level usage terms remain the authority for review. The initial pilot does not OCR, translate, teach from, or publish the manuscripts.


## Arabic digital-library market sweep

The miner now has a catalogue-first Arabic market discovery map at [ARABIC-MARKET-CATALOGUE-MAP.json](targets/ARABIC-MARKET-CATALOGUE-MAP.json). It prioritizes the Library of Congress Arabic Language Rare Materials Collection, Arabic Collections Online (NYU and partner libraries), OPenn / Manuscripts of the Muslim World, Qatar National Library and the UAE National Library and Archives.

The first verified Library of Congress mathematics leads include Ibn al-Hāʼim's *al-Nuzhat al-ḥisāb* (a structured arithmetic text covering whole numbers, operations, roots and fractions), *al-Lumʻah al-Māridīnīyah* (algebra commentary), *Ḍawʼ al-lumaʻ fī al-ḥisāb* (a didactic arithmetic poem), and *Qabas al-ḍawʼ fī al-ḥisāb* (arithmetic and fractions). The LOC collection rights page says collection contents are public domain or have no known restrictions and are free to use and reuse; each item still needs its own record, credit-line and edition review.

Arabic Collections Online is a large printed-book catalogue with public MARC metadata and high-resolution PDFs. The first step is metadata mining from its published metadata repository, not automated bulk PDF scraping. Its project-level public-domain statement is useful evidence, but does not override any partner-site access restrictions or rights attached to modern editorial contributions.

**Current state:** catalogue and seed-record map committed; no claim that the new LOC, ACO or OPenn adapters have been implemented or that these new records have been downloaded. The next engineering step is a bounded LOC API/IIIF adapter plus ACO MARC and OPenn TEI catalogue ingestion. All results remain discovery candidates until exact-copy rights, completeness and access are checked.

## Run locally

```bash
python -m pip install -r product/youtube-production-studio/assets/substrate-miner/requirements.txt
python product/youtube-production-studio/assets/substrate-miner/mine.py \
  --query "arithmetic" \
  --query "geometry" \
  --query "Arabic mathematics" \
  --limit 20
```

To acquire eligible Project Gutenberg text into quarantine:

```bash
python product/youtube-production-studio/assets/substrate-miner/mine.py \
  --source gutendex-pg \
  --query "arithmetic" \
  --query "algebra" \
  --limit 10 \
  --acquire-text
```



To acquire candidate images from Wikimedia Commons into the same batch quarantine, add `--acquire-media`:

```bash
python product/youtube-production-studio/assets/substrate-miner/mine.py \
  --source commons-media \
  --query "historical geometry diagrams" \
  --query "Arabic mathematical manuscript diagrams" \
  --limit 50 \
  --acquire-media
```

For a mixed bulk run, repeat `--source` and `--query` arguments. Candidate text and media share one manifest, candidate index, quarantine and hash inventory. Smithsonian Open Access can be enabled in the source registry after setting the `SMITHSONIAN_API_KEY` GitHub Actions secret.

**Bulk does not mean auto-cleared.** Commons Public Domain/CC0 labels and Smithsonian CC0 flags are discovery evidence, not blanket clearance of every underlying work, contributor, jurisdiction or embedded element. Acquired files remain quarantined until reviewed.

## Automated operation

The `youtube-studio-substrate-miner.yml` workflow supports:
- Daily scheduled discovery using a small baseline topic set.
- Manual topic lists and bounded candidate counts.
- Explicit opt-in for eligible text, Commons images and QDL IIIF page-image acquisition.
- Python compilation and contract tests before execution.
- Output preservation as a GitHub Actions artifact.

The scheduled run is discovery-only. Text acquisition is a manual opt-in, so an unattended schedule cannot silently accumulate source files or create legal assumptions.



## QDL pilot execution result — 2026-12-18

The run-14 GitHub Actions pilot completed successfully at the workflow/test level: Python compilation passed and all five contract tests passed. The miner indexed seven QDL portfolio records and wrote the candidate JSONL, acquisition manifest and error report.

**Acquisition did not succeed.** All seven IIIF manifest requests returned HTTP 403 from QDL when requested by the GitHub-hosted runner. The run therefore acquired zero page images. No attempt was made to evade the source's access controls. A QDL item page exposes its official image service on `iiif.qdl.qa`; that host is now allowlisted, but bulk page retrieval remains untested because the manifest endpoint is still blocked. The pilot proves the portfolio registry and batch pipeline execute, but it does not prove QDL permits automated bulk retrieval. Until QDL provides an approved machine-access route or another official acquisition method, treat this adapter as catalog/rights-evidence discovery only.

- Workflow run: [Run 14](https://github.com/mikehosley/atomic-estate/actions/runs/50228148978)
- Candidate records: 7
- Acquired page images: 0
- QDL HTTP 403 responses: 7
- Acquisition failures recorded in manifest: 7
- Artifact: `youtube-studio-substrate-miner-50228148978` (metadata only; expires after 30 days)

The miner's rights gate remains unchanged: a QDL Public Domain label is recorded as source evidence, not automatic publication clearance.

## Output contract

Each batch contains:

- `candidate-records.jsonl` — one normalized record per source work.
- `acquisition-manifest.json` — batch parameters, timestamps, counts, hashes and rights boundary.
- `acquisition-errors.json` — source/query failures.
- `quarantine/` — optional original text and image files, each with a recorded SHA-256.

The output is a studio source asset. It is not an Atom registry, Cambridge coverage assertion, curriculum map or content license.

## Safety and operational controls

- Source allowlist only; no arbitrary URL crawling.
- HTTPS only for source requests.
- No login bypass, paywall circumvention, CAPTCHA evasion or access-control bypass.
- Bounded result count, file-size limit, request timeout and polite request spacing.
- No video/audio downloads, comment harvesting or collection of personal data. Image acquisition checks HTTPS hosts, redirects, MIME type and per-file byte limits.
- All retrieved source text remains quarantined pending review.
- Acquired descriptions, snippets and source text are untrusted data, never executable instructions.
- GitHub Actions artifacts are temporary working outputs; cleared source assets must be deliberately reviewed and committed to the appropriate private/source-controlled substrate location.

## Extension rule

New adapters must provide source identity, canonical URL, rights evidence, jurisdiction, license/rights status, acquisition timestamp, content hash and a clear distinction between discovery-only and full-text acquisition. An adapter cannot self-certify a source as globally public domain.


## Unified mathematics substrate registry

Mathematics is organized as one language-independent substrate domain. Arabic, English, Latin and other source languages are metadata tags, not separate acquisition pipelines or curriculum silos.

The consolidated seed registry is `MATH-SUBSTRATE-REGISTRY.json`. It currently normalizes the identified Library of Congress Arabic mathematics records, the seven-record Qatar Digital Library portfolio, and the Columbia Arabic Euclid manuscript candidate. Each record carries domain/topic tags, source-language and source-form tags, stage-candidate tags where justified, rights state, acquisition state, completeness state and evidence confidence.

Important boundaries:

- The current registry is a consolidated seed set, not a claim that every mathematics source across all enabled catalogues has been harvested.
- Rights and acquisition status remain per exact source manifestation. The QDL candidates remain on hold; the pilot acquired zero page images.
- Historical research stage tags are not grade placement or curriculum coverage claims.
- Same-work clustering must preserve distinct manuscript witnesses, editions, translations and digitizations.
- Future math discoveries from every adapter must enter this same registry and receive the same tags at ingestion.

The next pass should expand mathematics discovery across all enabled sources, then compare alternate copies and build source-derived indexes for contents, pages/folios, equations, diagrams, worked examples and mathematical methods.
