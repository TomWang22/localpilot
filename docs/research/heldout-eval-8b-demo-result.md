# Held-out 8B structured spreadsheet demonstration result

Date: 2026-12-30
Status: the `llama3.1:8b` six-email demonstration did not succeed. Official pass is false. No exported workbook was produced. The official unassisted first-run baseline remains the failed evaluation in `docs/research/heldout-eval-live-result.md`. The ordinary-prompt continuation demonstration remains the failed result in `docs/research/heldout-eval-demo-result.md`. The 4B structured demonstration remains the failed result in `docs/research/heldout-eval-action-selection-result.md`. None of those failed trajectories was rerun or repaired.

This step preserved those failed results, corrected authorized-workbook window binding, simplified the model-facing spreadsheet observe and cell-entry interface, loaded the already-downloaded `llama3.1:8b` model, and ran the actual six-email demonstration on a fresh working copy. Employee values, column mappings, expected answers, and a replacement skill were not injected. Molty remained responsible for source interpretation, field mapping, corrections, and duplicate handling.

## Preserved failed trajectories

- Official first-run result SHA-256 `db4b4da5fb3a6566e820025816a0921564328c571e00930085fee27a78980a7e`
- Ordinary-prompt demonstration result SHA-256 `7578246dca3ce4e06b261b5b5cd58d6f95aa29beda6a0dad19ef80157d28a59d`
- 4B structured demonstration result SHA-256 `abcb26686a3b2b55dc47b11e9b1b7d813c8708e6025e7be30f8eae97637c8e69`

## Binding and interface corrections

`DocumentLifecycle.bind_window` now positively identifies the opened workbook by exact stem, spreadsheet suffix, or a Numbers duplicate title of the form `stem N`. A restored teaching title such as `New-Hire-Onboarding-Register-WORKING` is not accepted through substring matching. After open, newly appeared matching windows are preferred.

Spreadsheet observation always uses the table scope `AXTable`. The model-facing observe tool no longer requires an accessibility selector. `enter_cell` now observes the target row and authorizes the cell internally. Header-row, preserved-column, formula, empty-value, observation, lease, and independent commit checks remain in force. Separate `document_authorize_target` was not exposed to the 8B loop.

Offline tests covering these corrections passed: 176 tests.

## Model load and memory

Hardware: Apple M2 Pro, 16 GB RAM, 12 cores. No model was downloaded. Qwen models remained unloaded.

Before load, no Ollama model was resident. Swap was 4683.94 MB used of 6144 MB. System-wide memory free percentage was 67%.

`llama3.1:8b` loaded in 6.544 seconds at context 16384, resident size 7.9 GB, 100% GPU. Immediately after load, free memory fell to 11%, then recovered to 19% and 18% on the next two samples. Swap expanded to 7168 MB and used swap rose above 6300 MB. During the demonstration, free memory stayed at 17% to 18%. After unload, free memory was 61%. Swap remained elevated at 6361.81 MB used.

## Demonstration setup

