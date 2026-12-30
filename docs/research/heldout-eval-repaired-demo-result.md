# Held-out incrementally repaired demonstration result

Date: 2026-12-30
Status: this incrementally repaired, controller-assisted demonstration did not succeed. Official pass is false. It is not an unassisted autonomous evaluation. The official unassisted first-run baseline remains the failed evaluation in `docs/research/heldout-eval-live-result.md`. The ordinary-prompt continuation demonstration remains the failed result in `docs/research/heldout-eval-demo-result.md`. The 4B structured demonstration remains the failed result in `docs/research/heldout-eval-action-selection-result.md`. The 8B structured demonstration remains the failed result in `docs/research/heldout-eval-8b-demo-result.md`. The previous staged controller-assisted demonstration remains the failed result in `docs/research/heldout-eval-staged-demo-result.md`. The previous semantic staged demonstration remains the failed result in `docs/research/heldout-eval-semantic-demo-result.md`. None of those failed trajectories was rerun or repaired.

This step preserved every recorded evaluation failure, corrected the semantic empty-field contract, revalidated the preserved `EVAL-004` and `EVAL-006` extractions and insertion plans offline, executed those validated plans in a fresh demonstration workspace, then reprocessed only unresolved messages with source-line evidence. Held-out answers were not supplied to the model or controller. No new model was introduced. The desktop backend was not rewritten. Successfully completed messages were not restarted.

## Classification

This run is an incrementally repaired, controller-assisted demonstration.

- Controller assistance: LocalPilot treated empty optional fields as omitted, resolved semantic operations onto observed rows and columns, accepted source-line and numbered-line evidence, validated grounding, executed accepted cell entries, independently verified committed cells, checkpointed messages, exported the saved workbook, and scored that export independently.
- Teaching assistance: the model received frozen v1 plus operator-authored `spreadsheet-procedure.txt`. That combined text is not a persisted Molty skill revision.
- Model responsibility: extraction of facts from each actual source, and choice of `skip`, `insert`, `update`, or `correct` with observed header names, except where a preserved extraction was replayed after offline revalidation.
- Autonomous skill acquisition: false. The earlier teaching session is recorded separately.

## Preserved failed trajectories

- Official first-run result SHA-256 `db4b4da5fb3a6566e820025816a0921564328c571e00930085fee27a78980a7e`
- Ordinary-prompt demonstration result SHA-256 `7578246dca3ce4e06b261b5b5cd58d6f95aa29beda6a0dad19ef80157d28a59d`
- 4B structured demonstration result SHA-256 `abcb26686a3b2b55dc47b11e9b1b7d813c8708e6025e7be30f8eae97637c8e69`
- 8B structured demonstration result SHA-256 `c9c8878dab529b72307e1f83823b97f04cc760c7538ff53bd727a55d3bb83e9b`
- Previous staged demonstration result SHA-256 `ba0f19b92ca6585e79d4813627e88f4d794cd8a805b8f1706f131c4d58a80a9e`
- Previous semantic demonstration result SHA-256 `1bb929d360752952811fa8459b5c8bfee9103909cd12df78e7c0904265309309`
- Procedure-teaching result SHA-256 `ddfd243a4f46b7c9911c72740f5b76d2b306622b083caa00cbbdab571d0f6226`
- Previous semantic export SHA-256 `b5a54a1bf932e18c62d7912afa613cf4cc82d553c050029aa188a877b7ee7665`

## Bounded controller changes used by this run

Empty optional field values are omitted before semantic validation. An insert leaves those cells blank. An update or correction preserves the existing contents of omitted fields. An empty value is not accepted as a clear.

Source evidence may be a line reference such as `L3`, a span such as `L3-L4`, a numbered-line citation copied from the displayed source lines, or a verbatim quote. A numbered-line citation whose copied text wraps onto the following source lines is resolved as that source span. Fabricated copied text remains rejected. Value grounding uses the resolved span.

Date-equivalent committed displays such as `9 Feb 27` and `9 February 2027` are accepted by independent cell verification. The original verifier was not changed.

The full offline suite was green after these changes: 225 tests.

## Demonstration setup

