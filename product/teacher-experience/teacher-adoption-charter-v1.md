# Teacher Adoption Experience — Product Charter v1

**Status:** Proposed product acceptance charter  
**Date:** 17 December 2026  
**Repository baseline:** `main` at `d619d00954de5addf8edc0610900aad26902ebf9`

## 1. Product thesis

Atomic Estate's instructional architecture is not the teacher experience.

The platform must absorb the complexity of Atoms, Packets, curriculum alignment, dependencies, progression, assessment, provenance and content selection. Teachers should encounter a clear, coherent and capable lesson-creation experience without needing to understand the underlying architecture or obtain human assistance.

The design ambition is the simplicity and coherence associated with Jony Ive-era Apple product design, applied to a sophisticated instructional system. This is a design direction, not a request to imitate Apple's visual identity.

**Core requirement:** instructional power underneath; effortless teacher agency on the surface.

## 2. Adoption is a system requirement

Teacher adoption is not a later marketing, training or support activity. It is a product and architecture acceptance condition.

A teacher who has never used the platform must be able to discover its purpose, create a useful lesson, understand the result, adapt it and save it without a guided demonstration or human intervention.

The teacher-facing product must not expose internal concepts such as Atom IDs, Packet schemas, registry structures, coupler syntax or metadata fields as prerequisites for ordinary lesson creation.

## 3. Two deliberately separate experiences

### 3.1 Internal instructional engine

The engine retains and uses the estate's existing models and canonical identities to resolve:

- learning intent and curriculum alignment;
- prerequisite skills and vertical progression;
- suitable mature Skills Bank Atoms and Packets;
- lesson structure, modeling, practice and assessment;
- content assets, variants and approved substitutions;
- provenance, validation and traceability.

Do not introduce a parallel skill identity or metadata model to implement this charter.

### 3.2 Teacher-facing experience

The teacher works in familiar instructional language and sees only the choices needed to make a good teaching decision.

The platform should guide, recommend and explain. It should not require teachers to understand why the underlying system made a particular structural decision.

## 4. Teacher agency and swappable content

Swappable content is an intentional feature and a primary adoption mechanism, not a complication to eliminate.

A stable learning intent may be served by multiple interchangeable content implementations: texts, examples, local or cultural contexts, case studies, activities, media and assessment prompts.

The teacher must be able to select or substitute suitable content while the platform preserves the underlying learning objective, prerequisite integrity, progression, assessment intent and traceability.

Where a substitution changes the instructional demand or invalidates an assessment, the platform must explain the consequence and offer a safe alternative. It must not silently pretend that all substitutions are equivalent.

Successful teacher adaptations should be eligible for review, reuse and accumulation in the knowledge base under existing governance.

## 5. First-session journey and OCR-first entry

The first-use experience must support more than one natural starting point. Do not force a teacher who already has source material to translate it into an abstract learning-goal form before the system can help.

### 5.1 Start from existing material

A substitute teacher or classroom teacher may begin with a textbook page, worksheet, handout, article, photograph or other teaching source.

The platform should support this practical flow:

1. Capture or upload the source material.
2. Run OCR and show the extracted text for quick correction where needed.
3. Generate a structured content package from the extracted material.
4. Prepare student handouts and the teacher-facing opening/preamble.
5. Present the package with clear provenance and any detected gaps or uncertainties.
6. Let the teacher review, adapt, save and use it.

The current operating model demonstrates the intended first-value pattern: OCR intake and content generation can produce handouts and an opening preamble in approximately five minutes. Treat that as a product performance target to measure in real use, not an unconditional service guarantee.

The preamble is a practical teacher-facing opening, not a dump of internal metadata. Handouts are ready-to-use student artifacts, not merely intermediate files.

### 5.2 Start from a learning goal

A teacher may instead begin by describing the learning goal in ordinary language or selecting a recommended goal. The platform then recommends an aligned lesson and suitable content choices.

### 5.3 First-session decisions

Whichever route the teacher chooses, the first-use experience should keep decisions small and understandable:

1. **Start:** use existing source material or express a learning goal.
2. **Set context:** choose class/grade, subject or course, and lesson duration where relevant.
3. **Review:** see the proposed lesson structure, its purpose and expected student learning.
4. **Make it relevant:** choose or substitute content, examples and activities appropriate to the students.
5. **Inspect:** preview the teacher-facing delivery guidance, student materials and assessment.
6. **Finish:** save, duplicate, adapt or return to the lesson without losing work.

Avoid turning this journey into a long setup wizard. Ask for information progressively, only when it is needed. Sensible defaults and a useful starting point should be available.

## 6. Teacher-facing quality bar

The experience must be:

