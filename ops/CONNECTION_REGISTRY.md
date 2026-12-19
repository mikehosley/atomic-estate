# Atomic Taxonomy — Connection Registry

**Last reviewed:** 2026-12-19  
**Purpose:** Record actual integration availability and boundaries so workers do not repeatedly propose inaccessible routes.

## Connection and capability register

| System / connection | Role | Current availability | Known boundary / required evidence |
|---|---|---|---|
| GitHub: `mikehosley/atomic-estate` | Authoritative source, governance, task records, commits, CI evidence | CONNECTED in this ChatGPT environment | Use repository tools. Verify commit and workflow results; do not infer CI success from a commit alone. |
| GitHub Actions | Validation and CI | Repository workflows exist; latest run status requires verification | A green workflow proves the checks it ran, not Workspace runtime parity. |
| Google Drive connector | Workspace file access | Direct access not verified in this environment | Do not assume Drive search/read/write access. Do not repeatedly ask the user to reconnect it unless availability changes. |
| Google Apps Script browser editor | Operator-authorized source capture/runtime | AVAILABLE TO OPERATOR; not directly controlled by this assistant | User must sign in, enable the Apps Script API in the utility's Cloud project, authorize the utility, and initiate capture. |
| Apps Script API | Source retrieval for browser capture | REQUIRES OPERATOR ENABLEMENT/AUTHORIZATION | Current utility's documented scope covers visible standalone projects. Container-bound projects are not covered by that discovery pass. |
| Local `clasp` | Bulk inventory and source capture | NOT AVAILABLE TO THIS CHAT SESSION | Requires the user's authenticated local environment. Do not claim local commands have run or ask for repeated terminal work as the only path. |
| Google Workspace runtime | Apps Script execution, Sheets, Docs, Forms | EXTERNAL RUNTIME; no direct live session in this assistant context | Runtime state, triggers, deployments, and parity require explicit evidence from Workspace. |
| ChatGPT scheduled automations | 4 AM morning check and 4 PM daily brief, Asia/Phnom_Penh | CONFIGURED; daily reporting and hourly execution specialist | These are scheduled reporting/check tasks, not a continuously running background worker or guaranteed GitHub commit agent. |
| Gmail connector | Search, read and authorized internal transport | Search and self-mail delivery previously verified; provider acknowledgement unverified | Use only when an email record is needed; email is not the authoritative project state. |
| Other AI providers (Gemini, Claude, Grok, Muse) | Optional specialist/failover workers | PROVIDER-DEPENDENT; not assumed connected | Each worker must use the same GitHub boot/close contract. Do not assume shared MCP access, credentials, memory, or permissions. |

## Worker preflight

Before attempting an action, confirm:
1. The required service is listed and currently available.
2. The current authorization supports the exact operation.
3. The action's scope is within the user's approval and the protected-system boundaries.
4. The result can be verified and recorded.

If a connection is unavailable, do not loop on it. Choose a supported route, record the limitation, and identify only the specific operator action needed.

## Security and permission rules

- Never store OAuth tokens, API keys, refresh tokens, service-account credentials, or secret Script Properties in this registry or Git.
- Record scopes and permission state, not secret values.
- Do not broaden access or change account permissions without explicit approval.
- Distinguish tool availability in this ChatGPT session from availability to another AI provider or from the user's local environment.

## Verified capability continuity

- GitHub direct connector read and write verified by commit `f70f0d17ccc77f476e44d1f534d3564d0b944be8`; packet, routing and governance checks verified at `6fb7edb39b6196ec5f5ce39a2da8305284f37554`.
- Computer startup failure is not GitHub access failure. Test the direct connector first when available.
- Preserve prior successful evidence; distinguish current session availability, exact operation failure and authorization scope. Do not request passwords or repeat unchanged authorization.
- Use the existing continuity record and job checkpoints before rediscovery. Record a precise exception only after authorized alternatives are exhausted.

## Interoperability fallback during active trial

Use the verified ChatGPT GitHub writer to record public-safe, explicitly attributed Workspace observations from Gemini as provisional evidence, never as authenticated Gemini execution. Preserve source provenance and distinguish transport receipt from execution acknowledgement. Direct provider write access remains the target; do not block independent GitHub work on its absence. Never copy private source payloads or mailbox identifiers into public Git. Existing queue and generated board remain authoritative; no manual board edits. Connector discovery on 2026-12-19 exposed workflow inspection and rerun operations but no credential provisioning or dispatch operation. Do not retry identical unsupported operations.

## Gemini API authentication repair

`ops/validators/gemini_api_probe.py` implements a read-only model catalog request with a credential supplied only through the runtime environment. Five mocked local tests passed; live authentication is unverified. `.github/workflows/gemini-api-probe.yml` is manual-only, restricted to main, with read-only repository permissions. It checks an existing `GEMINI_API_KEY` secret if configured; secret presence is unknown and this connector cannot provision or inspect it. No inference, Workspace access, provider chat acknowledgement, billing enablement, or autonomous write access is established by this probe. A successful catalog response is authentication evidence only. Do not enable paid usage or commit credentials. The workflow remains undeployed while the relaunch branch is unmerged.