A fresh tree was used at `../localpilot-upstream/heldout-eval-repaired-demo/`. Authorized sources are byte-identical to frozen `EVAL-001` through `EVAL-006` TXT and EML copies. The fresh working copy started from original workbook hash `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The frozen v1 skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`. The original verifier SHA-256 remained `0f122627cac8a674475b0be342296c5c48436129f0798d3d54fd02b02b2c9934`. The adapter SHA-256 remained `617f5dc03bb9afd932de09a9b3f3df0e8396d08aa60e4b1b3925469130d2bea4`.

No model was downloaded. `qwen3:4b-instruct` was used at context 16384 with thinking off. The bound Numbers window was `New-Hire-Onboarding-Register 2`, window id `26281`, pid `21578`. After operator window enlarge, independent header observation returned all 17 columns.

The previously running bounded Cua daemon pid `97923` reached its 2-hour capability-manifest expiry during the unresolved-message replay. That expired daemon was stopped. A bounded daemon was restarted as pid `38046` with the same policy hash `5d02c665193c3c6bc95ece56a7ff1587220fbdc3f265ef890487836b48b3f7b0` and capability-manifest hash `9ab15a3e3590ef8243e3210f9525fdef919cd6bf7df647a6fc536e1d3f7cef52`. This was restoration of the existing adapter environment.

## Offline revalidation of preserved EVAL-004 and EVAL-006

The preserved semantic-demo extractions and insertion plans for `EVAL-004` and `EVAL-006` were revalidated without modifying their substantive values and without using evaluation answers. After empty optional fields were treated as omitted, both cases passed extraction, semantic resolution, and consistency checks. `EVAL-004` resolved to insert row 3. `EVAL-006` resolved to insert row 4.

## GUI execution of the validated preserved plans

The validated plans were executed through the existing GUI pipeline. No live model call was used for those two messages.

- `EVAL-004`: insert committed on row 3. Independent observation confirmed `Devon Park`, `NH-2204`, hourly rate `18`, `CAD`, location `Toronto`, source `EVAL-004`, and the stated notes. Unstated start date, salary, pay frequency, bonus, manager, and onboarding status remained blank. Checkpoint `ok` is true.
- `EVAL-006`: insert committed on row 4. The start date committed as display `9 Feb 27`, which independently matched the intended `9 February 2027`. After that date-equivalent verification, the remaining empty planned cells were entered. Independent observation confirmed `Harper Quinn`, `NH-2210`, start date `9 Feb 27`, hourly rate `28.00`, `USD`, `weekly`, manager `Pat Singh`, location `Chicago`, onboarding status `badge pending`, and source `EVAL-006`. Checkpoint `ok` is true.

`EVAL-002` remained the previously completed skip from the semantic demonstration and was not restarted.

## Remaining unresolved messages

The first remaining-message pass used live `qwen3:4b-instruct` with source-line prompts. All three unresolved messages failed because the model cited the displayed numbered-line form `L7: ...`, which the controller then treated as a verbatim quote. Those pass-1 failures are preserved.

After numbered-line citations were accepted, a second remaining-message pass reprocessed only `EVAL-001`, `EVAL-003`, and `EVAL-005`.

- `EVAL-001`: both extraction attempts cited start-date evidence as `L7` while the copied text also included `start 3 Feb 2027` from the next source line. The controller refused the extraction. No cell was entered.
- `EVAL-003`: the first extraction cited department evidence as `L7` while the copied text also included `in Product.` from the next source line. The second extraction marked department inapplicable. The accepted plan inserted `Amira Cole` / `NH-2201` on row 5. Independent observation confirmed the entered cells. Department remained blank. Checkpoint `ok` is true for that insert. That completed insert was not restarted.
- `EVAL-005`: both extraction attempts cited notes evidence as `L7` while the copied text spanned the correction body. The controller refused the extraction. No correction was entered. Salary on the existing Amira record remained `72000`.

After wrapped numbered-line citations were resolved as source spans, the preserved pass-2 `EVAL-001` and `EVAL-005` extractions revalidated offline. Those extractions were replayed. Planning remained a live model call. `EVAL-003` was not restarted.

The replayed `EVAL-001` extraction passed. The live plan chose `correct` for the existing Amira record. The controller entered the planned cells on row 5, including department `Product`. The source-identifier write to `P5` failed: type delivery reported 7 of 8 characters, the editor remained open, and independent observation still showed `EVAL-003`. The controller stopped on that unverified mutation. `EVAL-005` was not started after that stop, because the correction dependency and the open unowned editor both remained unresolved. Lease ownership was not weakened. Cross-lease editor adoption was not implemented.

## Spreadsheet state and independent scoring

