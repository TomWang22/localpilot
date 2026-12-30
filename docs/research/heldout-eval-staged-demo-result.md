# Held-out staged controller-assisted demonstration result

Date: 2026-12-30
Status: this staged, controller-assisted demonstration did not succeed. Official pass is false. It is not an unassisted autonomous evaluation. The official unassisted first-run baseline remains the failed evaluation in `docs/research/heldout-eval-live-result.md`. The ordinary-prompt continuation demonstration remains the failed result in `docs/research/heldout-eval-demo-result.md`. The 4B structured demonstration remains the failed result in `docs/research/heldout-eval-action-selection-result.md`. The 8B structured demonstration remains the failed result in `docs/research/heldout-eval-8b-demo-result.md`. None of those failed trajectories was rerun or repaired.

This step stopped further monolithic autonomous experiments and additional model downloads. It preserved the previous evaluation results, corrected document identity across Numbers title changes, returned to already-downloaded `qwen3:4b-instruct`, and ran one staged demonstration that processed the six logical held-out messages one at a time. The model extracted facts from each actual source, then planned record changes from the learned skill and the independently observed workbook. LocalPilot validated grounding, refused unsupported invented values, executed only accepted plans, verified committed cells, and wrote a checkpoint after each message. Held-out answers and precomputed business decisions were not supplied to the model.

## Classification

This run is a staged, controller-assisted demonstration. The controller discovered logical messages, treated TXT and EML copies as one source, owned source-message identity from ingestion metadata, observed the workbook, validated model output, executed accepted cell entries, verified commits, exported the saved workbook, and scored that export independently. The model remained responsible for extraction, record-change decisions, row choice, and the execution plan.

## Preserved failed trajectories

- Official first-run result SHA-256 `db4b4da5fb3a6566e820025816a0921564328c571e00930085fee27a78980a7e`
- Ordinary-prompt demonstration result SHA-256 `7578246dca3ce4e06b261b5b5cd58d6f95aa29beda6a0dad19ef80157d28a59d`
- 4B structured demonstration result SHA-256 `abcb26686a3b2b55dc47b11e9b1b7d813c8708e6025e7be30f8eae97637c8e69`
- 8B structured demonstration result SHA-256 `c9c8878dab529b72307e1f83823b97f04cc760c7538ff53bd727a55d3bb83e9b`

## Document identity across title changes

Initial bind still requires a positive authorized-workbook title: exact stem, spreadsheet suffix, or a Numbers duplicate title of the form `stem N`. A restored teaching title such as `New-Hire-Onboarding-Register-WORKING` is not accepted through substring matching. An untitled window is not accepted at open.

After that bind, identity is the Numbers process id and window id. If the same window later changes title, observation, mutation, and export refresh the current title only after confirming that process id and window id. A missing window, a different window id, or a different process is refused even if another title matches. Unplanned overwrite of an occupied cell remains refused. A validated plan may overwrite an occupied cell only when the planned value is grounded.

Offline tests covering title-change identity, refusal to rebind a different window, untitled-window refusal at open, and planned versus unplanned overwrite passed as part of the 194-test suite.

This live run never committed a cell, so Numbers did not rename the bound window during execution. The bound window remained `New-Hire-Onboarding-Register 2`, window id `26086`. Export used that current bound title and succeeded.

## Model load and memory

Hardware: Apple M2 Pro, 16 GB RAM, 12 cores. No model was downloaded. `llama3.1:8b` remained unloaded.

Before load, no Ollama model was resident. Swap was 4697.06 MB used of 6144 MB. System-wide memory free percentage was 75%.

`qwen3:4b-instruct` loaded in 3.602 seconds at context 16384, resident size 5.3 GB, 100% GPU. Immediately after load, free memory was 21%, then 22% on the next sample. Swap used was 4900.00 MB. After unload, free memory was 59%. Swap remained elevated at 5287.75 MB used.

## Demonstration setup

