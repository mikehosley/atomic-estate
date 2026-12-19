# Compendium Operating System Architecture

**Status:** PROPOSED  
**Repository:** `mikehosley/atomic-estate`  
**Canonical path:** `docs/architecture/COMPENDIUM_OS_ARCHITECTURE.md`  
**Scope:** Logical architecture, surface boundaries, contracts, authority, privacy, and implementation dependencies.

> This document defines the target architecture. It does not assert that pending schemas, APIs, integrations, runtime controls, or release gates have already been implemented. The specification remains PROPOSED until its dependencies are verified against `main`.

## 1. Purpose and Operating Model

The Compendium is the central educational operating system. It is not merely a collection of books, lesson plans, repositories, or applications. It provides one governed educational knowledge core and multiple purpose-built surfaces for learners, teachers, curators, production teams, administrators, partners, and the public.

**Governing principle:** one knowledge and control core; multiple purpose-built surfaces; one authoritative record for every canonical asset, decision, and consequential transaction.

The architecture separates:
- the canonical educational data layer;
- applications that propose, configure, consume, or present that data;
- governed services and execution boundaries shared by those applications;
- the institutional control plane that records authority, changes, approvals, releases, and audit evidence.

Surfaces may evolve independently in interface and workflow. They must not create competing knowledge cores, duplicate canonical atom identities, or silently assume authority they have not been granted.

## 2. Logical Architecture

### 2.1 Compendium Core — canonical data layer

Compendium Core owns the canonical educational substrate:
- atom identities and canonical atom records;
- standards mappings and curriculum alignments accepted into the canonical record;
- prerequisite relationships and other typed relationships;
- provenance, source references, rights and status metadata;
- versions, integrity hashes, and publication lineage.

Core data changes only through governed GitHub changes and validation. Applications do not directly mutate canonical records at runtime.

### 2.2 Compendium Surface — curator/editor/reviewer application

The Compendium Surface is the human-facing application used by curators, editors, and reviewers to discover, inspect, propose, reconcile, and review changes to Core.

It creates proposals and pull requests; it does not own a second atom registry. Accepted changes become canonical only through the governed merge process.

### 2.3 Shared governed services

Surfaces use shared, versioned services and contracts for:
- identity and role-based permissions;
- atom and standards lookup;
- schema and provenance validation;
- compliance and quality gates;
- approved execution-socket discovery and invocation;
- release-bundle resolution;
- audit and event recording;
- media and production asset references.

### 2.4 Surface families

- **Learning:** Student.
- **Instructional authoring:** Teacher Guide.
- **Knowledge governance:** Compendium Surface.
- **Production and quality:** Studio.
- **Public distribution:** Showcase.
- **Adoption and access:** Onboarding.
- **Review and decision support:** Institutional Intelligence.
- **Communications:** Slack.
- **Institutional authority and records:** GitHub Control Plane.
- **Human collaboration and redundancy:** Google Workspace.

### 2.5 Control and data flow

Canonical educational records are proposed and reviewed through GitHub PRs, validated by governed CI, and accepted only through authorized human merge. Teacher Guide and Studio assemble lesson packages from approved records and registered capabilities. Studio validates and produces immutable release bundles. Student and Showcase consume approved releases through read-only distribution contracts. Learner-specific state remains in a separate privacy boundary and is never folded into the public educational substrate.

Slack carries discussion and event notifications. Google Workspace carries working drafts and human-readable mirrors. Neither becomes an alternative authority system.

## 3. Surface Matrix (Users, Ownership, Interfaces & Release Gates)