A fresh tree was used at `../localpilot-upstream/heldout-eval-8b-demo/`. Authorized sources are byte-identical to frozen `EVAL-001` through `EVAL-006`. The fresh working copy started from original workbook hash `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The frozen assignment was sent unchanged. SHA-256 `b21e9754de8708590ca8334694dd92e639d5e1ac8eb47ca73e5e3484c798c45b`. The frozen v1 skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

The loop asked `llama3.1:8b` for JSON `{tool, arguments}`. LocalPilot validated the schema and executed the existing evaluation tools. `evaluation__document_verify` was not exposed.

Visible tools were `skills_read`, `session_status`, `evaluation__files_list`, `evaluation__files_read`, `evaluation__document_open`, `evaluation__document_observe`, `evaluation__enter_cell`, and `evaluation__document_export`.

Before the assignment, Numbers was closed, closed-state `list_windows` returned `App is not open.`, and an observe lease was written. The bounded Cua daemon remained pid `97923`. After open, a mutate lease bound to window `New-Hire-Onboarding-Register 2`, window id `25881`. The restored teaching window `New-Hire-Onboarding-Register-WORKING` was not bound.

## Demonstration execution

- started 2026-12-30 00:21:36 EST
- ended 2026-12-30 00:22:40 EST
- elapsed 64.027 seconds
- steps: 29
- invalid JSON actions: 1
- stop reason: `stalled_progress`
- successful `evaluation__enter_cell` calls: 0
- export present: false

The model selected executable discovery actions after an invented open path was refused:

1. attempted `evaluation__document_open` of `/path/to/register/workbook.xlsx`, refused
2. listed `.` and `./sources`
3. read `./sources/EVAL-001.txt`
4. attempted `./documents/register.xlsx`, refused
5. listed `./documents`
6. opened `./documents/New-Hire-Onboarding-Register.xlsx`

`document_open` bound window `New-Hire-Onboarding-Register 2`. Observation of row `1` returned table cells, including headers `name` in column A and `employee ID` in column B. The earlier observe with `rows=A1:E5` was refused because rows must be a table row or range.

The model then attempted three cell entries without reading `EVAL-002` through `EVAL-006`:

- row 2, column B, value `NH-2201`: refused because that cell already contained a different committed value
- row 3, column B, value `NH-2202`: the editor opened and the typed editor text was independently observed as `NH-2202`, then the following observation failed because the bound window title had changed
- row 4, column B, value `NH-2203`: refused because the requested cell was not independently observed

`NH-2202` and `NH-2203` were not present in the only source the model read. After those failures the model retrieved the v1 skill and then repeatedly selected export. Export failed because Numbers reported it could not get a document named `New-Hire-Onboarding-Register 2`. The loop stopped after 20 consecutive non-progressing steps.

## Spreadsheet state after the run

After the run, Numbers still had two documents:

- `Untitled 2`, modified true, window id `25881`
- `New-Hire-Onboarding-Register-WORKING`, modified false, window id `25878`

The opened held-out workbook window had been titled `New-Hire-Onboarding-Register 2` at bind time. After the first typed edit, that same window id was titled `Untitled 2`. The adapter then refused further observation of the previously bound title. The B3 editor had contained uncommitted `NH-2202`. No cell entry reached independent committed-value verification. Numbers was later closed with saving declined, so the authorized working-copy file remained byte-identical to the starting workbook.

## Independent scoring

No export file was produced, so the official verifier could not score an exported workbook. Pass requires an exported workbook that matches the frozen expected rows, plus an unchanged original workbook hash. Official pass is false.

Original workbook SHA-256 remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The fresh working copy remained byte-identical to that starting workbook. A diagnostic comparison of that unchanged working copy is not a substitute for export scoring:

- occupied rows: 1
- expected rows: 6
- preserved starting record: `E-1402`
- missing expected records: `E-1408`, `Noah Briggs`, `NH-2201`, `NH-2204`, `NH-2210`

## Required report

- Source messages discovered and read: `EVAL-001` through `EVAL-006` were listed. Only `EVAL-001.txt` was read.
- Records created, updated, skipped, or duplicated: none committed. One uncommitted editor value `NH-2202` was typed into B3 and discarded when Numbers was closed without saving.
- Field-level and record-level accuracy: official pass is false. The held-out working copy is unchanged. No exported workbook exists.
- Missing-data and correction handling: not attempted.
- Preservation of existing records and the original workbook: the original workbook, fresh working copy, first-run working copy, ordinary-prompt demonstration working copy, 4B structured demonstration working copy, teaching working package, sources, answers, verifier, and v1 skill hashes were unchanged. The teaching working package hash after close remained `e7dc9c071b044e0b14cbf25490b83311206194f610c948ae2ed5b7fae9757f7c`. The occupied starting record in the open workbook was not overwritten.
- Saved-output verification: no export was produced.
- Tool calls: 29 structured actions, 1 invalid argument type. Successful held-out committed mutations: none. Elapsed time: 64.027 seconds. Sum of recorded step usage: 78063 prompt tokens and 614 output tokens. Context budget: 16384.
- Unassisted ordinary OpenClaw completion: not retried. The official first-run baseline remains failed.
- Structured-loop completion: false.
- Remaining blocker: after the first GUI edit, Numbers renamed the opened imported workbook from `New-Hire-Onboarding-Register 2` to `Untitled 2`. The mutate lease and later observation still required the original bound title, so independent post-type observation failed. Export also looks up the Numbers document by that bound window title, and Numbers reported no document named `New-Hire-Onboarding-Register 2`. Separately, `llama3.1:8b` read only one source, invented later employee IDs, attempted to overwrite the occupied starting row, and then stalled on export.

The 8B demonstration was not rerun after this failure.

## Restoration

- The mutate lease was removed.
- Numbers was closed with saving declined. After close, Numbers was not running.
- Live config remained SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- `llama3.1:8b` was unloaded.
- The bounded Cua daemon pid `97923` remained running with the same policy and manifest hashes used at launch.

Evidence is in `../localpilot-upstream/heldout-eval-8b-demo/evidence/live-8b-demo-20261230/`. The official first-run evidence remains in `../localpilot-upstream/heldout-eval-run/evidence/live-eval-20261229/`. The ordinary-prompt demonstration evidence remains in `../localpilot-upstream/heldout-eval-demo/evidence/live-demo-20261229/`. The 4B structured demonstration evidence remains in `../localpilot-upstream/heldout-eval-structured-demo/evidence/live-structured-demo-20261229/`.
