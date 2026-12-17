# Masterclass Monetization and Video-Production Readiness

**Status:** Production preparation specification — v1  
**Product:** Atomic Estate K–12 English Masterclass  
**Purpose:** Make approved instructional assets commercially packageable and ready for video production without confusing preparation with completed production or legal clearance.

## 1. Product definition

The product is a standards-traceable K–12 English learning system. The Masterclass is its instructional method and production specification. The video series is one delivery format, not the whole product.

Core reusable assets include atomic skills and prerequisites, curriculum crosswalks, lesson sequences and preambles, teacher guides, student materials, assessments, video scripts, storyboards, media, interactions and learner evidence. The system must remain usable without video; video reinforces the lesson rather than replacing essential instruction or assessment.

## 2. Monetization stages and release gates

### Stage 0 — Asset inventory and ownership
- Canonical asset inventory with stable IDs, grade, strand, lesson, version and source path.
- Ownership and contributor register for every asset.
- Third-party source, quotation, image, font, music, voice and media register.
- Written permission or valid licence for every non-original element used commercially.
- Separate public references from proprietary authored content.
- Brand and name clearance before launch.

**Gate:** No asset enters a commercial package until provenance and rights status are recorded. Unresolved rights are a hard exclusion.

### Stage 1 — Instructional product readiness
- Approved lesson preamble and teacher-guide entry.
- Verified curriculum mapping with source locator.
- Student task/material and teacher delivery instructions.
- Checked examples, answers and assessment criteria.
- Prerequisite and remediation pathway.
- Accessibility and multilingual support plan.
- Independent subject and editorial review.

**Gate:** A qualified teacher who did not author the lesson can teach and assess it. Missing components are explicit blockers.

### Stage 2 — Pilot package
- Representative lesson per intended grade band, selected by evidence.
- Complete learner and teacher package.
- Video prototype and non-video equivalent.
- Pilot observation protocol, learner feedback and teacher usability review.
- Success measures defined before the pilot.
- Documented revisions and re-test.

**Gate:** Actual pilot evidence supports usability and instructional quality. Synthetic data and author opinion are not pilot evidence.

### Stage 3 — Commercial packaging
Potential offers, subject to market validation:
- Individual learner subscription or course purchase.
- Family or multi-learner access.
- School or classroom licence.
- Teacher professional-learning or implementation package.
- Institutional or territory licence.
- Content/API or platform partnership.

No price, demand, conversion rate, market size or revenue forecast is asserted here. Validate willingness to pay, support cost, payment methods, tax, consumer rules, privacy, refunds and licence enforceability before selecting prices or tiers.

Every offer defines the buyer and authorized users; content and grade access; term, renewal and cancellation; download and redistribution permissions; support and update commitments; data collected and retention; accessibility; territory and sublicensing; and refund and service-continuity terms.

### Stage 4 — Video production readiness
A lesson is video-ready only when its production packet passes Section 4. A completed script alone is not enough.

### Stage 5 — Release and operations
Require versioned release and rollback, device and playback QA, captions and audio checks, correction/takedown workflow, learner support, privacy/security, data-minimized analytics, onboarding, release notes and change history.

## 3. Commercial asset register

Maintain one record per deliverable with these fields:

| Field | Requirement |
|---|---|
| Asset ID | Stable unique identifier |
| Asset type | Atom, block, lesson, guide, handout, assessment, script, video, audio, image or rubric |
| Grade/course | Explicit grade and course route |
| Lesson identity | Unit and lesson ID |
| Source links | Preamble, standards, calendar and linked assets |
| Version | Immutable version or commit reference |
| Owner | Rights-holding entity / contributor |
| Rights status | Original, licensed, permission pending, restricted or excluded |
| Review status | Draft, subject review, editorial review, approved or blocked |
| Instructional status | Not assessed, in development, pilot or validated |
| Production status | Not scripted, script draft, storyboard, ready to record, recorded, edited, QA or released |
| Commercial status | Internal, pilot-cleared, licensable, restricted or withdrawn |
| Open gaps | Named blocker IDs |

Do not collapse instructional approval, rights clearance, production readiness and commercial release into one status.

## 4. Video production packet — mandatory lesson handoff

Each video-ready lesson contains:

### A. Editorial brief
- Grade, lesson ID and title.
- Target learner and assumed prior knowledge.
- One primary learning intention and observable success criteria.
- Exact curriculum mapping and source.
- Intended duration range, if approved.
- Tone, vocabulary level and accessibility requirements.
- Link to full teacher guide and learner materials.

### B. Script
- Original narration, scene by scene.
- Pronunciation notes for names and technical terms.
- On-screen text checked separately from narration.
- Host instructions and pauses.
- Questions requiring learner response.
- Correct answers, explanations and feedback.
- Separation of spoken and written tasks.
- Sources and rights notes for factual claims.

