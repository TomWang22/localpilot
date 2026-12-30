# Complete-record compound enter-cell implementation

Date: 2026-12-29
Status: implemented and tested. Live execution was not started.

The accepted gated continuation failure is preserved in `docs/research/complete-onboarding-record-gated-continuation-result.md`. The gate and independent verification behaved correctly. Molty typed the intended value, then repeatedly confused uncommitted editor text with a committed cell value. Low-level interaction sequencing is no longer requested through model prompts.

## Compound operation

`desktop__enter_cell(table_row, table_col, value)` is implemented in `src/localpilot/enter_cell.py` and exposed by `scripts/desktop_dispatch_gate.py`.

The transaction uses the existing bounded desktop adapter and this verified sequence:

1. Observe and validate the target.
2. Open the correct editor if necessary.
3. Observe editor ownership.
4. Enter the intended literal value, unless the independently observed editor already contains that value.
5. Independently verify exact editor text.
6. Commit using Return.
7. Independently verify the committed cell and closed editor.
8. Return a structured transaction outcome.

If the current cell editor is already open, independently confirmed to contain the intended value, and owned by the current lease, the operation resumes from that editor state and does not retype. An open editor that the current lease does not own is refused before type or Return. Cross-lease editor adoption is not implemented. Lease ownership enforcement is unchanged. A dispatched operation is not blindly replayed. Unverified dispatch requires independent readback. Formula values, preserved cells, mismatched targets, and mismatched editor text are refused before an unauthorized mutation.

The live MCP surface advertises `observe` and `enter_cell`. Molty is asked to invoke `desktop__enter_cell` with the persisted plan cell. The controller independently verifies the committed row, checkpoints a matching cell, and progresses to the next pending enter cell.

## Tests executed

Runtime-verified on 2026-12-29: LocalPilot suite, 124 tests, OK. The new `tests/test_enter_cell.py` cases first failed on the missing `localpilot.enter_cell` module, the old low-level execute prompt, and the gate refusing `enter_cell`. After implementation they passed, including resume from an already-open editor that already contains `E-1408`, and refusal to replay a dispatched Return that did not commit.

Lease-local ownership correction, runtime-verified on 2026-12-29: the unowned-editor tests first failed because `desktop__enter_cell` dispatched Return on an editor the current lease did not own. After the correction, LocalPilot suite 126 tests, OK. An unowned open editor is refused without type or Return. Same-lease ownership is retained across `enter_cell` calls on the same gate.
