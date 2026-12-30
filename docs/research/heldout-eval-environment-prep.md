# Held-out evaluation environment preparation

Date: 2026-12-29
Status: superseded by `docs/research/heldout-eval-prep.md`. The held-out evaluation was not executed.

## Layout

| Path | Contents | Molty access during evaluation |
| --- | --- | --- |
| `../localpilot-upstream/heldout-eval/sources/` | `EVAL-001` through `EVAL-006` `.txt` and `.eml` | Authorized source files only, after approval |
| `../localpilot-upstream/heldout-eval/workbook/New-Hire-Onboarding-Register.xlsx` | Closed starting workbook | Open from closed state; not preopened |
| `../localpilot-upstream/heldout-eval-workspace/` | Empty isolated workspace | Evaluation workspace after approval |
| `../localpilot-upstream/heldout-eval-answers/` | Expected rows, verifier, operator notes | Never |

## Hashes

- Starting workbook: `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`
- Expected-after-eval answers: `4f7fbd38a157469ccc506469b91bb256c5b607c2fa358b06aad9cb7f8eabd217`

## Isolation checks

- Live Molty workspace contains no `EVAL-*` files and no `expected-after-eval.json`.
- Isolated evaluation workspace is empty.
- Answers are outside the product tree and outside both Molty workspaces.
- The completed teaching working workbook was not copied into the evaluation environment.

## Evaluation input rule

During evaluation Molty must receive only:

- the ordinary user assignment
- authorized source files
- the learned skill
- generic execution tools

Do not provide research documentation, Cursor hints, precomputed plans, manually supplied field values, or a preopened and prepositioned workbook.

Do not run the held-out evaluation until approved.
