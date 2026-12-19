# Primary Acquisition Target: Add MS 23387 — al-Ṭūsī's Annotated Euclid

**Status:** Selected as research target; indexed; commercial-use hold; acquisition pending transport and permissions validation  
**Holding institution:** British Library, Oriental Manuscripts  
**Digital host:** Qatar Digital Library (QDL)  
**QDL shelfmark:** Add MS 23387  
**Record:** https://qdl.qa/en/archive/81055/vdc_100023486658.0x000001  
**IIIF manifest:** https://www.qdl.qa/en/iiif/81055/vdc_100022599883.0x000001/manifest  
**Images:** 452  
**Extent:** 216 folios plus preliminaries and binding views  
**Copy colophon:** 21 April 1258  
**Edition completion:** 10 December 1248  
**QDL usage label:** Public Domain

## Why this is the lead volume

This is the best first acquisition target in the current QDL Arabic mathematics portfolio because it combines:

1. A substantial, complete mathematical work: all fifteen books of Euclid's Elements in Naṣīr al-Dīn al-Ṭūsī's annotated Arabic edition.
2. A catalogue-supplied table of contents with book-by-book folio ranges.
3. A digitized sequence of 452 images, large enough to build a serious page-level corpus.
4. Numerous mathematical diagrams, including rubricated headings and red-ink diagram work.
5. Marginalia by multiple hands, including a Syriac note on f. 43r and a Karshūnī note on f. 78r.
6. A transcribed colophon and documented copy date, allowing us to separate the date of al-Ṭūsī's edition from the date of this surviving copy.
7. QDL's explicit Public Domain usage statement for the digitized item.

This is richer than the later Delhi Arabic 1909 copy for the first corpus build. Delhi Arabic 1909 remains a comparison witness, not the primary acquisition target.

## Indexed table of contents

| Book | Arabic heading | Folios |
|---:|---|---|
| 1 | المقالة الأولى | 2v–38r |
| 2 | المقالة الثانية | 38r–48r |
| 3 | المقالة الثالثة | 48r–66v |
| 4 | المقالة الرابعة | 66v–77v |
| 5 | المقالة الخامسة | 77v–89v |
| 6 | المقالة السادسة | 89v–107r |
| 7 | المقالة السابعة | 107r–117v |
| 8 | المقالة الثامنة | 117v–126r |
| 9 | المقالة التاسعة | 126r–134r |
| 10 | المقالة العاشرة | 134r–163v |
| 11 | المقالة الحادية عاشر | 163v–182r |
| 12 | المقالة الثانية عاشر | 182r–194v |
| 13 | المقالة الثالثة عاشر | 194v–208r |
| 14 | المقالة الرابعة عاشر | 208r–214r |
| 15 | المقالة الخامسة عاشر | 214r–216v |

Books 14 and 15 are identified in the catalogue as not originally written by Euclid; al-Ṭūsī attributes them to Hypsicles. Do not flatten that distinction in the index.

## Annotation and codicology index

- **Marginalia:** numerous notes by multiple hands.
- **Cross-script evidence:** Syriac note, f. 43r; Karshūnī note, f. 78r.
- **Diagrams:** numerous; red ink and rubricated headings/overlinings.
- **Seals:** folios 2r, 4r, 38r, 48r, 66v, 77v, 89v, 107r, 117v, 126r, 134r, 163v, 182r, 194r, 194v, 208r, 214r and 216r.
- **Colophon:** edition completion and copy completion are separately transcribed in QDL's record.
- **Physical description:** paper codex, Naskh script, 17 lines per page; Morocco-leather Islamic binding.

These features must become searchable metadata, not be buried in a prose description.

## Acquisition strategy: complete volume, staged safely

**Stage 1 — Manifest inventory**
- Retrieve the IIIF manifest through the official QDL route.
- Normalize all canvases, image service IDs, page labels, sequence positions and dimensions.
- Persist a complete 452-image page inventory before any bulk download.
- Compare manifest labels against QDL's folio index and record any missing or duplicated pages.

