# Apps Script inventory and source capture

This procedure runs on the operator's authenticated machine. It does not expose Workspace credentials to GitHub Actions or this chat.

## Prerequisites

- Node.js and the current Google clasp CLI installed.
- Access to the Google account that owns or can view the Apps Script projects.
- Git installed and this repository cloned locally.
- A clean working tree before beginning.

## First capture

Run from the repository root:

```bash
clasp login
mkdir -p governance/apps-script/inventory
clasp list > governance/apps-script/inventory/clasp-list.txt
```

Review the output and confirm it represents the intended Google account. Do not publish the raw inventory if it contains information you consider private. Reconcile every Script ID into `project-manifest.json`.

For each Script ID, capture source into a directory named with that exact ID. Use clasp's project clone/pull workflow, and preserve the original project files and `.clasp.json` metadata. Do not copy `.clasprc.json` or other credentials.

Example for one verified Script ID:

```bash
mkdir -p apps-script-snapshots/<SCRIPT_ID>
cd apps-script-snapshots/<SCRIPT_ID>
clasp clone <SCRIPT_ID>
cd ../../
```

Repeat for every ID in the inventory. If cloning into a non-empty destination fails, use a fresh empty directory; do not overwrite an existing snapshot. Commit the untouched baseline before editing any code.

## Required per-project audit

Capture and review:
- bound versus standalone project status;
- source files and manifest;
- Script ID and project title;
- installed library IDs and pinned versions;
- OAuth scopes and advanced services;
- installable and clock triggers, handler names, and schedules;
- web app / API executable deployments and deployment IDs;
- referenced Sheets, Docs, Forms, Drive folders, and external APIs;
- Script Properties key names only (never secret values);
- execution logs and representative behavior tests;
- owner, purpose, criticality, and rollback procedure.

Some of these are not provided by `clasp list` or source cloning. Inspect them in Apps Script / Workspace administration and record the evidence. Do not treat an inventory export as a complete dependency audit.

## Change discipline

- Keep each project independently identifiable by Script ID.
- Extract helpers into Core only after tests and dependency review.
- Pin consumer projects to a numbered library version.
- Do not remove original functions until consumers are migrated and verified.
- Do not detach triggers until replacement behavior is verified.
- AssetOS is always `PRESERVE_DO_NOT_RETIRE`.

## Credential exclusions

Never commit `.clasprc.json`, OAuth tokens, service-account keys, secret Script Properties, learner PII, or personal vault records. Check `.gitignore` before the first commit.

## Completion evidence

Update the manifest only with observed facts. Record source commit SHA, source hash, test evidence, deployment/version, verification date, and rollback reference. A migration without runtime evidence remains `MIGRATED_UNVERIFIED`.


## Automated bulk capture (preferred)

After installing clasp and authenticating the Google account that can see the projects, run this once from the repository root:

```bash
clasp login
python3 scripts/apps-script/bulk_capture.py
```

The capture utility:
- runs clasp list itself; no manually assembled inventory file is required;
- saves the raw inventory and normalized project list under governance/apps-script/inventory/;
- clones each discovered project into apps-script-snapshots/ using its Script ID;
- preserves each project's appsscript.json and .clasp.json metadata;
- refuses to overwrite a non-empty snapshot directory;
- computes a SHA-256 digest over captured source files;
- updates project-manifest.json while retaining known project records not visible in the current account inventory;
- hard-fences the AssetOS record as PRESERVE_DO_NOT_RETIRE and retirement_eligible=false.

Review the generated inventory, snapshots, and manifest before committing them to GitHub. Do not commit .clasprc.json, tokens, secret Script Properties, personal vault records, or learner PII.

Important boundary: clasp list and clasp clone do not provide a complete trigger, deployment, external dependency, or runtime-behavior audit. The manifest deliberately leaves those controls pending rather than claiming they were captured. Run the audit against each live project before any consolidation or retirement decision.

If a project cannot be cloned, the utility stops with the failing command and does not mark the migration complete. Resolve access or API errors, then rerun. Existing non-empty snapshots are left untouched; review them manually before any recapture.