A fresh tree was used at `../localpilot-upstream/heldout-eval-staged-demo/`. Authorized sources are byte-identical to frozen `EVAL-001` through `EVAL-006` TXT and EML copies. Discovery produced six logical messages. The fresh working copy started from original workbook hash `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The frozen v1 skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

Each message used a bounded context: the learned skill plus that one source for extraction, then the assembled extraction plus the independently observed workbook for planning. Completed records would have been preserved by observing the current workbook before the next message. Checkpoints were written after each message.

Before the assignment, Numbers was closed. After open, the lifecycle bound window `New-Hire-Onboarding-Register 2`. The restored teaching window `New-Hire-Onboarding-Register-WORKING` was not bound. Header observation returned 16 of 17 columns. The adapter reported that one shown cell was offscreen. Column Q `notes` was not independently observed.

## Per-message verified progress

Runtime-verified on 2026-12-30 from 00:37:07 to 00:42:45 EST. Elapsed 337.138 seconds. Model calls: 17. Recorded usage: 29987 prompt tokens and 11330 output tokens.

- `EVAL-001`: extraction passed grounding for the stated Amira Cole facts. Both plans targeted occupied row 2. The first plan used `skip` and `leave_blank` on occupied cells. The second plan used `skip` while entering extracted values onto that occupied row. The controller refused both plans. No cell was entered.
- `EVAL-002`: extraction marked employee fields missing. The first plan used `skip` and `leave_blank` on occupied row 2 and was refused. The second plan used `correct` on row 2, preserved the occupied starting record, and entered nothing. The controller accepted that no-op plan. Occupied row 2 remained unchanged.
- `EVAL-003`: both extraction attempts quoted start-date evidence that was not in the source (`starts 2027-0-03` and `starts 2027-0_03`). The controller refused the extraction. No plan was executed.
- `EVAL-004`: extraction recovered the stated Devon Park facts after one retry. Both plans targeted occupied row 2 and attempted to leave occupied cells blank. The controller refused both plans. No cell was entered.
- `EVAL-005`: extraction recovered the stated compensation correction, including salary `74500`. Both plans used `insert` on empty row 10. The first plan left notes blank under an empty column-Q header. The second plan entered a notes value, but the empty observed header had no extracted fact. The controller refused both plans. No cell was entered.
- `EVAL-006`: both extraction attempts marked compensation basis `hourly` from source evidence `Rate: 28.00 USD/hour`. The current hourly grounding check accepts `per hour` or `hourly` and refused that extraction. No plan was executed.

Successful committed mutations: none. Occupied starting record `E-1402` remained in the open workbook after every message.

## Spreadsheet state and independent scoring

The saved export is `../localpilot-upstream/heldout-eval-staged-demo/output/New-Hire-Onboarding-Register.xlsx`, SHA-256 `9150c605160fa045ff14ab91f8acb37923014ed9ba2036e87e732083a22738eb`. Export succeeded. The original workbook and authorized working copy remained SHA-256 `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.

The independent verifier scored the exported workbook against the frozen expected rows. Official pass is false.

- occupied exported rows: 1
- expected rows: 6
- preserved starting record: `E-1402`
- missing expected records: `E-1408`, `Noah Briggs`, `NH-2201`, `NH-2204`, `NH-2210`
- starting-row export differences already present in the unchanged starting workbook encoding: start date serial `46399`, compensation basis `Annual salary`, pay frequency `Monthly`, bonus `0.08`

After the run, Numbers listed documents `New-Hire-Onboarding-Register 2`, `Untitled 2`, and `New-Hire-Onboarding-Register-WORKING`, all unmodified. The bound window title remained `New-Hire-Onboarding-Register 2`. Numbers was later closed with saving declined.

## Required report

- Source messages discovered and read: six logical messages, `EVAL-001` through `EVAL-006`. TXT and EML copies were treated as the same source. Each TXT source was read for extraction.
- Records created, updated, skipped, or duplicated: no new record was committed. `EVAL-002` produced an accepted no-op preservation of the starting row. The other five messages failed validation before mutation.
- Field-level and record-level accuracy: official pass is false. The exported workbook contains only the starting occupied record.
- Missing-data and correction handling: extraction sometimes marked omitted fields missing. Planning did not produce an accepted insert or correction.
- Preservation of existing records and the original workbook: the original workbook, authorized working copy, 8B working copy, teaching working package, sources, answers, verifier, v1 skill, live config, and previous result hashes were unchanged. The teaching working package hash after close remained `e7dc9c071b044e0b14cbf25490b83311206194f610c948ae2ed5b7fae9757f7c`. The occupied starting record was not overwritten.
- Saved-output verification: export succeeded and was independently scored. Pass is false.
- Unassisted ordinary OpenClaw completion: not retried. The official first-run baseline remains failed.
- Staged controller-assisted completion: false.
- Remaining blocker: `qwen3:4b-instruct` repeatedly planned against the occupied starting row instead of producing an accepted insert or correction on the observed workbook. The controller refused those plans, so the saved spreadsheet never received the held-out records. Two additional limits were observed: column Q `notes` was offscreen and not independently observed, and hourly grounding refused source evidence `USD/hour`.

This staged demonstration was not rerun after this failure.

## Restoration

- The mutate lease was removed.
- Numbers was closed with saving declined. After close, Numbers was not running.
- Live config remained SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- `qwen3:4b-instruct` was unloaded.
- The bounded Cua daemon pid `97923` remained running with the same policy and manifest hashes used at launch.

Evidence is in `../localpilot-upstream/heldout-eval-staged-demo/evidence/live-staged-demo-20261230/`. The 8B demonstration evidence remains in `../localpilot-upstream/heldout-eval-8b-demo/evidence/live-8b-demo-20261230/`. The official first-run evidence remains in `../localpilot-upstream/heldout-eval-run/evidence/live-eval-20261229/`. The ordinary-prompt demonstration evidence remains in `../localpilot-upstream/heldout-eval-demo/evidence/live-demo-20261229/`. The 4B structured demonstration evidence remains in `../localpilot-upstream/heldout-eval-structured-demo/evidence/live-structured-demo-20261229/`.
