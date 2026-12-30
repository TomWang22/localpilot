# Complete-record saved-workbook verification-only result

Date: 2026-12-29
Status: completed. The already-exported working workbook was revalidated in read-only mode after type-aware date verification was implemented. All required checks passed. The assignment is closed as completed through this verification-only continuation. The original M3 blocked execution result is preserved.

The M3 continuation was accepted as successful GUI execution and completed controlled export. The remaining blocker was classified as a saved-workbook verification representation mismatch: the read-only reader returned native Excel date serial `46401` for start date `2027-01-14`.

No desktop lease was issued. No model was invoked. No GUI assignment was launched. No spreadsheet cells were modified. The plan was not regenerated. The workbook was not re-exported.

## Implementation

Type-aware saved-date verification is implemented in `src/localpilot/register.py`.

For date fields, the reader:

- Inspects workbook `date1904` metadata and uses the 1900 date system when that flag is absent.
- Inspects cell type and number format.
- Decodes native Excel date cells only when the cell is numeric and the number format is a date format.
- Accepts ISO text dates.
- Compares the decoded date with the expected ISO date.
- Rejects incorrect dates, time-bearing values, the ambiguous 1900 leap-day serial, and numeric date fields that lack a date format.

Ordinary numeric fields such as hourly rate are not converted to dates. `LiveRegisterObserver.read_saved_row` now uses the type-aware reader. Checkpoint safeguards were not changed.

Regression coverage is in `tests/test_saved_dates.py` for correct native dates, incorrect dates, both Excel date systems, ambiguous numeric date cells, and ordinary numeric fields. Unit tests: 135 OK.

## Verification-only continuation

Runtime-verified at 2026-12-29 21:11:41 EST by `scripts/run_complete_record_saved_verify.py`.

Confirmed:

- All 17 saved fields matched the existing evaluation record semantically.
- Saved start date decoded from native serial `46401` with format `yyyy-mm-dd` and the 1900 date system to `2027-01-14`.
- Saved hourly rate remained numeric `22.5`, which matches `22.50`.
- Required blanks salary, bonus, and notes remained empty.
- The Priya Shah saved row remained identical to the original workbook row 2.
- Original workbook row 3 remained empty.
- Working workbook SHA-256 remained `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64` before and after verification.
- Original workbook SHA-256 remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- The original blocked M3 task file remained `blocked` with reason `Independent saved workbook verification failed.` Its SHA-256 remained `a4b21656c331d1ffabb60a60eaab93a358c64508c1737a16a5ce5c37a6825aea`.
- `lease.json` remained absent.

Evidence is preserved under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/execution-enter-cell-m3-verification/`

including `approval.json`, `evidence/verification-result.json`, and `evidence/preserved-blocked-execution.json`.

The original blocked M3 task remains at:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/execution-enter-cell-m3-continuation/tasks/complete-register-record.json`

Do not start another GUI assignment without a new approval.