| Layer / Surface | Primary Users | Owns / Writes | Consumes (Read-Only) | API / Contract Interface | Authority & Release Gate |
|---|---|---|---|---|---|
| Compendium Core (data layer) | Automated CI / Authorized Merges | Canonical atoms, standards mappings, prerequisites, relationships, provenance, versions | — | Atom Registry Contract + SHA-256 provenance manifest | GitHub PR + schema & provenance validation |
| Compendium Surface (application) | Curators, Editors, Reviewers | Proposed taxonomy edits, relationship links, curriculum alignment PRs | Compendium Core records, standards specs | Governed PR workflow + continuity handoff packet | GitHub PR + independent review + Owner merge |
| Student | Learners | Learner progress, practice attempts, assessment responses, mastery history (isolated privacy boundary) | Approved atoms, published lessons, voice/text/video assets | Read-only Release Bundle API + Learner State Contract | Published release manifest only; offline fallbacks supported |
| Teacher Guide | Teachers | Configured executable lesson packages assembled from approved atoms | Canonical atoms, standards, approved execution sockets, media | Lesson Package Contract + Socket Registry | Compliance, socket registry, & packet validation gate |
| Studio | Production, Editors, QA | Draft lessons, text/audio/video deliverables, publication manifests, QA run logs | Approved atoms, Teacher Guide packages, style/compliance rules | Production Pipeline Contract + QA Verification Contract | QA pass + committed manifest + Owner release approval |
| Showcase | Public, Schools, Partners | Nothing canonical (presentation cache only) | Published releases and approved demonstrations | Public Release Feed Contract | Explicit release approval in GitHub |
| Onboarding | Teachers, Learners, Partners, Contributors, Admins | Onboarding state, access requests, role assignment proposals | Role policies, guides, permission matrix | Role and Access Contract | Owner approval required for privileged roles |
| Institutional Intelligence | Review, QA, Strategy, Finance | Evidence-backed memos, audits, risk notes, recommendations | All committed GitHub records & verified metrics | Audit and Advisory Contract | Advisory only — zero merge, release, or spend authority |
| Slack | Workers, AI Agents, Owner | Ephemeral messages, alerts, discussions, escalations | GitHub webhooks & status notifications | Slack→GitHub Event/Webhook Linker referencing PR/Issue/DEC IDs | Zero authority — never silently becomes policy, release, or commitment |
| GitHub (Control Plane) | Owner, Governed CI | DECISION_REGISTER.md, EXECUTION_QUEUE.md, CURRENT_STATE.md, HANDOFF.md, CONNECTION_REGISTRY.md, releases, audit history | — | Git commits, PRs, GitHub Actions CI, handoff.current.json | Authoritative source of truth |
| Google Workspace | Humans | Working drafts, collaboration notes, Docs/Sheets mirrors | GitHub exports | One-way/governed sync from GitHub | Non-authoritative mirror |

### 3.1 Core versus Surface boundary

Compendium Core and Compendium Surface are strictly separated across:
- **Repository paths:** canonical data and schemas are separated from application code, UI assets, and proposal tooling.
- **API contracts:** Core exposes governed read/validation contracts; the Surface submits proposals through PR workflows rather than direct writes.
- **Permissions:** Core mutation is restricted to authorized merges and governed automation. Curators, editors, and reviewers can prepare and review proposals but cannot bypass merge authority.

Exact repository subpaths and service deployment boundaries are implementation decisions to be recorded in the repository layout and contract specifications. This architecture does not presume they are already present.

## 4. Executable Lesson Package Contract & Socket Security Boundary

A lesson is a structured, validated, executable instructional package—not a static document. Every lesson package assembled in Teacher Guide or Studio must declare:

| Component | Purpose |
|---|---|
| Objective atoms | Canonical atom IDs defining what the learner must know |
| Prerequisites | Required prior atom IDs |
| Instruction | Explanation and teaching sequence |
| Examples | Worked demonstrations |
| Activities | Learner interaction |
| Assessment | Evidence of understanding |
| Compliance | Required standards and safeguards (travels with the content) |
| Execution sockets | Registered, versioned, permission-scoped interactive/computational functions |
| Media | Voice, text, video, and illustrations |
| Teacher controls | Timing, differentiation, and adaptation |

### 4.1 Execution Socket Security Requirements

A lesson package must not introduce arbitrary executable code simply by declaring a socket. Every execution socket must satisfy:

1. **Approved socket registry and version:** explicitly registered and pinned to a specific version.
2. **Input/output schemas:** strictly typed and validated inputs and outputs.
3. **Sandboxed execution:** isolated runtime with no ambient repository or production credentials.
4. **Permission and resource limits:** explicit capability scopes, timeouts, memory, and CPU caps.
5. **Test evidence and execution logs:** verified test results and durable audit logs for every execution.
6. **Fail-closed rejection:** explicit rejection of any unregistered, unversioned, or unvalidated socket at validation and runtime.

The lesson package references a socket identifier and immutable version; it does not carry executable implementation authority. Socket implementations are independently reviewed, versioned, tested, and deployed. Runtime authorization must enforce the declared capability scope rather than trusting lesson metadata alone.

## 5. Governance, Privacy & Authority Rules (Locked In)