**Stage 2 — Representative transport pilot**
Test a small, deliberately varied set:
- cover and title page;
- ordinary text page;
- geometry diagram page;
- f. 43r (Syriac marginal note);
- f. 78r (Karshūnī marginal note);
- a Book X page;
- final folio and colophon.

Use the official IIIF image service, preserve the highest practical source resolution, and record MIME type, byte count, dimensions, response status and SHA-256. Keep all images quarantined.

**Stage 3 — Full-volume acquisition**
Only after the pilot proves the official route works:
- acquire the full 452-image sequence in bounded, resumable batches;
- checkpoint each batch;
- retry transient failures with backoff;
- never evade a 403, login, rate limit or other access control;
- record missing images explicitly rather than silently skipping them.

**Stage 4 — Build the scholarly asset package**
For every page:
- original image and SHA-256;
- stable QDL record URL, IIIF canvas ID, folio label and sequence number;
- OCR/transcription candidate with confidence and script/language tags;
- diagram regions with coordinates and links to the source page;
- marginalia regions, hand distinctions where supportable, and script/language labels;
- review state and reviewer evidence.

**Stage 5 — Build the usable mathematics index**
- Folio → Book → definition/proposition/problem/construction → diagram.
- Transcribe Arabic proposition headings and incipits.
- Crosswalk propositions to a trusted independent Euclid reference edition, preserving numbering differences.
- Separate al-Ṭūsī's editorial interventions from the underlying Euclidean text where the manuscript and scholarly references support that distinction.
- Produce a searchable index, not an unverified machine translation.

## What the volume can power

- A source-grounded geometry knowledge base.
- A proposition and construction index for lesson planning.
- Diagram-first instructional assets and proof animations reconstructed from reviewed source geometry.
- A historical Arabic mathematics module.
- A study of mathematical terminology across Arabic, Syriac and Karshūnī annotations.
- A manuscript evidence layer for comparing different witnesses of al-Ṭūsī's edition.
- A reusable source package for the YouTube Production Studio and Atomic Estate curriculum research.

## Rights and publication boundary — commercial-use hold

QDL labels this item Public Domain at the item/page level. That is evidence that QDL believes the content is in the public domain in most territories; it is **not a blanket commercial-use authorization**. QDL's Copyright & Ethical Terms of Reuse policy says prior informed consent from QDL, host institutions/contributing third parties and traditional custodians is required for commercial use of all or part of these materials. See https://www.qdl.qa/en/copyright-ethical-terms-reuse.

Therefore this manuscript is approved as a research/discovery target, not yet as a monetized studio asset. Do not place its page images, QDL-supplied metadata, derivative transcriptions or crops into the commercial production pool until the required written consent is obtained and archived, or an independently cleared source for the same public-domain mathematical content is found. Separate modern catalog prose, editorial contributions, translations and transcriptions remain excluded unless separately cleared. No automatic Atom admission, lesson generation or publication.

## Current technical status

- QDL catalogue record and item-level rights label: verified.
- 452-image sequence and IIIF manifest URL: identified in the official record.
- Page-level contents and annotation profile: indexed from QDL's catalogue description.
- One QDL IIIF image has rendered through the browser.
- GitHub-hosted bulk acquisition: **not yet proven**. Earlier runner requests to QDL IIIF manifests returned HTTP 403. This plan does not treat browser rendering as proof of automated bulk access.
- Next technical gate: test one direct image URL from this exact Add MS 23387 record on the GitHub runner. If blocked, stop and seek an approved QDL/holding-institution access route or a separately authorized mirror.

## Primary catalogue evidence

- QDL item and full record: https://qdl.qa/en/archive/81055/vdc_100023486658.0x000050
- QDL manifest: https://www.qdl.qa/en/iiif/81055/vdc_100022599883.0x000001/manifest
- QDL's item page supplies the 15-book contents, folio ranges, copy and edition dates, marginalia, scripts, diagrams, physical description, 452-image count and Public Domain usage statement.
