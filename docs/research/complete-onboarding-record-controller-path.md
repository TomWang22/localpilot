# Complete onboarding-record controller path

Date: 2026-12-29
Status: investigation only. No live assignment was issued. No mailbox was connected. Desktop experiment files were left in place.

The experimental objective is now one complete Felix Ortega register row from teaching message `TEACH-002`, covering all 17 workbook columns, with missing or inapplicable values left blank. Isolated three-field sessions are no longer the deliverable.

## Control UI direct-link diagnosis

The provided retry URL used the `/chat/` namespace:

`http://localhost:18792/chat/main/dashboard/e728bc24-21f6-4e08-bcce-5a04f32a02ca`

Runtime-verified without credentials:

- Unauthenticated `GET` of that `/chat/` URL returned HTTP 404 and the public reader page titled `Conversation unavailable`, with `Log in`.
- The same result occurred for `127.0.0.1` and for the short-id form `/chat/main/e728bc2421f64e08bcce5a04f32a02ca`.
- Unauthenticated `GET /__openclaw__/session-entry?...&probe=1` returned 401.
- Unauthenticated `GET /dashboard/main/dashboard/e728bc24-21f6-4e08-bcce-5a04f32a02ca` returned HTTP 200 and the Control UI shell, which then asked for the Gateway token.
- Authenticated session-entry probe with the existing Gateway token returned 204. Authenticated session-entry returned the Control UI document. The token was not printed.

Source-inspected cause:

- On loopback HTTP, `/chat/*` is served as the public session reader (`control-ui-session-routes.ts`, `serveControlUiPublicChat`).
- A private session is not published, so the reader shows `Conversation unavailable` and a login handoff.
- The Control UI stores the Gateway token in **sessionStorage**, keyed by `ws://<host>` (`openclaw.control.token.v1:`). sessionStorage is per browser tab.
- The public reader auto-continues only when that tab already has a stored token, a device credential, or an HTTP identity. A new tab has none of those, so it shows the unavailable page and asks for login.
- `/dashboard/*` is not the public reader. It serves the Control UI, which still requires the existing token. Authentication was not disabled.

The retry session still exists and remains unused:

- Key: `agent:main:dashboard:e728bc24-21f6-4e08-bcce-5a04f32a02ca`
- Desktop MCP override remains on that session only
- Transcript sequence is 0

Open that session from the already authenticated Control UI tab sidebar. Do not paste a `/chat/` link into a new tab. Do not turn Gateway authentication off. The three-field assignment should not be sent; the objective has changed.

## Current preserved desktop state

Runtime-verified 2026-12-29 10:08 EST, read-only, no screenshot:

- Numbers PID 89335, window `New-Hire-Onboarding-Register-WORKING`, window id 17686
- Table `10 rows, 17 columns`
- A3 is `Felix Ortega`. The inline editor is closed.
- Row 3 cells B through P are empty in the accessibility tree
- Header `notes` is not in the current tree. 16 of 17 columns are present. `notes` remains offscreen.
- Priya Shah row 2 is unchanged
- Working and original workbook SHA-256 remain `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`
- Learned skill SHA-256 remains `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`
- Lease `75c35e84b5744af8b4581e2ff1fd7d16` was still active and is a three-cell lease. It expires at 10:13:51 EST.

The working document is modified in Numbers and unsaved. Disk still holds the original bytes.

## What the current stack can already do

| Requirement | Current evidence |
| --- | --- |
| Molty retrieves the learned skill | Earlier retrieval evaluation succeeded with `skills_read`. The failed three-field session later recorded `skills_read` on the provider surface. Current `tools.effective` preview marks `skills_read` unavailable until a run discovers the session surface. Confirm from the first trajectory `tools.json`. |
| Molty reads `teaching/TEACH-002.txt` | Workspace copy matches the teaching source. `read` is available. |
| Semantic GUI cell entry | Accepted for one cell. Adapter supports `double_click`, `type`, and `return` on `AXCell` with `table_row` / `table_col`. |
| Local inference | Standing `ollama/qwen3:4b-instruct`, context 16384. |
| Independent disk verification | Possible after a controlled save or export. Python must not write cells. |
| Controller turn/task distinction | Phase 1 controller persists task state and independently verifies completion. Live Calculator evaluation blocked a false completion claim. |

