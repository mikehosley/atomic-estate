# USAS-001 private intake runner

This runner executes MATH-VALIDATION-001 acquisition without moving source scans,
OCR, or private tarballs into the public repository or GitHub Actions artifacts.

## Required host

- A dedicated, patched Linux machine or VM with outbound HTTPS access to
  `archive.org` and sufficient private disk capacity for all source files,
  temporary extraction, and two tarballs.
- A private source-library mount owned by the runner service account. Do not use
  the repository checkout as the source-library destination.
- A GitHub Actions self-hosted runner registered with labels
  `self-hosted`, `linux`, and `ae-private-source-library`.
- Python 3.11+. The intake script uses the Python standard library.

## Configure

1. Register the runner for `mikehosley/atomic-estate` using GitHub's official
   runner instructions. Run it as a dedicated unprivileged service account.
2. Mount private storage at a stable path, for example
   `/srv/atomic-estate-private`; restrict filesystem permissions to the runner
   account and designated administrators.
3. Configure repository variable `AE_PRIVATE_SOURCE_ROOT` to that mount path.
   It is a path, not a credential. Keep storage credentials outside the
   repository and outside workflow logs.
4. Restrict who can dispatch the workflow. If using a protected environment,
   require an authorized reviewer before the job starts.
5. Keep runner workspaces ephemeral where possible. Do not enable public
   artifact uploads, cache source directories, or print file paths/content.

## Run

From Actions, dispatch **USAS-001 Private Source Intake** on the reviewed
`feat/math-source-bulk-intake` branch after this workflow has been merged to
the default branch (GitHub requires workflow_dispatch to exist on the default
branch for reliable manual dispatch).

The job performs a metadata preflight, then downloads all six selected items,
checks each downloaded file against Internet Archive's reported byte size,
writes per-file SHA-256 inventories, builds two private tarballs, and creates
Skills Bank candidate files. It then reconciles candidates against the canonical
Atom address registry.

## Output boundary

The following remain private on the mounted source library:
- downloaded scans, DjVu/PDF, OCR, indexes, TOCs and item metadata;
- private intake inventories and candidate files;
- tarballs and their checksums;
- reconciliation queues, which may expose source locators and are not public
  curriculum content.

The workflow prints only aggregate counts and success/failure status. It does
not upload artifacts, commit private files, or publish archive paths. Public
GitHub receives only source-selection code, policies, validators and audit
documentation. A separate reviewed release process is required before any
individual Atom or source excerpt can be published.

## Operational stop conditions

Stop and retain the intake as quarantined if an item identifier mismatches,
a reported size differs, a source file is unavailable, an archive is incomplete,
the item-level title page conflicts with the selected edition, or rights remain
uncertain. Never mark a collection approved solely because the Internet Archive
item is downloadable.