1. **One canonical atom identity:** all surfaces reference the exact same atoms and existing IDs. No duplicated atom libraries or competing content registries.
2. **Core vs. Surface separation:** Compendium Core (canonical data) and Compendium Surface (curator/editor application) remain separated in repository paths, API contracts, and permissions.
3. **Isolated learner privacy boundary:** learner records (progress, attempts, assessment responses, mastery history) are strictly isolated from the public educational substrate and public release feeds.
4. **No competing source of truth:** GitHub (`mikehosley/atomic-estate`) owns authoritative records. Google Workspace and Slack consume or mirror them; neither can silently override GitHub.
5. **Surface independence, core consistency:** any surface may evolve its UI or workflow without creating a separate knowledge core.
6. **Executable lessons & socket security:** teacher-built lessons must validate against the Lesson Package Contract and invoke only approved, sandboxed, versioned sockets.
7. **Compliance travels with the content:** standards mappings, provenance, and compliance evidence stay attached through assembly, testing, and publication.
8. **Every consequential action is traceable:** assignments, approvals, releases, exceptions, and changes require durable GitHub records tied to real commit SHAs.
9. **Human authority remains explicit:** AI workers (ChatGPT, Gemini) may research, assemble, test, and recommend, but cannot authorize merges, reserved decisions, or releases.
10. **Discuss in Slack, execute in governed workflows, record in GitHub:** a Slack message is never an approved policy, publishing release, or financial commitment.
11. **No unnecessary duplication:** existing repositories, assets, IDs, and relationships are extended rather than rebuilt.

### 5.1 Learner privacy boundary

Learner state is a separate protected data domain. It must not be embedded in public atom records, public release bundles, Showcase caches, or general-purpose production manifests.

The Learner State Contract must define identity separation, least-privilege access, retention, deletion, export, auditability, and permitted analytics. Any aggregate reporting must use governed minimization and must not expose identifiable learner records to surfaces that do not require them. The implementation technology and storage location remain pending design and security review.

### 5.2 Authority model

- Owner instructions and approved decisions govern reserved actions.
- GitHub commits, PRs, workflow results, and release manifests provide durable evidence.
- Governed CI validates; it does not grant human approval authority.
- AI workers may prepare changes and evidence but cannot self-authorize privileged actions.
- Slack discussions and Workspace drafts are inputs to governed records, not substitutes for them.

## 6. Formal API & Schema Contract Inventory (Pending)

| Contract | Purpose | Status |
|---|---|---|
| Atom Registry | Canonical atom identity, relationships, and provenance | Pending |
| Lesson Package | Executable lesson assembly, compliance, and socket references | Pending |
| Socket Registry | Approved, versioned, sandboxed execution sockets and I/O schemas | Pending |
| Release Bundle | Approved immutable lesson/media bundles for Student consumption | Pending |
| Learner State | Isolated progress, attempts, and mastery records | Pending |
| Role and Access | Identity, permissions, and onboarding access requests | Pending |
| Production Pipeline | Studio production jobs and deliverables | Pending |
| QA Verification | Evidence and validation results | Pending |
| Public Release Feed | Published content distribution for Showcase | Pending |
| Audit and Advisory | Evidence-based institutional reporting and recommendations | Pending |
| Slack→GitHub Linker | Webhook/event binding from Slack discussions to GitHub record IDs | Pending |

All contracts must be versioned, machine-readable, tested against fixtures, and assigned explicit compatibility and deprecation rules. A contract is not complete merely because a Markdown description exists; implementation requires a formal schema, validator, positive and negative fixtures, ownership, and CI enforcement appropriate to its risk.

## 7. Implementation Sequence & Open Dependencies

This specification remains **PROPOSED** until its dependencies are verified against `main`:

1. **PR #31 (AT-CONT-002):** verify corrected workflow reference (`governance-contract-audit.yml`) and CI, obtain explicit Owner merge authorization.
2. **PR #30 (`feat/packet-validator-control-front-door`):** reconcile against updated main, remove duplicate `ExecutionPromotionGateTests`, and run the complete suite.
3. **Authenticated actor binding:** verify the actual initiating actor in the runtime rather than trusting a self-reported worker label.
4. **Enforceable task leases & collision prevention:** implement machine-enforced locking across AI providers.
5. **Formal surface schemas and integration contracts:** implement and validate the 11 contracts in Section 6.

### 7.1 Additional acceptance conditions

- Each contract has a named owner, canonical path, schema version, and CI validation entry point.
- Learner privacy controls are reviewed before any learner-state production integration.
- Socket execution is blocked by default until registry, sandbox, capability enforcement, and audit requirements are implemented and tested.
- Release bundles are immutable and traceable to the exact source atom versions, lesson package version, media hashes, QA evidence, and approving release decision.
- Surface integrations consume published contract versions and cannot bypass the GitHub authority model.
- No change in this document authorizes a merge, release, spend, credential grant, or modification to a separately governed system.

## 8. Change Control

This document is an architecture proposal. Amendments must be submitted through a GitHub pull request, reviewed against existing canonical architecture and governance records, and merged only by the authorized Owner. Implementation status must be updated only when supported by committed artifacts and verified CI or operational evidence.

---

**End of specification.**
