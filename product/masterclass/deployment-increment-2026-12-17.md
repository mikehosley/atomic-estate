# K–12 Deployment Increment — 17 December 2026

This increment extends the working Atomic Masterclass draft branch. It does not merge or release the branch to the repository's default branch.

## Added

- Grade-specific teacher-guide source records for Grades 2–12, complementing the existing Kindergarten and Grade 1 records.
- Grade 12 source index for twenty located M12/M13 preamble blocks, with source packet SHA-256 integrity identifiers and explicit draft status.
- Classroom event contract clarifying minute-zero opening choices, flexible attendance capture, lesson/calendar identity separation, evidence handling and reporting controls.
- Executable synthetic-ledger validator and regression tests.
- Dedicated GitHub Actions workflow to run the ledger validator and regression tests on relevant branch pushes and pull requests.

## Safety and quality boundaries

- No canonical Atom or Packet identity was changed.
- No synthetic learner or teacher record represents a real person.
- No attainment judgement is encoded by the fixture.
- Parent reports remain blocked and unreleased in the fixture.
- Grade 12 source preambles are located but remain draft scaffolding; lesson bodies are not written.
- The two Grade 12 source packets are indexed by filename and SHA-256 only. Their content is not copied into the public repository while rights status is unresolved.
- Kindergarten and Grades 1–11 remain at the source states recorded in their grade registers. No grade is certified by the presence of a folder or README.

## Validation status

The GitHub Actions workflow is committed but has not yet run on this commit. A local execution result must be recorded separately after running against the checked-out repository. A successful structural validator does not certify curriculum, pedagogy, classroom usability or learning outcomes.
