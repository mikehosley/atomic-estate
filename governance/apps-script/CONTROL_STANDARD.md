# Atomic Taxonomy Apps Script Control Standard

**Status:** Active control specification  
**Authority:** Atomic Taxonomy  
**Code source of truth:** GitHub  
**Execution runtime:** Google Workspace / Apps Script  
**AssetOS disposition:** PRESERVE / DO NOT RETIRE

## 1. Objective

Prevent Apps Script sprawl, untracked edits, duplicated business logic, undocumented triggers, accidental retirement, and loss of standalone applications. Every Apps Script project must be inventoried, captured in Git, assigned an owner and lifecycle state, and changed through a traceable release process.

## 2. Non-negotiable controls

1. GitHub is authoritative for source code. Workspace is the runtime, not the source repository.
2. No production script may be changed directly in the Apps Script editor except for a documented emergency. Emergency edits must be pulled into GitHub before the next normal release.
3. Every Apps Script project has a stable Script ID, project name, repository path, owner, purpose, runtime status, trigger inventory, dependency inventory, and lifecycle disposition.
4. Every project is captured before refactoring. Preserve the original source snapshot and its hash.
5. No project, trigger, deployment, Sheet, or Doc may be deleted or retired merely because code was extracted.
6. Shared code is extracted only after dependency review and a parity test. Consumers use pinned, numbered Apps Script Library versions; never HEAD.
7. Configuration belongs in configuration files or Script Properties, not duplicated hardcoded scripts. Secrets never enter Git.
8. Changes require a diff, validation, a recorded release version, and a rollback path.
9. A migration is not complete until the deployed project is tested in its real Workspace context and its verification evidence is recorded.
10. Unknown inventory, dependencies, triggers, and ownership remain explicitly UNKNOWN/PENDING. Never infer them.

## 3. Mandatory project lifecycle states

- `PENDING_INVENTORY`: project not yet reconciled against the authenticated Workspace inventory.
- `CAPTURED`: source pulled and committed; baseline hash recorded.
- `AUDITED`: triggers, scopes, libraries, APIs, bound resources, and dependencies inspected.
- `MIGRATION_READY`: target design and tests approved.
- `MIGRATED_UNVERIFIED`: code moved but production parity not yet demonstrated.
- `ACTIVE_VERIFIED`: production behavior verified and evidence recorded.
- `PRESERVE_DO_NOT_RETIRE`: standalone project must remain operable; extraction of safe shared utilities does not change this disposition.
- `ARCHIVE_APPROVED`: retirement explicitly approved after dependency and trigger checks.
- `RETIRED_VERIFIED`: disabled/retired with evidence, retained source, and rollback instructions.

No state may jump directly from PENDING_INVENTORY to RETIRED_VERIFIED.

## 4. AssetOS preservation fence

AssetOS is a standalone personal asset-operations project. Its Sheets, project structure, records, and dead-man's-vault functionality are preserved. Its manifest disposition is permanently `PRESERVE_DO_NOT_RETIRE` unless the owner explicitly changes that decision in a separately recorded decision.

Allowed: source capture, documentation, tests, security review, and extraction of demonstrably generic utilities.

Prohibited by this migration: deleting AssetOS, replacing it with a wrapper, flattening its data model, removing its sheets, disabling its safety/dead-man's-vault behavior, or marking it retired because a helper was moved to Core.

## 5. Release workflow

1. Authenticate locally with clasp.
2. Export the complete project inventory and reconcile every Script ID.
3. Pull every project's source into a dated, immutable baseline directory.
4. Record hashes, project settings, library references, scopes, deployments, and triggers.
5. Review code and runtime dependencies before any refactor.
6. Create shared Core modules only for genuinely reusable functions.
7. Pin consumers to a numbered Core Library version.
8. Run static checks and project-specific tests.
9. Deploy to a controlled test target; compare behavior with the predecessor.
10. Record verification evidence and rollback reference.
11. Retire only projects with `ARCHIVE_APPROVED`; AssetOS is excluded.

## 6. Evidence required for completion

A project is `CAPTURED` only when its source is committed and the commit SHA and source hash are recorded. It is `ACTIVE_VERIFIED` only when the verification date, test evidence, deployment/version, and operator are recorded. A green CI run alone does not prove Workspace runtime parity.

## 7. Repository layout

- `governance/apps-script/project-manifest.json`: canonical project register.
- `governance/apps-script/CONTROL_STANDARD.md`: these rules.
- `scripts/apps-script/`: repeatable inventory, capture, and validation utilities.
- `apps-script-snapshots/<script-id>/`: source snapshots, one directory per Script ID.
- `apps-script-evidence/`: sanitized verification records (never secrets or learner PII).

## 8. Credentials and privacy

Never commit `.clasprc.json`, OAuth tokens, refresh tokens, service-account keys, Script Properties exports containing secrets, learner PII, or raw personal vault data. Add local credential files to `.gitignore`. Store only sanitized metadata and source code that is safe for this repository's visibility.
