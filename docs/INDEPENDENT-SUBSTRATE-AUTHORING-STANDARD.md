# Independent Substrate Authoring Standard

**Authority:** ADR-AE2-002  
**Status:** ADOPTED as an authoring rule; retrospective corpus audit not yet complete.

## Purpose

Build a canonical knowledge system that stands on its own. External sources are evidence and optional research aids, not the system's structure or content authority.

## Canonical knowledge record

Each new or materially revised Atom must preserve the existing Atom ID contract and establish, in the repository's canonical record format:

- a precise, independently written statement or definition;
- domain and mathematical/factual classification;
- the truth basis: definition, derivation, proof, counterexample, observation, or authoritative factual evidence as appropriate;
- prerequisite Atom IDs, each with a necessity rationale;
- valid representations and transformations;
- known misconceptions, boundary cases and failure modes;
- observable mastery evidence;
- original pedagogy and assessment references where available;
- provenance and rights review state.

Do not add a new parallel identity system to carry these fields. Extend the existing canonical record or its established packet/metadata contract only after inspecting and testing the actual schema.

## Dependency rules

A prerequisite edge is a claim, not a guess based on textbook order, grade placement, or co-occurrence.

Every edge needs:
1. an existing source Atom ID;
2. an existing target Atom ID;
3. a typed relationship;
4. a short necessity rationale;
5. evidence or reviewer attribution;
6. a state: proposed, verified, rejected or held.

Do not infer an edge from lesson order alone. Cycles, dangling targets, self-edges and unsupported relationships must be surfaced by deterministic validation. Do not silently repair them by inventing IDs.

## Research references

External publications live in a separate research-reference register conforming to `canonical/schemas/research-reference.schema.json`. They may support historical context, fact-checking, independent cross-checking, pedagogical evidence or terminology. They do not become Atom parents, prerequisites, sequence authorities or lesson components.

A copyrighted reference may inform understanding of unprotected facts, concepts and methods. Do not copy protected wording, diagrams, original exercises, or distinctive selection and arrangement without a valid basis. A summary or paraphrase does not automatically prove independence.

## Original pedagogy

Explanations, worked examples, exercises, assessments, teacher procedures and learner interfaces are authored independently against Atom IDs. A source may prompt a research question; it does not supply the finished lesson by default.

## Mathematics review checklist

- Mathematical statement is correct and sufficiently scoped.
- Definitions are explicit and consistent.
- Derivation/proof is valid where required.
- Counterexamples and boundary conditions are checked.
- Prerequisites are necessary, sufficient for the stated task, and traceable.
- Multiple representations are mathematically equivalent where claimed.
- Misconceptions are anticipated and diagnosed.
- Mastery criteria measure understanding rather than exposure or task completion.
- Grade placement is developmentally and instructionally justified, not copied from a book's sequence.
- A second reviewer can reconstruct the reasoning without consulting the cited textbook.

## Retrospective audit

Existing Atom IDs and content are not bulk-rewritten by this standard. Audit existing records in small, verifiable batches. Classify each as independently supported, needs evidence, possible expression/arrangement dependency, rights unclear, or conflict. Preserve all source records and IDs; quarantine only through the existing exception process. Report counts and evidence. Do not claim the corpus is original or rights-cleared until that audit is complete.

## Vanishing-source test

Remove all external research references from a candidate release. The canonical graph, definitions, prerequisite rationale, mastery criteria and authored teaching operations must still be interpretable and usable. If not, the work is not yet an independent substrate.
