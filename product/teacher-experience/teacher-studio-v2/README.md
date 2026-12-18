# Teacher Studio v2 — Working Prototype

A self-contained, responsive teacher workspace implementing the first usable teacher-facing vertical slice from the Teacher Adoption Charter.

## Run
Open `index.html` in a modern browser. No build step, server, package installation, or external service is required.

## Working features
- Overview dashboard with first-use entry points.
- Two lesson-start routes: source-material notes and learning goal.
- Editable lesson draft with a visible learning goal and teaching sequence.
- Swappable examples and practice activities.
- Save, reopen, adapt, search, and delete lessons.
- Responsive desktop and mobile layouts.
- Browser-local persistence using localStorage.

## Explicit prototype boundaries
- This is a browser-local prototype, not a deployed multi-user production service.
- OCR, file extraction, curriculum/Atom resolution, authentication, cloud sync, roster/attendance, assessment analytics, and production publishing are not connected.
- Source-material entry currently accepts pasted text/notes. If OCR is used externally, teachers must verify extracted text against the original before use.
- Do not enter student personal data. Browser storage is not an appropriate student-data store.
- Generated lesson structures are editable starting drafts, not verified curriculum-aligned instructional content.

## Acceptance smoke test
1. Open the page and confirm the overview dashboard renders.
2. Create a lesson from a learning goal; save it.
3. Open My Lessons, search for the lesson, and reopen it.
4. Change the example and practice activity; save again.
5. Refresh the page and confirm the lesson remains in the same browser.
6. Create a second lesson from pasted source notes.
7. Resize to mobile width and confirm navigation and forms remain usable.

## Next production integration
Connect the source/OCR intake, canonical Atom/Packet resolution, curriculum crosswalk, lesson assembly, secure persistence, and governed publication adapters. Preserve the teacher-facing interaction model; do not expose internal identity/schema mechanics in ordinary teacher workflows.