- **Self-explanatory:** controls and next steps are understandable without a manual.
- **Progressive:** reveal complexity only when it helps the teacher make a decision.
- **Fast to first value:** lead to a genuinely usable lesson in the first session.
- **Coherent:** recommendations, previews and saved outputs behave consistently.
- **Flexible:** allow meaningful content and approach choices.
- **Trustworthy:** make learning intent, alignment and assessment visible in teacher language.
- **Recoverable:** explain errors, preserve work and provide a clear next action.
- **Accessible:** usable across common devices and by teachers with varied levels of technical confidence.

## 7. Minimum viable teacher dashboard

The launch dashboard should answer three questions immediately:

1. What can I do here?
2. Where do I start?
3. What have I already created?

The initial dashboard should prioritize:
- clear starting actions for both OCR/source-material intake and lesson creation from a learning goal;
- recent and saved lessons;
- a simple way to resume unfinished work;
- relevant class/course context;
- a discoverable route to adapting or reusing a lesson.

Do not make the dashboard an administrative control panel for the internal estate.

## 8. Launch acceptance tests

A release is not teacher-ready merely because the lesson engine can generate a structurally valid lesson.

### Unassisted first-use test

Give a teacher unfamiliar with Atomic Estate access to the product with no live coaching, walkthrough or hand-holding.

Test both entry routes with representative teachers:
- source-material/OCR-first intake;
- learning-goal-first lesson creation.

Pass conditions:
- They can identify a suitable starting action without explanation.
- They can complete their chosen route and save a usable lesson package.
- They can explain in their own words what students are expected to learn.
- They can identify and change at least one content or activity choice.
- They can preview the result and locate it again.
- They do not need to know internal Atomic Estate terminology.

For the OCR-first route, also measure extraction correction burden, time to first usable handouts and preamble, source traceability, and whether OCR errors materially distort the instructional content.

Observe hesitation, backtracking, abandoned steps, misunderstood labels and requests for help. These are product defects to fix, not teacher failures.

### Instructional integrity test

For the same journey, verify behind the interface that:
- the learning intent remains stable and traceable;
- selected skills and curriculum relationships resolve against existing canonical records;
- substitutions preserve or explicitly disclose changes to instructional intent;
- OCR extraction errors are visible and do not silently become authoritative source facts;
- assessment remains aligned with the intended learning;
- saved lessons can be reopened and adapted without identity or provenance loss.

### Suggested launch measures

Track:
- time to first usable lesson package;
- OCR correction time and extraction quality;
- time to usable handouts and preamble;
- first-session completion rate;
- percentage of first-use sessions completed without assistance;
- successful save and later retrieval;
- repeat lesson creation;
- content substitution and adaptation rates;
- lesson reuse;
- points of hesitation, abandonment and support requests.

Set numeric targets after observing representative teachers using a working prototype. Do not invent baseline conversion rates before testing.

**Integration architecture:** See [End-to-End Instructional Production Architecture v1](end-to-end-instructional-production-architecture-v1.md) for the shared source/OCR, Atom/Packet, curriculum mapping, lesson assembly, teacher delivery and governed-improvement contract. This charter defines the teacher-adoption acceptance requirements; the integration architecture defines how those requirements converge on the canonical substrate.

## 9. Engineering sequence

1. Map the existing lesson-generation, OCR-intake and teacher-facing artifact paths already held in the repository.
2. Identify which existing services, schemas and assets can support both first-session routes without a second identity model.
3. Produce a low-fidelity interaction flow and screen inventory.
4. Build one complete vertical slice around the highest-value current workflow, including OCR intake where supported: source → OCR → content package → handouts/preamble → review/adapt → save → reopen.
5. Test it with unfamiliar teachers and revise from observed behavior.
6. Expand only after the vertical slice demonstrates both independent usability and instructional integrity.

This is a forward product constraint. It does not pause or displace current substrate, Atom/Packet, Skills Bank or senior-mapping engineering.

## 10. Explicit non-goals

This charter does not authorize:
- replacing the existing Atom or Packet model;
- creating a parallel skill identity or metadata system;
- hiding material instructional limitations from teachers;
- forcing a single content implementation for a learning objective;
- building a large feature-rich dashboard before validating the first-use journey;
- treating lesson generation alone as evidence of teacher adoption;
- treating OCR output as verified source truth without an opportunity to inspect or correct it.

## 11. Governing acceptance statement

**A teacher should be able to start from existing material or a learning goal, create, adapt, understand, save and reuse a sound lesson without human onboarding and without learning the internal architecture. The system must preserve instructional integrity while giving the teacher meaningful control over content and delivery.**

If that is not true in an observed first-use test, the teacher-facing product is not ready for launch.
