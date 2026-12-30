# Type-aware export verification

Date: 2026-12-30
Status: documented separately from the original independent verifier. Previous official scores are unchanged.

The original independent verifier remains `../localpilot-upstream/heldout-eval-answers/verify_register.py`, SHA-256 `0f122627cac8a674475b0be342296c5c48436129f0798d3d54fd02b02b2c9934`. That verifier reads cell values as stored text or numbers and does not decode native Excel date serials or percentage fractions. Previous official scores used that original verifier and are preserved.

## Why a separate type-aware check exists

A Numbers export of the starting register stores some display values as native Excel types. On the preserved staged-demo export `../localpilot-upstream/heldout-eval-staged-demo/output/New-Hire-Onboarding-Register.xlsx`:

- start date cell `F2` is numeric serial `46399` with date format `yyyy-mm-dd`
- bonus cell `L2` is numeric `0.08` with builtin Excel percent format `9` (`0%`)

The original verifier reported those stored values as `46399` and `0.08`. After this change, `localpilot.typed_export.typed_export_values` decodes that same preserved export to start date `2027-01-12` and bonus `8%`. Compensation basis remained `Annual salary`. Pay frequency remained `Monthly`. Those display strings are not rewritten to `salary` or `monthly`.

## What changed

- `src/localpilot/register.py` now maps builtin Excel percent formats `9` and `10`.
- `src/localpilot/typed_export.py` decodes native dates and percentages for independent export checks.
- Unit tests cover fixture workbooks with native dates, custom percent formats, and builtin percent format `9`.

## What did not change

- Original verifier source and hash
- Frozen expected-after-eval answers
- Previous official first-run, ordinary-prompt, 4B structured, 8B structured, and staged-demo scores
- Spreadsheet mutation path: cells are still entered through the Numbers GUI

Future demonstrations should record both the original verifier result and the type-aware result. A type-aware pass does not rewrite an earlier original-verifier failure.
