# Held-out semantic staged demonstration result

Date: 2026-12-30
Status: this staged demonstration did not succeed. Official pass is false. It is not an unassisted autonomous evaluation. Autonomous skill acquisition failed earlier and is recorded in `docs/research/onboarding-skill-procedure-teaching-result.md`. The official unassisted first-run baseline remains the failed evaluation in `docs/research/heldout-eval-live-result.md`. The ordinary-prompt continuation demonstration remains the failed result in `docs/research/heldout-eval-demo-result.md`. The 4B structured demonstration remains the failed result in `docs/research/heldout-eval-action-selection-result.md`. The 8B structured demonstration remains the failed result in `docs/research/heldout-eval-8b-demo-result.md`. The previous staged controller-assisted demonstration remains the failed result in `docs/research/heldout-eval-staged-demo-result.md`. None of those failed trajectories was rerun or repaired.

This step stopped repeating full held-out demonstrations before the known blockers were addressed. Bounded controller changes replaced model-generated physical row assignments with semantic record operations, required complete independent header observation, accepted legitimate hourly-rate source representations, and added type-aware export scoring without changing the original verifier. Explicit teaching of insertion, duplicate handling, corrections, and saving used teaching material only. After those changes, one six-message staged demonstration was run. Held-out answers were not supplied to the model.

## Classification

This run is a staged, controller-assisted demonstration with explicit operator-authored teaching.

- Controller assistance: LocalPilot discovered the six logical messages, treated TXT and EML copies as one source, owned source-message identity, observed all 17 headers, resolved semantic identities onto observed rows and columns, validated grounding, checkpointed each message, continued after message validation failures, exported the saved workbook, and scored that export independently.
- Teaching assistance: the model received frozen v1 plus operator-authored `spreadsheet-procedure.txt`. That combined text is not a persisted Molty skill revision.
- Model responsibility: extraction of facts from each actual source, and choice of `skip`, `insert`, `update`, or `correct` with observed header names.
- Autonomous skill acquisition: false. The earlier teaching session is recorded separately. Molty authored revised candidates, Skill Workshop rejected invalid frontmatter, and the live skill remained v1.

## Preserved failed trajectories

- Official first-run result SHA-256 `db4b4da5fb3a6566e820025816a0921564328c571e00930085fee27a78980a7e`
- Ordinary-prompt demonstration result SHA-256 `7578246dca3ce4e06b261b5b5cd58d6f95aa29beda6a0dad19ef80157d28a59d`
- 4B structured demonstration result SHA-256 `abcb26686a3b2b55dc47b11e9b1b7d813c8708e6025e7be30f8eae97637c8e69`
- 8B structured demonstration result SHA-256 `c9c8878dab529b72307e1f83823b97f04cc760c7538ff53bd727a55d3bb83e9b`
- Previous staged demonstration result SHA-256 `ba0f19b92ca6585e79d4813627e88f4d794cd8a805b8f1706f131c4d58a80a9e`
- Procedure-teaching result SHA-256 `ddfd243a4f46b7c9911c72740f5b76d2b306622b083caa00cbbdab571d0f6226`

## Bounded controller changes used by this run

Semantic operations ask the model for an operation, an identity match, and fields named by observed headers. LocalPilot maps those headers to columns, allocates the first empty row for a new identity, and refuses an ambiguous or already-present insert identity. Physical `table_row` or `table_col` assignment is not accepted from the model. Offline tests covered insert allocation, unique-identity correction, ambiguous identity refusal, duplicate-insert refusal, and incomplete-header refusal.

Header observation enlarges the bound Numbers window when a column is offscreen, then retries observation. It does not invent a missing header. Incomplete headers are refused before planning.

Hourly grounding accepts source evidence that states `per hour`, `hourly`, `/hour`, or `/hr`. Fabricated values without source evidence remain rejected.

Type-aware export scoring is documented in `docs/research/heldout-eval-typed-export-verifier.md`. The original verifier source and hash were unchanged.

The full offline suite was green before this live run: 211 tests.

## Demonstration setup

