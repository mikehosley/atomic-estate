# English Masterclass Studio Factory

**Purpose:** Convert approved Atomic Estate instructional stock into repeatable, traceable recording batches. The studio receives finished handoffs, not curriculum fragments or blank templates.

## Operating rule

The factory is the product-production system. The assembly line is the controlled sequence that turns source material into an approved studio packet. A packet must be complete before it enters the recording queue.

**Source → lesson design → script → storyboard → instructional/rights review → studio packet → recording → edit → media QA → release.**

No stage is inferred from the existence of a file. Each stage has an explicit state and evidence.

## Factory inputs

The factory may consume:
- Canonical Atom records and prerequisite links.
- Verified curriculum crosswalks and source locators.
- Approved containers with diagnostic probes, practice, routing and dosage.
- Approved lesson preambles, teacher-guide entries, calendar placement and student materials when present.
- Rights/provenance records for source text, illustrations, fonts, music, voice and other media.

It must preserve original Atom IDs and source paths. It must not mint parallel skill identities or silently rewrite source records.

## Factory outputs

Each lesson packet contains:
1. Stable lesson and grade identity.
2. Exact source inventory and version/hash references.
3. Learning intention and observable success criteria.
4. Full original narration, scene by scene.
5. On-screen text and visual direction.
6. Pronunciation and performance notes.
7. Learner response moments and exact answer/feedback key.
8. Teacher/learner non-video path.
9. Captions/transcript source.
10. Asset list with rights status.
11. Review signatures and release gates.
12. Recording slate and technical handoff.

## State machine

- SOURCE_INTAKE — candidate source material identified.
- CONTENT_ASSEMBLY — lesson structure and script being assembled.
- INSTRUCTIONAL_REVIEW — subject, pedagogy and assessment checks.
- RIGHTS_REVIEW — exact commercial use and media rights checked.
- STUDIO_READY — complete script/storyboard, approved content, cleared recording scope and no unresolved hard blockers.
- RECORDING — studio capture in progress.
- EDITING — edit, graphics, captions and sound assembly.
- MEDIA_QA — final technical and instructional checks.
- RELEASE_READY — all publication gates passed.
- RELEASED — exact version published.
- BLOCKED — one or more named hard blockers.

Only STUDIO_READY packets enter a recording batch. A packet may be recordable while the broader course remains in development; it may not be commercially released until the course and asset-level gates pass.

## Quality gates

- **Source integrity:** every instructional claim is traceable to an approved source record.
- **Curriculum integrity:** objective mapping is verified against the authoritative framework; no code is inferred from a title.
- **Instructional integrity:** lesson can be taught and assessed from the packet and linked materials.
- **Assessment integrity:** answer keys and pass criteria match the approved source.
- **Editorial integrity:** narration is original, age-appropriate, pronounceable and consistent with on-screen text.
- **Accessibility:** captions/transcript, readable visuals and a non-video path are present.
- **Rights integrity:** recording and commercial use are supported by exact rights evidence. No third-party media is assumed clear.
- **Technical handoff:** scene order, visual instructions, audio direction, file naming and recording notes are complete.

## Recording batch procedure

1. Run the packet validator.
2. Reject any packet not marked STUDIO_READY.
3. Generate a batch slate sorted by grade and lesson.
4. Record the exact packet version and source commit.
5. Capture each scene against its scene ID; record pickups against the same ID.
6. Return audio/video assets with checksums and performer/provider usage scope.
7. Run edit and media QA before release.

## First production packet

The WA1ELAP1 packet is the first concrete factory test. It is built from the existing Year 1 ELAP container, not from an invented curriculum outline. It teaches oral phoneme segmentation before print, preserves the source's probe and routing logic, and specifies the studio's exact narration, visual actions and response key.

The packet is a recording handoff, not a claim that audio/video has already been recorded or published. Its recording scope is original narration and original/simple studio graphics; third-party music, footage, fonts and stock imagery are excluded. The packet's explicit review and usage evidence controls whether it can be queued.

## Commands

From repository root:

```bash
python scripts/validate_english_studio_packets.py
python -m unittest tests.test_english_studio_packets -v
```

The validator checks packet completeness and hard blockers. It does not grant rights, judge instructional quality automatically, or create recording assets.
