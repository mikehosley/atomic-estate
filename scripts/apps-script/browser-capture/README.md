# Browser-based Apps Script source capture

This is the no-terminal fallback for the initial source acquisition. It runs in a temporary standalone Google Apps Script project under the operator's Google account. It does **not** edit any of the discovered projects.

## Why this path exists

The ChatGPT Google Drive connection is unavailable in this environment, and the local `clasp` login is not accessible from ChatGPT. This utility uses the signed-in Google account in the Apps Script browser editor to enumerate visible Apps Script files and retrieve their source through the Apps Script API.

## One-time setup

1. Open [script.google.com](https://script.google.com) while signed in to the Google account that owns or can access the projects.
2. Create a **New project**. This is a separate capture utility; do not open or edit AssetOS or another production script.
3. In the editor, open **Project Settings** and enable **Show "appsscript.json" manifest file in editor**.
4. Replace the editor's `Code.gs` with this folder's `Code.gs` contents. Replace `appsscript.json` with this folder's manifest.
5. In Project Settings, note the Google Cloud project associated with this utility. In that Cloud project, enable the **Google Apps Script API**. The API must be enabled for source retrieval.
6. Return to the Apps Script editor, select `runAtomicTaxonomyCapture`, and click **Run**. Approve the requested Google permissions.

## Capture operation

- Run `runAtomicTaxonomyCapture` repeatedly until the log says `more_projects_remaining: false`.
- The utility creates a Drive folder named `AtomicTaxonomy-AppsScript-Capture-...`.
- It writes one JSON source bundle per discovered Apps Script project, including the exact Script ID, title, file names, file types, source text, and per-file SHA-256.
- It writes a run summary after each batch. Failed projects are recorded as `.error.json` files and retained in a persistent failure ledger; they are not silently omitted.
- `capture_complete` is true only when the full scan is finished and the outstanding failure ledger is empty. A scan that reaches the end with failed projects is **not complete**.
- Batches stop before the Apps Script execution limit and persist a cursor in the **capture utility's own** Script Properties. Running the function again continues from the next project.
- `resetAtomicTaxonomyCapture` clears the cursor and failure ledger so a full rescan can retry failures. It retains the export folder and replaces same-named project export files rather than accumulating duplicate copies.

When complete, download the capture folder from Google Drive as a ZIP and attach that ZIP to the Atomic Taxonomy conversation. The captured source can then be normalized into the repository's `apps-script-snapshots/` structure, reconciled against `project-manifest.json`, and committed through the GitHub connection.

## Scope and safety limits

- Read-only with respect to discovered Apps Script projects: no source, triggers, deployments, properties, or runtime settings are changed.
- The utility lists standalone Apps Script files visible through the signed-in user's Drive. It cannot capture projects that account cannot access.
- Container-bound Apps Script projects attached to Sheets or Docs are outside this utility's discovery scope. Their Script IDs must be acquired through a separate container inventory and supplied to a dedicated capture pass; do not treat this export as a complete inventory of all Workspace scripts.
- Source retrieval requires the Apps Script API to be enabled in the utility's associated Google Cloud project.
- It captures project source and source-file hashes only. It does **not** claim to capture triggers, deployments, library runtime versions, bound-container relationships, Script Properties, owners, or runtime behavior. Those remain separate audit evidence.
- AssetOS remains `PRESERVE_DO_NOT_RETIRE`. No merge, migration, or retirement action is performed.
- The capture utility does not request or export OAuth token values, Script Properties, or other secrets.
- The export folder contains source code. Treat it as sensitive project material and do not share it publicly.

## Failure handling

If the Apps Script API returns HTTP 403, check that the Apps Script API is enabled in the utility's associated Cloud project and that the account has source access. If a project fails individually, its error is preserved in the export folder and its Script ID remains in the failure ledger; other projects continue. The summary reports `capture_complete: false` until all projects have been captured successfully. To retry, run `resetAtomicTaxonomyCapture`, then run `runAtomicTaxonomyCapture` repeatedly until the final summary reports `capture_complete: true` and `more_projects_remaining: false`.