### C. Storyboard and visual direction
For each scene: scene number and purpose; visual description and composition; character/action or diagram specification; exact on-screen text; narration segment; animation instruction; timing estimate; asset IDs and rights status; caption/transcript text; accessibility description.

### D. Learning interaction
- Retrieval question.
- Guided check.
- Independent response or task.
- Feedback for correct, incomplete and incorrect responses.
- Transfer/application prompt.
- Exit check.
- Scoring criteria and answer key.
- Non-video alternative for every essential learning activity.

### E. Technical and rights handoff
- Aspect ratio and resolution target.
- Frame rate and audio specification.
- Voice talent or synthetic voice permission and usage scope.
- Music, image, font, footage and illustration rights.
- Caption file and transcript.
- Source project files and export naming.
- Version, checksum and approval record.
- No third-party media until commercial rights are confirmed.

## 5. Production workflow

1. **Select:** choose a lesson whose instructional and rights status permit production.
2. **Lock:** freeze the lesson content version and record its commit/version.
3. **Script:** derive narration and scenes from the approved guide and learner materials.
4. **Review:** subject, pedagogy, language, accessibility and rights review.
5. **Storyboard:** approve scene-by-scene visuals before animation or recording.
6. **Record/generate:** create voice and visual assets under documented usage rights.
7. **Edit:** assemble picture, sound, captions, transcript and interactions.
8. **QA:** check factual accuracy, pronunciation, timing, legibility, sound, captions, mobile playback and answer feedback.
9. **Pilot:** test with intended learners and teachers; capture actual evidence.
10. **Release:** publish only the approved version; retain source files and rollback path.

## 6. Video acceptance checklist

A video is not READY unless it teaches the approved lesson intention; claims, examples and answers are checked; it introduces no unapproved objectives; on-screen text is accurate and readable; narration is intelligible and synchronized; captions and transcript are complete; visuals clarify rather than distract; questions have correct keys and feedback; response time is adequate; a text/non-video pathway exists; commercial rights are cleared for intended territories and media; editable source project and final export are archived; and a reviewer signs off the exact version.

## 7. Measurement and learner progress

Measure separately:
- Exposure: lesson/video opened and meaningful playback.
- Participation: task attempted.
- Evidence: response or work sample captured.
- Judgement: evidence evaluated against an approved criterion.
- Progress: change across comparable evidence over time.
- Completion: defined course requirements met.

Views, watch time, clicks, attendance and task completion are not mastery. Do not infer learning from engagement metrics alone. Use the six Masterclass states: Not observed, Not yet attempted, Attempted, Developing, Demonstrated and Review required. Judgements require dated evidence and criteria. Identifiable learner records do not belong in the public repository.

## 8. Launch readiness dashboard

Use these controlled statuses:
- INVENTORY — assets identified; provenance incomplete.
- RIGHTS_BLOCKED — commercial rights unresolved.
- INSTRUCTIONAL_BLOCKED — lesson or assessment not approved.
- PILOT_READY — instructional and rights gates passed for a controlled pilot.
- PILOT_REVIEW — pilot evidence being assessed.
- VIDEO_PACKET_READY — full production handoff approved.
- PRODUCTION — recording/editing underway.
- VIDEO_QA — final media under acceptance testing.
- COMMERCIAL_READY — instructional, rights, technical, operational and commercial terms approved.
- RELEASED — version actually published and support process active.

A stage is earned by evidence, not by the existence of a folder or document.

## 9. Current repository facts and limitations

The repository README reports 627 Cambridge Primary English atomic records; 180 baseline Cambridge objective codes checked against a 581-objective framework, with the rebuilt map reporting 458 covered-verified and 123 carried-supplemental; 273 SCSA Years 1–12 curriculum codes, with Years 1–10 reported verified; and 558 senior lessons decomposed into 5,554 atom occurrences and 3,439 distinct atoms.

The same README identifies senior Years 11–12 mapping to verified course lists as a gap, incomplete Year 10 senior containers, and the Cambridge Lower Secondary source framework as not held. Kindergarten coverage is reported complete against the identified SCSA Kindergarten list.

These are repository-reported facts and must be rechecked against underlying manifests before external sales claims. They do not establish that thirteen complete teacher guides, video packets, classroom validations, rights clearances or commercial offers exist.

## 10. Immediate production priorities

1. Build the canonical asset register from actual manifests and files.
2. Reconcile all thirteen grade bands against actual preambles, calendars, learner materials and assessments.
3. Close or isolate senior mapping, Year 10 container and Cambridge Lower Secondary source gaps.
4. Create a reusable script/storyboard/video-packet generator driven by approved lesson records.
5. Select representative pilot lessons only after instructional and rights gates pass.
6. Prepare licence and packaging options; do not set prices without customer and cost evidence.
7. Run a real pilot and record evidence before making effectiveness claims.

**Release rule:** the Masterclass is monetization-prepared when each sellable unit has a traceable instructional asset, documented rights, a defined licence and delivery model, and a repeatable video-production packet. It is commercially ready only after validation, operational and legal gates are passed.
