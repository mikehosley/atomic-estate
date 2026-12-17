# AE2-GITHUB-SOURCE-001 — GitHub source-of-truth and retrieval contract

**Status:** Adopted operating rule  
**Applies to:** Atomic Estate 2.0 engineering, repository-backed source queries, tests, evidence and decisions  
**Repository:** `mikehosley/atomic-estate`

## 1. Authority

GitHub is the authoritative store for the Atomic Estate artifacts that are intentionally held in the repository: standards, schemas, code, manifests, indexes, test fixtures, engineering decisions, documentation, CI evidence and release history.

This rule does not move the private source library, licensed source collections, learner records, student work, marks, voice recordings or other protected records into a public repository. Those remain in approved storage with repository-side references and integrity metadata where appropriate.

The repository is authoritative only for the material it actually contains. A repository query must never be described as a search of private Drive, local files or other connected stores unless those stores were separately queried.

## 2. Retrieval identity

Every material repository-backed answer must establish:

- repository full name;
- branch or tag used for discovery;
- resolved commit SHA;
- exact file path(s);
- file blob SHA(s) where available;
- retrieval outcome, including inaccessible, missing or ambiguous material.

Use a commit SHA for reproducible reads after branch discovery. Branch names are moving pointers, not immutable evidence. Do not silently substitute the default branch when the requested branch is unavailable.

For a multi-file question, record the set of paths actually inspected. A directory listing or search result is not proof that every file in the repository was read.

## 3. Query procedure

1. Resolve the project and workstream from the user's request and known repository map.
2. Inspect the relevant branch and resolve its current commit SHA.
3. Discover candidate paths using the repository tree, code search or known manifests.
4. Fetch the relevant files at the resolved commit, not at an unpinned moving branch, for the final evidence read.
5. Check linked schemas, validators, tests and workflow definitions where they affect the answer.
6. Separate direct repository facts from interpretation, proposals and unverified assumptions.
7. Cite exact GitHub paths and commit SHA in the response or engineering record.
8. Report search boundaries and retrieval failures. Never imply complete coverage when only selected paths were inspected.

## 4. Branch discipline

- `main` is protected from unapproved changes; do not write to or merge into it without explicit owner authorization.
- Work on the named workstream branch.
- Preserve independent branch purposes. Do not copy work across branches merely to make the tree look uniform.
- Before writing, resolve the exact branch head and use an expected-SHA lease when updating the branch.
- Prefer one multi-file Git commit for one coherent, tested correction set.
- A failed or unexecuted check is not a pass. Do not label an artifact production-ready based on a schema-only or structural check.

## 5. Material that does not fit

Unclassified, unsupported, incomplete, conflicting, rights-uncertain or otherwise unusual material is preserved and registered rather than discarded or forced into a convenient type.

The current substrate processor implements a basic holding path:
- unadjudicated, incomplete or invalid rights decisions are held in `PURGATORY`;
- approved sources with unsupported extensions are held as `ADAPTER_REQUIRED`;
- extraction failures and empty extraction results are held in `PURGATORY`;
- adjudicated restricted sources are recorded as `EXCLUDED` from instructional distribution.

These are current executable states, not a claim that the full target exception-management lifecycle is already implemented. The broader target requires durable exception identity, reason codes, ownership, next action, reassessment history, disposition evidence and metrics.

Unknown is not invalid. Unsupported is not worthless. A source is not released merely because an AI system can guess its category.

## 6. Source and derivative separation

Preserve original source bytes and record their SHA-256. Extracted text, OCR output, normalized content, classifications, candidate alignments and summaries are derivatives. They must retain a reference to the source identity and hash; they must not overwrite or masquerade as the original.

Rights approval, technical extraction success and instructional approval are separate decisions. Passing one does not imply passing the others.

## 7. Query answer standard

Repository answers should use this compact evidence form:

- **Finding:** what the repository establishes.
- **Evidence:** path and commit SHA; blob SHA where useful.
- **Status:** implemented, tested, planned, held, disputed or unknown.
- **Boundary:** what was not searched, not accessible or not proven.

Do not infer missing content from filenames, neighboring files, old conversation summaries or model memory when the source artifact can be fetched. If it cannot be fetched, say so and preserve the unresolved reference.

## 8. Change control

A correction set must include the affected implementation, tests and documentation where applicable. Run the relevant tests and inspect the resulting CI run. Commit only changes whose required checks pass. Keep unresolved work visible in a findings or exception register; do not hide it by weakening a gate.

The repository history is the audit trail for committed artifacts. Commit messages should state the actual change and should not claim verification that did not occur.
