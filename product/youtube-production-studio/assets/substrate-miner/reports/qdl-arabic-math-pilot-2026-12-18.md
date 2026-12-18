# QDL Arabic Mathematics Substrate Miner Pilot

**Run date:** 2026-12-18  
**Workflow:** [YouTube Studio — Substrate Miner, run 14](https://github.com/mikehosley/atomic-estate/actions/runs/50228148978)  
**Branch:** `feat/youtube-studio-substrate-miner`  
**Pull request:** [#14](https://github.com/mikehosley/atomic-estate/pull/14)

## Result

| Measure | Result |
|---|---:|
| QDL records indexed | 7 |
| IIIF manifest requests | 7 |
| HTTP 403 responses | 7 |
| Page images acquired | 0 |
| Files in quarantine | 0 |
| Contract tests | 5 passed |
| Python compilation | Passed |
| Workflow conclusion | Success |

The miner successfully ran its discovery/indexing path, generated normalized candidate records and a batch manifest, and passed all contract tests. The source acquisition path did not succeed: each of the seven QDL IIIF manifest requests from the GitHub-hosted runner returned HTTP 403 Forbidden. The run-14 manifest explicitly records seven acquisition failures and seven access-denied responses. The output artifact consequently contains only metadata files and no acquired source images. A QDL item page exposes an official image service on `iiif.qdl.qa`; the miner allowlist now recognizes that host, but it has not yet been validated for a bulk page run because the manifest request itself is blocked.

## Indexed QDL portfolio

1. **Add MS 23570 — Mathematical compendium:** arithmetic, algebra, geometry and astronomy. [QDL record](https://www.qdl.qa/en/archive/81055/vdc_100022582060.0x000001)
2. **Or 5408 — Six treatises on arithmetic and use of the quadrant:** arithmetic, algebra and practical calculation. [QDL record](https://www.qdl.qa/en/archive/81055/vdc_100086325989.0x000001)
3. **Or 8416 — Three treatises on arithmetic:** dust numerals, arithmetic and calculation. [QDL record](https://www.qdl.qa/en/archive/81055/vdc_100055934394.0x000001)
4. **QNL 9542 — The Essentials of Arithmetic:** al-Khulasa fil hisab, Arabic and Farsi manuscript. [QDL record](https://www.qdl.qa/en/archive/qnlhc/9542)
5. **Delhi Arabic 1909 — al-Tusi's edition of Euclid:** geometry and proof. [QDL record](https://www.qdl.qa/en/archive/81055/vdc_100066471588.0x000001)
6. **IO Islamic 1270 — Omar Khayyam's algebra treatise:** algebraic proofs and diagrams. [QDL record](https://www.qdl.qa/en/archive/81055/vdc_100023697729.0x00000a)
7. **IO Islamic 461 — al-Mu'adalat:** cubic equations and algebraic geometry. [QDL record](https://www.qdl.qa/en/archive/81055/vdc_100025776458.0x000003)

The QDL catalogue records cited above state Public Domain usage terms for the listed records or constituent works. Those statements are retained as rights evidence, not treated as blanket global clearance.

## Operational conclusion

The pilot validates the miner's GitHub workflow, registry, record normalization and test harness. It does **not** validate bulk asset acquisition from QDL. No access-control workaround was attempted.

Next acquisition path: obtain an approved bulk/IIIF access method from QDL or the holding institution, or identify another officially downloadable source for the same public-domain works. Until then, QDL is a discovery and rights-evidence source in the miner; source files remain unacquired and nothing is admitted to Atomic Estate substrate.

## Artifact

GitHub Actions artifact: `youtube-studio-substrate-miner-50228148978`. It contains `candidate-records.jsonl`, `acquisition-manifest.json` and `acquisition-errors.json`; it contains no manuscript image files. The artifact is subject to GitHub's 30-day retention window.
