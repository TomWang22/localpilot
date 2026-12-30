# Held-out input-consistent demonstration result

Date: 2026-12-30
Status: accepted. The input-consistent controller-assisted demonstration succeeded against the independently derived four-record expectation. The official unassisted evaluation remains a failure and was not rewritten.

This record reports two separate outcomes. The official unassisted evaluation remains a failure. The later input-consistent, controller-assisted demonstration from the preserved four-row checkpoint succeeded against the independently derived four-record expectation.

## Official evaluation failure

The official first-run baseline remains the failed unassisted evaluation in `docs/research/heldout-eval-live-result.md`, SHA-256 `db4b4da5fb3a6566e820025816a0921564328c571e00930085fee27a78980a7e`. That run produced no exported workbook. Official pass remains false. That trajectory was not rerun or rewritten.

The earlier recovery continuation remains the failed result in `docs/research/heldout-eval-recovery-result.md`, SHA-256 `44764fb4ef6b081a59aa0c2f261d2cc9cf90723922263b725d398a02f20ee0ef`. That continuation preserved the four-row checkpoint, then failed to commit `P5` after incomplete type delivery and failed to replace occupied `G5` because the editor text became `7745002000`. That failed recovery was not rewritten.

The original verifier remains `../localpilot-upstream/heldout-eval-answers/verify_register.py`, SHA-256 `0f122627cac8a674475b0be342296c5c48436129f0798d3d54fd02b02b2c9934`. The frozen six-record expectation remains `../localpilot-upstream/heldout-eval-answers/expected-after-eval.json`, SHA-256 `4f7fbd38a157469ccc506469b91bb256c5b607c2fa358b06aad9cb7f8eabd217`. Neither file was modified.

The confirmed fixture discrepancy is recorded in `docs/research/heldout-eval-fixture-discrepancy.md`. The six-record expected output is inconsistent with the four identities supported by the authorized starting workbook and `EVAL-001` through `EVAL-006`. `Felix Ortega` / `E-1408` and `Noah Briggs` are absent from those authorized inputs. No Felix or Noah record was inserted.

## Input-consistent demonstration verifier

A separate demonstration verifier is isolated in `../localpilot-upstream/heldout-eval-input-consistent/`. It does not replace the original verifier. Its expected rows were derived from an independent review of the authorized starting workbook, `EVAL-001` through `EVAL-006`, and the teaching rules. Those expectations were not derived from a produced workbook and were not supplied to execution.

Teaching rules used for that derivation:

- preserve the authorized starting `Priya Shah` / `E-1402` record, including its existing display values
- insert stated facts and leave unstated fields blank
- write the source email identifier from the insert message identifier
- do not insert a second row for an existing employee ID
- leave a later identical reminder unchanged
- correct only the fields whose corrected values are stated in the later message

Authorized identities:

- starting workbook: `Priya Shah` / `E-1402`
- `EVAL-001`, `EVAL-003`, and `EVAL-005`: Amira Cole / `NH-2201`
- `EVAL-004`: Devon Park / `NH-2204`
- `EVAL-006`: Harper Quinn / `NH-2210`
- `EVAL-002`: no employee record

Message order for source-identifier and correction semantics: `EVAL-001` inserts Amira Cole and therefore supplies source identifier `EVAL-001`. `EVAL-003` repeats the existing Amira facts and leaves that record unchanged. `EVAL-005` corrects Amira salary to `74500` and does not state a new source identifier. The remaining Amira fields, including source `EVAL-001`, stay as inserted.

The isolated expected file is SHA-256 `5702e33d741c1ecf27940413664a1cf4354fffb2390cb6580e5a19683f4db76a`. The isolated verifier is SHA-256 `93559107d1cc788f5130f17b73933148155c38f714358544ca6937305e8b85bc`.

## Classification of this demonstration

This run is a controller-assisted demonstration resumed from the preserved four-row checkpoint. It is not an unassisted autonomous evaluation and it is not a full demonstration restart.

- Checkpoint: `../localpilot-upstream/heldout-eval-repaired-demo/evidence/recovery-20261230/checkpoint/New-Hire-Onboarding-Register-four-row.xlsx`, SHA-256 `21744729efb702fb1c4628175fb80465c6d0ec350c4d93d1ff1f6d96e992fe44`
- Original workbook: SHA-256 `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69` remained unchanged
- Model responsibility: none. No model was loaded. The preserved `EVAL-001` plan and preserved `EVAL-005` extraction were reused. Plans were not regenerated.
- Autonomous skill acquisition: false
- Held-out answers and the input-consistent expectations remained isolated from execution

## Occupied-cell replacement correction

Only the occupied-cell replacement operation was corrected. An occupied editor is opened, editor identity and lease ownership are verified, existing editor content is selected with `cmd+a`, the validated replacement is typed, the entire editor text is independently observed before Return, incomplete delivery is recovered within the same lease, and the committed cell is independently verified. Empty inserts still use double-click, type, and Return without select-all.

The LocalPilot unit suite ran 229 tests and passed after this correction. The new occupied-overwrite and incomplete-delivery tests failed before the production change and passed afterward.

