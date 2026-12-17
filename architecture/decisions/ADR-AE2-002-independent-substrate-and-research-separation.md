# ADR-AE2-002 — Independent substrate; external research is non-authoritative

**Status:** ADOPTED  
**Date:** 2026-12-17  
**Scope:** Atomic Estate 2.0 architecture; additive to the existing Atom-ID and ASB-PACKET-1 contracts.

## Decision

The canonical substrate is an independently authored, internally coherent body of knowledge. External books, standards, articles, videos and other publications may inform research and verification, but they are not the substrate and must not determine its identity, sequencing, prerequisite graph, or canonical expression.

This decision corrects a category error: summarizing or distilling a copyrighted textbook does not make the textbook's selection, arrangement, sequencing, framing or assumptions independently authored.

## Layer boundaries

1. **Substrate — canonical knowledge.** Existing Atom IDs remain the only canonical knowledge identities. The content and relationships must be independently specified, mathematically or factually correct, and explainable without requiring an external book to exist.
2. **Pedagogy and operations.** Explanations, examples, exercises, assessments, teacher procedures and learner-facing sequences are authored as original work against existing Atom IDs. They are validated for correctness, prerequisite sufficiency, developmental appropriateness, accessibility and classroom usability.
3. **Research and verification register.** External works are optional evidence and context. Each reference is separately identified with bibliographic provenance, rights/licensing status, influence type, verification details and review state. It is not an Atom, parent, prerequisite, lesson, or curriculum component.
4. **Governance.** Existing governance contracts enforce identity and provenance separation. This ADR does not create a parallel Atom registry or change any existing Atom ID.

## Required invariants

- Existing Atom IDs are preserved exactly; no Atom ID is minted, renamed or re-keyed by this decision.
- External reference identifiers must never be placed in Atom identity fields or internal parent/prerequisite fields.
- External references are linked through a separate `research_refs` collection or register.
- Research influence is explicit: `historical_context`, `fact_check`, `independent_cross_check`, `pedagogical_evidence`, `terminology`, or `other`.
- Copyright status is recorded accurately. `copyrighted` is not a prohibition on learning facts or ideas; it is a warning that protected expression, original exercises, diagrams, and creative selection/arrangement must not be copied.
- The system must remain intelligible and operational if every external research reference is removed.
- No source-derived sequence or dependency is adopted merely because it appears in a publication. Each dependency must be justified from the knowledge itself and independently reviewed.
- A citation is not proof of correctness, permission, or independent authorship.

## Mathematics-specific authoring test

For every mathematical Atom or relationship, reviewers must be able to answer independently:
- What is the mathematical object, statement, operation or relationship?
- What makes it true? Is a definition, derivation, proof, counterexample or authoritative factual basis available?
- Which prior concepts are genuinely necessary, and why?
- Which representations are valid, and what do they reveal or obscure?
- What misconceptions or invalid generalizations must be detected?
- What observable evidence demonstrates understanding or mastery?

A curriculum framework may provide an external alignment target. It does not replace the mathematical dependency graph or become the source of mathematical truth.

## Acceptance and release

A record fails the provenance gate if it relies on copied protected expression, has unresolved authorship, uses an external publication as an internal prerequisite identity, or cannot state its independently justified knowledge and dependency basis. Uncertain cases are held for review; they are not silently accepted or discarded.

This ADR is an architecture rule. It does not claim that existing corpus records have already passed a retrospective originality or rights audit. Existing records retain their IDs and are subject to a separately evidenced audit.
