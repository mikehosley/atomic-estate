/**
 * Atomic Taxonomy browser-based Apps Script source capture.
 *
 * Run runAtomicTaxonomyCapture() repeatedly from the Apps Script editor.
 * It exports projects visible in the signed-in user's Drive to a Drive folder.
 * It does not modify source projects, triggers, deployments, or properties.
 */
const ATOMIC_MIME = "application/vnd.google-apps.script";
const ATOMIC_BATCH_MS = 4 * 60 * 1000;
const ATOMIC_STATE = PropertiesService.getScriptProperties();

function runAtomicTaxonomyCapture() {
  const started = Date.now();
  let folderId = ATOMIC_STATE.getProperty("CAPTURE_FOLDER_ID");
  let nextIndex = Number(ATOMIC_STATE.getProperty("NEXT_INDEX") || "0");
  let folder;
  let failedIds = JSON.parse(ATOMIC_STATE.getProperty("CAPTURE_FAILURE_IDS") || "[]");

  if (folderId) {
    folder = DriveApp.getFolderById(folderId);
  } else {
    const stamp = Utilities.formatDate(new Date(), "UTC", "yyyyMMdd-HHmmss");
    folder = DriveApp.createFolder("AtomicTaxonomy-AppsScript-Capture-" + stamp);
    folderId = folder.getId();
    ATOMIC_STATE.setProperty("CAPTURE_FOLDER_ID", folderId);
    ATOMIC_STATE.setProperty("NEXT_INDEX", "0");
    nextIndex = 0;
  }

  const iterator = DriveApp.getFilesByType(ATOMIC_MIME);
  let index = 0;
  let captured = 0;
  let failed = 0;
  const errors = [];

  while (iterator.hasNext()) {
    const file = iterator.next();
    if (index < nextIndex) {
      index++;
      continue;
    }
    if (Date.now() - started > ATOMIC_BATCH_MS) break;

    const project = {
      script_id: file.getId(),
      display_name: file.getName(),
      drive_modified_time: file.getLastUpdated().toISOString(),
      source_capture: "CAPTURED",
      files: []
    };

    try {
      const url = "https://script.googleapis.com/v1/projects/" +
        encodeURIComponent(file.getId()) + "/content";
      const response = UrlFetchApp.fetch(url, {
        method: "get",
        headers: { Authorization: "Bearer " + ScriptApp.getOAuthToken() },
        muteHttpExceptions: true
      });
      const status = response.getResponseCode();
      if (status < 200 || status >= 300) {
        throw new Error("Apps Script API HTTP " + status + ": " +
          response.getContentText().slice(0, 1200));
      }

      const body = JSON.parse(response.getContentText());
      project.parent_id = body.scriptId || file.getId();
      project.files = (body.files || []).map(function (entry) {
        const extension = entry.type === "SERVER_JS" ? ".gs" :
          entry.type === "HTML" ? ".html" :
          entry.type === "JSON" ? ".json" : ".txt";
        const source = entry.source || "";
        return {
          name: entry.name + extension,
          type: entry.type,
          source: source,
          sha256: atomicSha256(source)
        };
      });

      const payload = JSON.stringify(project, null, 2);
      const outputName = atomicSafeName(file.getName()) + "__" +
        file.getId() + ".json";
      folder.createFile(outputName, payload, MimeType.PLAIN_TEXT);
      failedIds = failedIds.filter(function (id) { return id !== file.getId(); });
      atomicTrashCaptureFile(folder, atomicSafeName(file.getName()) + "__" + file.getId() + ".error.json");
      captured++;
    } catch (err) {
      project.source_capture = "FAILED";
      project.error = String(err);
      errors.push({script_id: file.getId(), display_name: file.getName(),
        error: String(err)});
      failed++;
      if (failedIds.indexOf(file.getId()) === -1) failedIds.push(file.getId());
      atomicWriteCaptureFile(
        folder,
        atomicSafeName(file.getName()) + "__" + file.getId() + ".error.json",
        JSON.stringify(project, null, 2)
      );
    }

    index++;
    ATOMIC_STATE.setProperty("NEXT_INDEX", String(index));
  }

  const hasMore = iterator.hasNext();
  const summary = {
    organization: "Atomic Taxonomy",
    enumeration_scope: "Standalone Apps Script Drive files only; container-bound projects are not discovered by this Drive MIME-type scan.",
    capture_folder_id: folderId,
    capture_folder_url: folder.getUrl(),
    batch_started_at: new Date(started).toISOString(),
    batch_finished_at: new Date().toISOString(),
    next_index: index,
    captured_this_run: captured,
    failed_this_run: failed,
    more_projects_remaining: hasMore,
    errors: errors,
    outstanding_failed_script_ids: failedIds.slice()
  };
  ATOMIC_STATE.setProperty("CAPTURE_FAILURE_IDS", JSON.stringify(failedIds));
  summary.capture_complete = !hasMore && failedIds.length === 0;
  atomicWriteCaptureFile(
    folder,
    "capture-run-" + new Date().getTime() + ".json",
    JSON.stringify(summary, null, 2)
  );

  if (!hasMore) {
    ATOMIC_STATE.setProperty("CAPTURE_COMPLETE", summary.capture_complete ? "true" : "false");
    ATOMIC_STATE.deleteProperty("NEXT_INDEX");
  }

  Logger.log(JSON.stringify(summary, null, 2));
  return summary;
}

function atomicTrashCaptureFile(folder, name) {
  const existing = folder.getFilesByName(name);
  while (existing.hasNext()) existing.next().setTrashed(true);
}

function atomicWriteCaptureFile(folder, name, payload) {
  const existing = folder.getFilesByName(name);
  while (existing.hasNext()) existing.next().setTrashed(true);
  folder.createFile(name, payload, MimeType.PLAIN_TEXT);
}

function atomicSha256(value) {
  const bytes = Utilities.computeDigest(
    Utilities.DigestAlgorithm.SHA_256, value, Utilities.Charset.UTF_8
  );
  return bytes.map(function (b) {
    const v = (b + 256) % 256;
    return ("0" + v.toString(16)).slice(-2);
  }).join("");
}

function atomicSafeName(value) {
  return String(value).replace(/[^A-Za-z0-9._-]+/g, "-")
    .replace(/^-+|-+$/g, "").slice(0, 80) || "unnamed-project";
}

function resetAtomicTaxonomyCapture() {
  ATOMIC_STATE.deleteProperty("CAPTURE_FOLDER_ID");
  ATOMIC_STATE.deleteProperty("NEXT_INDEX");
  ATOMIC_STATE.deleteProperty("CAPTURE_COMPLETE");
  ATOMIC_STATE.deleteProperty("CAPTURE_FAILURE_IDS");
  Logger.log("Capture cursor and failure ledger reset. A full rescan will replace same-named export files; the existing Drive export folder is retained.");
}