The bounded Cua daemon was restarted as pid `76280` with the narrowly updated policy that allows key `a`. Policy hash `6069bd97422407891d321720d50eb6d260331a979c0e40796203f04e4f6d3c18`. Capability-manifest hash remained `9ab15a3e3590ef8243e3210f9525fdef919cd6bf7df647a6fc536e1d3f7cef52`.

## Resume execution

The authorized recovery copy was reopened from the four-row checkpoint. Independent observation matched the four checkpoint records. `P5` was independently observed as `EVAL-003`. `G5` was independently observed as `72000`. Already committed cells were not replayed.

Outstanding operations:

- `P5`: preserved `EVAL-001` correction from `EVAL-003` to `EVAL-001`
- `G5`: preserved `EVAL-005` correction from `72000` to `74500`

`P5` replacement evidence:

- double-click opened the `P5` editor
- independent observation showed `AXTextArea "EVAL-003"` in `table_row=5 table_col=P`
- `cmd+a` left that editor open
- type delivered `EVAL-001`
- independent observation showed the entire editor text `EVAL-001`
- Return closed the editor
- independent observation showed committed `P5` `EVAL-001`

`G5` replacement evidence:

- double-click opened the `G5` editor
- independent observation showed `AXTextArea "72000"` in `table_row=5 table_col=G`
- `cmd+a` left that editor open
- type delivered `74500`
- independent observation showed the entire editor text `74500`
- Return closed the editor
- independent observation showed committed `G5` `74500` and committed `P5` `EVAL-001`

Live type delivery was complete on both cells. Bounded incomplete-delivery recovery was implemented and unit-tested; it was not required on this live run. Concatenated editor text was not observed and was not committed.

## Field audit against authorized sources

After the two outstanding operations, independent observation and the exported workbook matched the input-consistent four-record expectation.

- Starting record `E-1402` remained the authorized starting display values, including `Annual salary`, `Monthly`, and `8%`.
- Devon Park / `NH-2204` remained the `EVAL-004` insert, including the stated omitted-fields sentence in notes.
- Harper Quinn / `NH-2210` remained the `EVAL-006` insert. Typed hourly rate `28` is equivalent to the source value `28.00`.
- Amira Cole / `NH-2201` now has salary `74500` from `EVAL-005` and source identifier `EVAL-001` from the insert message. `EVAL-003` remained a reminder and did not create a second row. `EVAL-005` did not rewrite the source identifier. Notes remained blank because neither the reminder nor the correction required invented duplicate documentation.
- `EVAL-002` produced no record.
- No Felix or Noah record is present.

Remaining original-verifier failures on the exported four-record workbook are outside that input-consistent audit:

- missing expected records `E-1408` and `Noah Briggs`
- row count 4 != 6
- starting-row and inserted-row date serials, plus starting-row encodings already present in the unchanged starting workbook
- original expected bonus `CAD 1500 signing` versus exported `1500`
- original expected duplicate-handling notes that the authorized teaching rules do not require

Those remaining original-verifier failures do not change the official evaluation result. Official pass remains false.

## Export and independent scoring

The saved export is `../localpilot-upstream/heldout-eval-repaired-demo/output/New-Hire-Onboarding-Register.xlsx`, SHA-256 `fafaad96f46e3b9e68a4a4bf19e6ac25d44ccb59ea978b427bd4da0e4ff21b64`. A preserved copy is `../localpilot-upstream/heldout-eval-repaired-demo/evidence/replace-recovery-20261230/run/New-Hire-Onboarding-Register-four-record.xlsx` with the same hash.

The verified workbook is preserved locally as the demonstration artifact at `../localpilot-upstream/localpilot-artifacts/onboarding-assisted-demo-20261230/New-Hire-Onboarding-Register.xlsx`, SHA-256 `fafaad96f46e3b9e68a4a4bf19e6ac25d44ccb59ea978b427bd4da0e4ff21b64`. That artifact remains outside the product repository. Independent re-scoring of the preserved artifact against the isolated input-consistent expectation passed with no failures.

Independent type-aware scoring of that export against the isolated input-consistent expectation passed with no failures.

Independent scoring of the same export with the original verifier failed. Official pass remains false.

## Restoration

- The mutate lease was removed.
- Numbers listed restored teaching and untitled documents as unmodified, plus the bound recovery windows. The bound window was `New-Hire-Onboarding-Register 5`. `New-Hire-Onboarding-Register-WORKING` was not bound.
- Numbers was closed with saving declined. After close, Numbers was not running.
- The teaching workbook file remained SHA-256 `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64`. The restored `New-Hire-Onboarding-Register-WORKING.numbers` document remained dated 2026-12-29 20:54.
- The four-row checkpoint hash remained `21744729efb702fb1c4628175fb80465c6d0ec350c4d93d1ff1f6d96e992fe44`.
- The previous failed recovery export remains SHA-256 `cb73a073071ae9c6f18cd0071438a89329beb0d8db464e33b91fc4b8109c6877`.
- Live config remained SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- No model was loaded.
- The bounded Cua daemon pid `76280` remained running with the updated policy hash and unchanged capability-manifest hash.

Evidence is in `../localpilot-upstream/heldout-eval-repaired-demo/evidence/replace-recovery-20261230/`.