The saved export is `../localpilot-upstream/heldout-eval-repaired-demo/output/New-Hire-Onboarding-Register.xlsx`, SHA-256 `21744729efb702fb1c4628175fb80465c6d0ec350c4d93d1ff1f6d96e992fe44`. Export succeeded. The original workbook and authorized working copy remained SHA-256 `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.

Independent type-aware reading of that export found four occupied rows:

- row 2 starting record `E-1402`
- row 3 `NH-2204` Devon Park from `EVAL-004`
- row 4 `NH-2210` Harper Quinn from `EVAL-006`
- row 5 `NH-2201` Amira Cole, department `Product`, salary `72000`, source `EVAL-003`

The original independent verifier scored the exported workbook against the frozen expected rows. Official pass is false.

- occupied exported rows: 4
- expected rows: 6
- missing expected records: `E-1408`, `Noah Briggs`
- original-verifier starting-row differences: start date serial `46399`, compensation basis `Annual salary`, pay frequency `Monthly`, bonus `0.08`, notes missing duplicate handling
- `NH-2201` differences: start date serial `46421`, salary `72000`, bonus `1500`, source `EVAL-003`, notes missing duplicate handling
- `NH-2210` start date serial `46427`

The type-aware scorer decoded native dates and percentages from the same export. Start dates became `2027-01-12`, `2027-02-03`, and `2027-02-09`. Bonus on the starting row became `8%`. Type-aware pass is also false. Remaining type-aware failures are the two missing held-out records, the starting-row encoding differences already present in the unchanged starting workbook, and the incomplete `NH-2201` correction: salary `72000`, bonus `1500`, source `EVAL-003`, and notes missing duplicate handling.

## Required report

- Source messages discovered and read: six logical messages, `EVAL-001` through `EVAL-006`. TXT and EML copies were treated as the same source.
- Records created, updated, skipped, or duplicated: `EVAL-004` and `EVAL-006` inserts were committed and independently verified. `EVAL-003` inserted Amira Cole with department left blank. `EVAL-001` later corrected that row, including department `Product`, but did not commit source identifier `EVAL-001`. `EVAL-002` was not restarted. `EVAL-005` did not correct the Amira salary.
- Field-level and record-level accuracy: official pass is false. Four occupied rows were exported. Two expected held-out identities remain absent. The Amira record is present and incomplete relative to the later correction.
- Missing-data and correction handling: empty optional fields were left blank on insert and were not used to clear occupied cells. The `EVAL-005` correction was not executed.
- Preservation of existing records and the original workbook: the original workbook, authorized working copy, previous semantic export, sources, answers, verifier, v1 skill, live config, and previous result hashes were unchanged. The occupied starting record was not overwritten.
- Saved-output verification: export succeeded and was independently scored by the original verifier and the type-aware scorer. Both passes are false. The original verifier result is preserved.
- Unassisted ordinary OpenClaw completion: not retried. The official first-run baseline remains failed.
- Autonomous skill acquisition: failed earlier and was not claimed for this run.
- Incrementally repaired controller-assisted completion: false.
- Remaining blockers: wrapped numbered-line citations delayed `EVAL-001` and `EVAL-005` until a later span resolver accepted them. The `EVAL-001` correction then failed to commit `P5`, leaving the inline editor open. `EVAL-005` was not executed after that unverified mutation. `E-1408` and `Noah Briggs` remain absent.

This incrementally repaired demonstration was not converted into a new unassisted evaluation.

## Restoration

- The mutate lease was removed.
- Numbers was closed with saving declined. After close, Numbers was not running.
- Live config remained SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- `qwen3:4b-instruct` was unloaded. After unload, free memory was 62%. Swap remained 4601.12 MB used.
- The bounded Cua daemon pid `38046` remained running with policy hash `5d02c665193c3c6bc95ece56a7ff1587220fbdc3f265ef890487836b48b3f7b0` and capability-manifest hash `9ab15a3e3590ef8243e3210f9525fdef919cd6bf7df647a6fc536e1d3f7cef52`.

Evidence is in `../localpilot-upstream/heldout-eval-repaired-demo/evidence/live-repaired-demo-20261230/`. The previous semantic demonstration evidence remains in `../localpilot-upstream/heldout-eval-semantic-demo/evidence/live-semantic-demo-20261230/`. The original unassisted evaluation remains in `docs/research/heldout-eval-live-result.md`.
