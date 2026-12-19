# MATH-VALIDATION-001 execution status and audit boundary

**Repository implementation:** prepared in PR #19 branch `feat/math-source-bulk-intake`.
**Private acquisition:** not yet executed.
**Collection archives:** not yet created or verified.
**Rights:** provisional candidates; no redistribution approval is asserted.

## Completed repository-side work

- Six Internet Archive item identifiers remain selected in
  `acquisition/validation-001/selected-sources.json`.
- Private bulk intake utility is present at
  `acquisition/tools/math_validation_001_bulk_intake.py`.
- Canonical Atom reconciliation utility is present at
  `acquisition/tools/reconcile_math_slot_candidates.py`.
- Reconciliation never mints Atom IDs and never promotes content. It records
  exact, probable, duplicate and no-match states. Even an exact match remains
  blocked pending independent rights and content review.
- Private self-hosted runner deployment instructions are in
  `acquisition/deployment/SELF_HOSTED_RUNNER.md`.
- Manual workflow is in `.github/workflows/usas-private-intake.yml`. It is
  restricted to a labeled self-hosted runner and writes no source artifacts to
  GitHub Actions artifacts or the public repository.

## Required external prerequisite

The GitHub repository currently has no verified connection to the user's
private source-library filesystem and no verified self-hosted runner
registration. Therefore the six-volume download and private tarball creation
cannot be executed from the connected GitHub API environment alone.

After the private runner is installed, mount private storage, set the
`AE_PRIVATE_SOURCE_ROOT` repository variable, configure the
`private-source-intake` environment's required reviewers, and dispatch the
manual workflow. Do not dispatch until the destination is confirmed private
and outside the runner workspace.

## Completion evidence required

A successful run must leave, in private storage:

- six item directories with original downloaded files and item metadata;
- two non-empty `.tar.gz` archives;
- per-file SHA-256 and byte-size records;
- collection-level archive SHA-256 values;
- complete-component and pure-element candidate slot files;
- canonical Atom reconciliation queues;
- a private run record.

The public-safe audit summary may contain aggregate counts and archive hashes,
but not source content, private paths, or private storage identifiers. Rights
and content review remain separate gates. Do not change the selected-source
manifest to `acquired` or `approved` until the corresponding evidence exists.
