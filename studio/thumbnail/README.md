# Thumbnail Station

The Thumbnail Station is a production station inside the Atomic Estate media factory. It converts a cleared lesson or volume packet into a consistent, reviewable, rights-traceable thumbnail asset.

Every video/lesson asset gets a thumbnail job record, design brief, versioned exports and review state.

## Inputs
- Exact lesson/volume packet ID and version.
- Approved lesson title, grade, subject, learning outcome and episode number.
- Approved brand kit and current series visual language.
- Source-safe visual concept: original illustration, original graphic, or licensed asset with evidence.
- Distribution destination and its current image dimensions/constraints.

## Outputs
- Thumbnail brief and immutable job ID.
- One primary composition plus optional controlled A/B variants.
- Editable source/project file and final PNG/JPEG export.
- Asset manifest with provenance, creator/provider, usage scope, license evidence and SHA-256.
- QA record: dimensions, legibility at mobile scale, contrast, crop/safe-zone check, factual accuracy, brand consistency and rights status.
- Versioned handoff linked to the matching video packet and production batch.

## Default design standard
- Primary YouTube canvas: 1280 × 720, 16:9.
- One dominant focal subject or visual metaphor.
- One short headline, normally 2–5 words; avoid repeating the full lesson title.
- Strong foreground/background separation and legibility at small display size.
- Keep essential text and faces/objects away from edge crops.
- No fake interface elements, fabricated results, misleading before/after claims or sensationalized learner outcomes.
- Do not expose learner names, faces, work samples or personal information without documented consent. Default is no identifiable learners.
- Do not use copyrighted book covers, publisher artwork, characters, screenshots or stock images without documented commercial-use rights.
- Use original artwork/graphics by default. Record AI-art provenance and usage terms; do not imitate living artists or protected character/brand identities.

## Job lifecycle
DRAFT → DESIGN_REVIEW → RIGHTS_REVIEW → APPROVED → RENDERED → QA_PASSED → ATTACHED_TO_VIDEO

Any unresolved rights, privacy, factual or brand blocker moves the job to BLOCKED. A thumbnail cannot become approved just because it renders.

## Variant testing
Variants must test one meaningful design difference at a time, such as headline wording or focal composition. Preserve the same factual claim and lesson identity. Store the variant hypothesis and eventual performance data; do not call a winner without measured results.

## Station checklist
1. Confirm the linked video packet is STUDIO_READY or in production and pin its version.
2. Draft the brief from the actual lesson objective, not a guessed topic.
3. Check brand and factual accuracy.
4. Confirm every visual asset's commercial rights and privacy scope.
5. Render requested variants.
6. Review at full size and mobile-size preview.
7. Run technical and content QA.
8. Attach approved export and source project to the matching video packet.
9. Record hashes and handoff.

## Station boundary
This station manages briefs, jobs, review, validation and handoff. Rendering is performed by the studio's approved original-art/graphics pipeline. It does not silently fetch or embed unlicensed images, and it does not claim a rendered thumbnail exists until the actual file is returned and hashed.