A fresh tree was used at `../localpilot-upstream/heldout-eval-semantic-demo/`. Authorized sources are byte-identical to frozen `EVAL-001` through `EVAL-006` TXT and EML copies. Discovery produced six logical messages. The fresh working copy started from original workbook hash `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The frozen v1 skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

Hardware: Apple M2 Pro, 16 GB RAM, 12 cores. No model was downloaded. `qwen3:4b-instruct` was already resident from the teaching session, context 16384, resident size 5.3 GB, 100% GPU. Before the run, system-wide memory free percentage was 25%. Swap was 4678.69 MB used of 6144 MB.

Before the assignment, Numbers was closed and no lease was present. After open, the lifecycle bound window `New-Hire-Onboarding-Register 2`, window id `26221`. The restored teaching window `New-Hire-Onboarding-Register-WORKING` was not bound. After operator window enlarge, independent header observation returned all 17 columns, including Q `notes`.

## Per-message verified progress

Runtime-verified on 2026-12-30 from 01:01:30 to 01:05:38 EST. Elapsed 247.276 seconds. Model calls: 15. Recorded usage: 33021 prompt tokens and 7277 output tokens.

- `EVAL-001`: both extraction attempts quoted employee-ID evidence that was not in the source (`start 3 Feb 20-27` and `ID NH-2200`). The controller refused the extraction. No plan was requested. No cell was entered.
- `EVAL-002`: extraction marked employee fields missing. The plan used `skip` with empty fields. The controller accepted that no-op. Occupied row 2 remained unchanged.
- `EVAL-003`: both extraction attempts quoted employee-ID evidence that was not in the source (`starts 2027--02-03` and `NH-22001`). The controller refused the extraction. No plan was requested. No cell was entered.
- `EVAL-004`: extraction recovered the stated Devon Park facts, including hourly rate `18` from `Hourly CAD 18.` Both plans used `insert` and listed empty strings for missing fields such as start date and manager. The controller refused both plans because those empty field listings were treated as unsupported writes. No cell was entered.
- `EVAL-005`: extraction recovered the stated compensation correction, including salary `74500`. The first plan used `correct` and listed empty strings for unstated fields. The second plan used `insert` because that identity was not on the register. Both plans were refused for empty unsupported field listings. No cell was entered. The correction identity did not exist on the workbook because `EVAL-001` and `EVAL-003` had not been committed.
- `EVAL-006`: extraction recovered the stated Harper Quinn facts. Hourly basis `hourly` and hourly rate `28.00` were accepted from source evidence `Rate: 28.00 USD/hour, paid weekly.` Both plans used `insert` and listed empty strings for salary, bonus, and notes. The controller refused both plans for those empty unsupported field listings. No cell was entered.

Successful committed mutations: none. Occupied starting record `E-1402` remained in the open workbook after every message. Checkpoints were written after each message. The pipeline continued after validation failures and stopped with `message_failures`.

## Spreadsheet state and independent scoring

The saved export is `../localpilot-upstream/heldout-eval-semantic-demo/output/New-Hire-Onboarding-Register.xlsx`, SHA-256 `b5a54a1bf932e18c62d7912afa613cf4cc82d553c050029aa188a877b7ee7665`. Export succeeded. The original workbook and authorized working copy remained SHA-256 `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The previous staged export remained SHA-256 `9150c605160fa045ff14ab91f8acb37923014ed9ba2036e87e732083a22738eb`.

The original independent verifier scored the exported workbook against the frozen expected rows. Official pass is false.

- occupied exported rows: 1
- expected rows: 6
- preserved starting record: `E-1402`
- missing expected records: `E-1408`, `Noah Briggs`, `NH-2201`, `NH-2204`, `NH-2210`
- original-verifier starting-row differences: start date serial `46399`, compensation basis `Annual salary`, pay frequency `Monthly`, bonus `0.08`, notes missing duplicate handling

The type-aware scorer decoded native dates and percentages from the same export. Start date became `2027-01-12`. Bonus became `8%`. Type-aware pass is also false. Remaining type-aware failures are the missing held-out records, compensation basis `Annual salary`, pay frequency `Monthly`, and notes missing duplicate handling. Those remaining starting-row differences were already present in the unchanged starting workbook encoding. They were not rewritten.

After the run, Numbers listed documents `New-Hire-Onboarding-Register 2`, `New-Hire-Onboarding-Register-WORKING`, and `Untitled 2`. The bound window title remained `New-Hire-Onboarding-Register 2`. Numbers was later closed with saving declined.

## Required report

- Source messages discovered and read: six logical messages, `EVAL-001` through `EVAL-006`. TXT and EML copies were treated as the same source. Each TXT source was read for extraction.
- Records created, updated, skipped, or duplicated: no new record was committed. `EVAL-002` produced an accepted skip. The other five messages failed validation before mutation.
- Field-level and record-level accuracy: official pass is false. The exported workbook contains only the starting occupied record.
- Missing-data and correction handling: extraction sometimes marked omitted fields missing. Planning listed those missing fields as empty strings. The controller refused those plans. No accepted correction was executed.
- Preservation of existing records and the original workbook: the original workbook, authorized working copy, previous staged export, sources, answers, verifier, v1 skill, live config, previous result hashes, and teaching working workbook hash `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64` were unchanged. The occupied starting record was not overwritten.
- Saved-output verification: export succeeded and was independently scored by the original verifier and the type-aware scorer. Both passes are false. The original verifier result is preserved.
- Unassisted ordinary OpenClaw completion: not retried. The official first-run baseline remains failed.
- Autonomous skill acquisition: failed earlier and was not claimed for this run.
- Staged controller-assisted completion with operator-authored teaching: false.
- Remaining blockers: `qwen3:4b-instruct` twice quoted employee-ID evidence that was not in `EVAL-001` or `EVAL-003`. On later messages, the model listed missing fields as empty strings, and the semantic resolver treated those empty listings as unsupported writes. No held-out record was committed. Header observation, `USD/hour` grounding, and type-aware date and percent decoding held in this run.

This staged demonstration was not rerun after this failure.

## Restoration

- The mutate lease was removed.
- Numbers was closed with saving declined. After close, Numbers was not running.
- Live config remained SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- `qwen3:4b-instruct` was unloaded. After unload, free memory was 59%. Swap remained 4890.94 MB used.
- The bounded Cua daemon pid `97923` remained running with the same policy and manifest hashes used at launch.

Evidence is in `../localpilot-upstream/heldout-eval-semantic-demo/evidence/live-semantic-demo-20261230/`. The previous staged demonstration evidence remains in `../localpilot-upstream/heldout-eval-staged-demo/evidence/live-staged-demo-20261230/`. Teaching evidence remains in `../localpilot-upstream/openclaw-explore/backups/onboarding-skill-procedure-teaching-20261230/`.
