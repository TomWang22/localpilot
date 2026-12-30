# Held-out recovery continuation result

Date: 2026-12-30
Status: this recovery continuation from the four-row export did not succeed. Official pass is false. It is not an unassisted autonomous evaluation and it is not a full demonstration restart. The official unassisted first-run baseline remains the failed evaluation in `docs/research/heldout-eval-live-result.md`. The incrementally repaired demonstration remains the failed result in `docs/research/heldout-eval-repaired-demo-result.md`. Those failed trajectories were not rerun or rewritten.

This step preserved the accumulated four-row export as the recovery checkpoint, reopened an authorized working copy of that export under a fresh lease, independently verified the existing records, resumed the pending `EVAL-001` operation from the preserved validated plan, and then attempted the pending `EVAL-005` correction from the preserved source-grounded extraction. Held-out answers were not supplied to the model or execution planner. No new architecture, model download, or original-workbook restart was used. Completed `EVAL-004` and `EVAL-006` plans were not regenerated.

## Classification

This run is a controller-assisted recovery continuation.

- Checkpoint: the four-row export SHA-256 `21744729efb702fb1c4628175fb80465c6d0ec350c4d93d1ff1f6d96e992fe44` was preserved and copied to `authorized/recovery/New-Hire-Onboarding-Register.xlsx`.
- Original workbook: SHA-256 `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69` remained unchanged.
- Model responsibility: none in this continuation. The preserved `EVAL-001` extraction and plan were replayed. The preserved `EVAL-005` extraction was revalidated. No preserved `EVAL-005` plan existed, so the correction was resolved from that extraction and the teaching rule that an existing identity is corrected.
- Autonomous skill acquisition: false.

## Recovery execution

The authorized recovery workbook was opened as `New-Hire-Onboarding-Register 3`. Independent observation matched the four checkpoint records. `P5` was independently observed as committed `EVAL-003`. The preserved `EVAL-001` plan still validated as `correct` on row 5. The only unmatched planned cell was `P5` `EVAL-001`. Already committed cells were not replayed.

The `P5` write failed. Type delivery reported 7 of 8 characters. The editor remained open. Independent observation still showed `EVAL-003, Is Editing`. The controller exported the current workbook and stopped. Lease ownership was not weakened. Cross-lease editor adoption was not implemented. Numbers was closed with saving declined so the uncommitted editor was discarded. The four-row checkpoint hash remained `21744729efb702fb1c4628175fb80465c6d0ec350c4d93d1ff1f6d96e992fe44`. The recovery working copy remained that same hash.

A second reopen under a fresh lease again verified the four records and again observed `P5` as `EVAL-003`. The same `P5` type failure recurred. After independent observation and another close without saving, the `EVAL-001` source-identifier write remained uncommitted.

`EVAL-005` was then continued from the preserved extraction. The semantic correction matched the single existing Amira Cole / `NH-2201` row and planned only stated compensation fields. The only unmatched cell was `G5` `74500`. Typing into the occupied salary editor did not replace `72000`. Independent observation showed the editor text `7745002000` and the cell label `72000, Is Editing`. Return was not dispatched. The concatenated editor text was not committed. Export succeeded. Numbers was closed with saving declined.

## Employee audit and duplicate handling

The expected-answer file was kept isolated from the model and execution planner. After export, independent scoring used that isolated file.

Authorized starting workbook identities: `Priya Shah` / `E-1402` only.

Authorized source identities:

- `EVAL-001`, `EVAL-003`, and `EVAL-005`: Amira Cole / `NH-2201`
- `EVAL-004`: Devon Park / `NH-2204`
- `EVAL-006`: Harper Quinn / `NH-2210`
- `EVAL-002`: no employee record

`Felix Ortega` / `E-1408` and `Noah Briggs` are expected by the isolated answer file. They are not present in the authorized starting workbook or in `EVAL-001` through `EVAL-006`. The expected rows cite `TEACH-002` and `TEACH-004`. Those teaching messages were not authorized held-out recovery input. This is a fixture discrepancy. No Felix or Noah record was invented.

Duplicate handling used the authorized teaching procedure. `EVAL-003` repeats the existing Amira facts. Teaching requires that a later identical message leave the existing record unchanged and that a second `NH-2201` row not be inserted. One Amira row remains. Teaching does not require rewriting notes to record duplicate handling. Notes were not invented.

## Spreadsheet state and independent scoring

The saved export is `../localpilot-upstream/heldout-eval-repaired-demo/output/New-Hire-Onboarding-Register.xlsx`, SHA-256 `cb73a073071ae9c6f18cd0071438a89329beb0d8db464e33b91fc4b8109c6877`. Independent type-aware reading of that export matched the four-row checkpoint values:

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

The type-aware scorer decoded native dates and percentages from the same export. Type-aware pass is also false. Remaining type-aware failures are the two missing held-out records, the starting-row encoding differences already present in the unchanged starting workbook, and the incomplete `NH-2201` correction: salary `72000`, bonus `1500`, source `EVAL-003`, and notes missing duplicate handling.

The original verifier source remained SHA-256 `0f122627cac8a674475b0be342296c5c48436129f0798d3d54fd02b02b2c9934`.

## Required report

- Existing records: independently verified against the four-row checkpoint after each reopen.
- `EVAL-001`: preserved plan resumed; only `P5` remained pending; the write failed twice with incomplete type delivery; `P5` remains `EVAL-003`.
- `EVAL-005`: preserved extraction revalidated; semantic correction validated; salary overwrite failed because the occupied editor text became `7745002000` instead of `74500`; salary remains `72000`.
- Felix and Noah: fixture discrepancy. Additional authorized teaching input would be required. Records were not invented.
- Duplicate documentation: one `NH-2201` row; `EVAL-003` treated as a reminder of existing facts; duplicate notes were not invented.
- Saved-output verification: export succeeded and was independently scored. Both passes are false. The original verifier result is preserved.
- Remaining blockers: `P5` type delivery incomplete at 7 of 8 characters; occupied `G5` overwrite inserted rather than replaced; expected Felix and Noah identities are unsupported by the authorized recovery inputs.

## Restoration

- The mutate lease was removed.
- Numbers was closed with saving declined. After close, Numbers was not running.
- Live config remained SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- `qwen3:4b-instruct` remained unloaded.
- The bounded Cua daemon pid `38046` remained running with policy hash `5d02c665193c3c6bc95ece56a7ff1587220fbdc3f265ef890487836b48b3f7b0` and capability-manifest hash `9ab15a3e3590ef8243e3210f9525fdef919cd6bf7df647a6fc536e1d3f7cef52`.
- The LocalPilot unit suite ran 225 tests and passed.

Evidence is in `../localpilot-upstream/heldout-eval-repaired-demo/evidence/recovery-20261230/`. The four-row checkpoint remains `evidence/recovery-20261230/checkpoint/New-Hire-Onboarding-Register-four-row.xlsx`.
