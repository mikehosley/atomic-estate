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

## 5. First-session journey

The first-session experience should lead a new teacher through a small number of understandable decisions:

1. **Orient:** understand what the platform helps them accomplish and where to begin.
2. **Set context:** choose class/grade, subject or course, and lesson duration where relevant.
3. **Express intent:** describe the learning goal in ordinary teacher language or select a recommended goal.
4. **Review a recommendation:** see a proposed lesson structure, its purpose and the expected student learning.
5. **Make it relevant:** choose or substitute content, examples and activities appropriate to their students.
6. **Inspect:** preview the lesson and its teacher-facing delivery guidance, student materials and assessment.
7. **Finish:** save, duplicate, adapt or return to the lesson without losing work.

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
- a clear primary action to create a lesson;
- recent and saved lessons;
- a simple way to resume unfinished work;
- relevant class/course context;
- a discoverable route to adapting or reusing a lesson.

Do not make the dashboard an administrative control panel for the internal estate.

## 8. Launch acceptance tests

A release is not teacher-ready merely because the lesson engine can generate a structurally valid lesson.

### Unassisted first-use test

Give a teacher unfamiliar with Atomic Estate access to the product with no live coaching, walkthrough or hand-holding.

Pass conditions:
- They can identify the primary action without explanation.
- They can create and save a usable lesson.
- They can explain in their own words what students are expected to learn.
- They can identify and change at least one content or activity choice.
- They can preview the resulting lesson and locate it again.
- They do not need to know internal Atomic Estate terminology.

Observe hesitation, backtracking, abandoned steps, misunderstood labels and requests for help. These are product defects to fix, not teacher failures.

### Instructional integrity test

For the same journey, verify behind the interface that:
- the learning intent remains stable and traceable;
- selected skills and curriculum relationships resolve against existing canonical records;
- substitutions preserve or explicitly disclose changes to instructional intent;
- assessment remains aligned with the intended learning;
- saved lessons can be reopened and adapted without identity or provenance loss.

### Suggested launch measures

Track:
- time to first usable lesson;
- first-session completion rate;
- percentage of first-use sessions completed without assistance;
- successful save and later retrieval;
- repeat lesson creation;
- content substitution and adaptation rates;
- lesson reuse;
- points of hesitation, abandonment and support requests.

Set numeric targets after observing representative teachers using a working prototype. Do not invent baseline conversion rates before testing.

## 9. Engineering sequence

1. Map the existing lesson-generation path and teacher-facing artifacts already held in the repository.
2. Identify which existing services, schemas and assets can support the first-session journey without a second identity model.
3. Produce a low-fidelity interaction flow and screen inventory.
4. Build one complete vertical slice: dashboard → intent → recommendation → content choice → preview → save → reopen.
5. Test it with unfamiliar teachers and revise from observed behavior.
6. Expand only after the vertical slice demonstrates both independent usability and instructional integrity.

## 10. Explicit non-goals

This charter does not authorize:
- replacing the existing Atom or Packet model;
- creating a parallel skill identity or metadata system;
- hiding material instructional limitations from teachers;
- forcing a single content implementation for a learning objective;
- building a large feature-rich dashboard before validating the first-use journey;
- treating lesson generation alone as evidence of teacher adoption.

## 11. Governing acceptance statement

**A teacher should be able to create, adapt, understand, save and reuse a sound lesson without human onboarding and without learning the internal architecture. The system must preserve instructional integrity while giving the teacher meaningful control over content and delivery.**

If that is not true in an observed first-use test, the teacher-facing product is not ready for launch.
