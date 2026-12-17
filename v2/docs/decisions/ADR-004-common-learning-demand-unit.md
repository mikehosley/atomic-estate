# ADR-004 — Common Measurement Unit for Cross-Framework Masterclass Coverage

**Date:** 2026-12-17  
**Status:** Proposed for owner adoption; no source curriculum records modified  
**Scope:** Cambridge, SCSA and Oxford standards-to-Masterclass measurement

## Problem

The estate reports different kinds of source objects as raw counts:
- 273 SCSA spine curriculum codes (Years 1–10 in the A11 crosswalk; the README labels the wider spine Years 1–12).
- 714 SCSA senior-secondary items across seven Years 11–12 courses.
- 581 Cambridge Primary English 0058 objectives.
- 627 Cambridge K–6 instructional atom records.
- 3,439 distinct atoms in the Grade 10–12 senior book, derived from 5,554 atom occurrences across 558 lessons.

These are not commensurate populations. A source code, course-list item, framework objective, instructional atom, lesson occurrence and distinct lesson atom are different entity types and granularities. Adding, dividing or comparing these counts as if they were equivalent creates a false coverage rate.

## Decision proposal

Adopt the **Learning Demand Atom (LDA)** as the common measurement unit for cross-framework Masterclass coverage.

An LDA is the smallest independently assessable knowledge, skill, understanding, process or performance demand that can be:
1. stated without losing its essential meaning;
2. evidenced in learner work or performance;
3. assigned an expected proficiency/complexity level;
4. distinguished from prerequisite support and contextual teaching material.

The LDA is an analytical measurement entity, not a replacement for any authority's standard, objective, outcome, course item or source record.

## Required structure

Each LDA must carry:
- stable LDA identifier and version;
- canonical demand statement in controlled wording;
- demand type (knowledge, language system, comprehension, interpretation, composition, oral communication, research, evaluation, metacognition, assessment/performance, or other controlled category);
- source authority, source profile, exact source record ID/code and source locator;
- year/stage/course/unit and jurisdiction;
- performance verb and object;
- conditions, text type, mode, audience/purpose and context where material;
- complexity/proficiency level and evidence threshold;
- prerequisite LDAs, if demonstrated;
- distinct-demand notes and exclusions;
- source evidence anchors and extraction confidence;
- human adjudication state.

Do not discard source wording. Keep verbatim or licensed source text in the authority ledger with rights controls; the LDA's normalized statement is a derived analytical representation with traceable provenance.

## Relationship model

Use many-to-many links:
- one source item may decompose into multiple LDAs;
- multiple source items may express the same LDA at different levels or contexts;
- one LDA may support another without satisfying it;
- one lesson atom may teach or assess an LDA but is not automatically the same entity.

Every relationship must be typed:
- exact/same demand;
- progressive/same demand at a different level;
- partial/overlapping demand;
- prerequisite/support;
- contextual application;
- distinct/non-equivalent.

No relationship may be inferred from shared vocabulary alone. No support edge counts as direct coverage.

## Fair measurement

Never use raw source-item counts as the denominator for comparative coverage.

Report at least four separate measures:
1. **Source inventory completeness:** source items extracted / source items expected, by authority profile and course.
2. **LDA extraction completeness:** eligible source items with reviewed LDA decomposition / eligible source items.
3. **Demand coverage:** unique required LDAs with at least one qualifying instructional and assessment pathway / unique required LDAs in the selected scope.
4. **Performance evidence:** LDAs for which a learner can produce evidence meeting the declared threshold / LDAs taught or targeted.

Stratify all rates by authority, year/stage, course, strand, demand type and complexity. Publish both counts and denominators. Deduplicate only at the LDA layer, preserving source-to-LDA multiplicity and provenance.

For the Masterclass, an LDA is covered only when it has:
- a valid source anchor;
- an instructional pathway;
- an assessment/evidence pathway;
- a declared proficiency threshold;
- an explicit progression position;
- no unresolved material gap that would invalidate the claim.

A lesson occurrence, textbook paragraph, vocabulary item or atom-to-standard link alone does not establish coverage.

## Rules for the 273 and 714 populations

- Treat the 273 SCSA spine codes and 714 senior course items as source inventories, not common-denominator units.
- Keep the seven senior course profiles distinct. Shared LDAs may be deduplicated for cross-course analysis but each course retains its own source relationship, level, context and assessment demand.
- Atomize the 273 spine items and the 714 senior items independently into LDAs, then compare their LDA sets.
- Report source-item-to-LDA expansion ratios and unique LDA counts. Do not assume one source item equals one LDA.
- Distinguish Year 10 P–10 curriculum from Years 11–12 course syllabuses.
- Oxford, Cambridge and SCSA remain independent authority ledgers. The LDA is a common analytical layer, not a merged authority.

## Acceptance gates

1. All 273 spine codes and 714 senior items have a reconciled, source-anchored inventory manifest.
2. The 714 items are classified by the seven actual course profiles and no course identity is lost.
3. Two reviewers independently decompose a stratified sample; inter-reviewer agreement and adjudication rules are reported.
4. Duplicate, near-duplicate, progressive and non-equivalent demands are distinguished.
5. Every LDA has traceable source anchors and a versioned decomposition decision.
6. A deterministic rerun produces the same inventory and decomposition outputs for the same source snapshot.
7. Only after these gates pass may the Masterclass publish comparable coverage percentages.

## Immediate consequence

The 273 and 714 counts cannot yet be compared as an educational coverage ratio. The next engineering task is to inventory and atomize the two populations into LDAs, beginning with a stratified pilot across every senior course and the SCSA spine's year/strand structure.