## Gaps that block a complete record

1. The Phase 1 controller has no staged plan, cell checkpoints, or resume path. After an incomplete tool-using turn it blocks. A 17-column GUI entry cannot fit in one 16K session. The accepted one-cell run ended at 10,597 prompt tokens.
2. The live adapter copy still enforces at most three `cell_entries`, and those entries store expected texts.
3. Current Cua policy allows `type_text` only for the three earlier field values, and `press_key` only for `return`. `scroll`, `click`, `invoke_menu`, and `hotkey` are denied.
4. Offscreen `notes` cannot be reached with the current lease or policy. Keyboard navigation is the shortest candidate because `press_key` is already in the capability manifest, but it is not authorized or runtime-verified for viewport movement.
5. Save and export remain unimplemented. `cmd+s` and menus are denied. AppleScript save/export was inspected and not run.
6. The live learned skill is still v1. Its mapping columns do not match the workbook headers, and it omits `source email identifier` and `notes`. Spreadsheet insertion is still listed as requiring teaching. The operator must not author a replacement skill. Molty must retrieve v1 and map by observing the actual headers.
7. `LiveDesktopObserver` still covers Calculator, TextEdit, and disk text. It does not verify Numbers cells.
8. The unused retry session is a three-field session. It is the wrong assignment surface for the complete record.

## Shortest implementation path

Keep GUI execution. Reuse the existing Gateway client, session-scoped desktop override, semantic table targeting, inline-edit sequence, teaching file, learned skill, and Phase 1 persistence. Do not add another isolated manual cell-entry session.

1. Extend the LocalPilot controller into a staged assignment:
   - Stage A: Molty retrieves `onboarding-register`, reads `teaching/TEACH-002.txt`, observes header row 1, and returns a structured plan. The controller validates plan shape only: 17 headers, one target row, blank for missing facts. It does not inject employee values.
   - Stage B: bounded GUI batches sized for the remaining context. After each verified cell, persist a checkpoint with row, column, observed value, and observation id.
   - Resume: skip checkpointed cells. Do not edit A3. Re-observe before any retry.
   - Continue after a tool-using turn that left work unfinished. Keep the existing mutation-uncertainty stop.
2. Replace the three-cell lease and Cua text allowlist with row-3 GUI authorization that does not embed expected answers. Keep semantic targeting and the accepted double-click, type, return sequence. Leave completed cells unauthorized for rewrite.
3. Add one authorized navigation action so Molty can bring `notes` onscreen, then observe again. Prefer a key already compatible with the current manifest, and runtime-verify it on this window before the live assignment.
4. After all 17 cells are independently observed in the open document, save or export through a controller-owned destination fixed to the working workbook path. Then verify the file against `TEACH-002`. Do not write cells through Python, openpyxl, or document XML.
5. Run that as one supervised controller assignment after approval. Confirm provider tools on the first turn: `read`, `skills_read`, `desktop__observe`, `desktop__act`, `session_status`. Keep write, shell, browser, skill modification, and the evaluation inbox withheld.

Independent verification for this assignment uses `TEACH-002` only. Later teaching messages, including the payroll correction, are out of scope. Expected blanks include salary, because the message states hourly pay, and bonus, because the message states that no bonus is given. The controller must not paste those values into Molty's prompt.

## Approval needed before implementation

- Controller staging, checkpoint, and Numbers verification work in `src/localpilot/`
- Adapter and Cua policy change for a 17-column row, navigation, and removal of answer-bearing allowlists
- A fresh lease after the current three-cell lease expires
- One controlled save or export path
- One supervised live complete-record assignment

Those implementation approvals were later granted. The staged controller, row-3 adapter, navigation validation, controlled export path, unused session, and bounded lease are recorded in `docs/research/complete-onboarding-record-controller-implementation.md`. The live complete-record assignment was not started.
