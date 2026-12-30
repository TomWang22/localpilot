# Generic filesystem and document lifecycle implementation

Date: 2026-12-29
Status: implemented and tested offline. The live capability demonstration was not run.

This record covers the approved generic capabilities required before held-out evaluation. It does not authorize a live desktop demonstration, skill revision, or held-out evaluation.

## Scope

Implemented:

- Authorized directory discovery and text-file reading
- Opening an approved existing document from a closed state
- Binding the resulting application window
- Generic document observation
- Dynamic target authorization after independent observation
- Reuse of the verified compound `enter_cell` GUI transaction
- Controlled export and independent saved-row verification

Not implemented:

- A new onboarding-specific execution engine
- Live OpenClaw tool exposure
- Live Numbers open, observe, mutate, save, or export
- Held-out evaluation
- Learned-skill rewrite

## Reusable execution path

The reusable GUI path no longer hardcodes the teaching workbook title, row 3, or TEACH-002 assignment requirements.

- `enter_cell` observes the bound window from the published target.
- Missing `table_row` is refused instead of defaulting to row 3.
- Preserved columns come from the published target.
- Saved-row verification uses the requested row.
- Cell-entry prompts take the supplied window and row.

The historical TEACH-002 staged controller, extraction contract, and plan schema remain in place for the completed teaching assignment. They are not the evaluation execution path.

## Evaluation tool surface

`localpilot.evaluation_surface.EvaluationSurface` exposes:

- `files_list`
- `files_read`
- `document_open`
- `document_bind`
- `document_observe`
- `document_authorize_target`
- `enter_cell`
- `document_export`
- `document_verify`

`scripts/evaluation_mcp.py` serves that surface. Live OpenClaw configuration was not changed.

Unauthorized directories, research documentation, repository files, answer files, path traversal, and symlink escapes are refused. Binary workbooks cannot be read as text; they are opened through the document lifecycle.

## Tests

Synthetic fixtures use `Capability-Register.xlsx` and `SAMPLE-TASK.txt`. Held-out `EVAL-*` sources and answers were not copied into the product tree or the capability-demo fixtures.

`python3 -m unittest discover -s tests -q` ran 158 tests and passed.

## Isolation

- Held-out starting workbook hash unchanged: `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`
- Held-out answers hash unchanged: `4f7fbd38a157469ccc506469b91bb256c5b607c2fa358b06aad9cb7f8eabd217`
- Live skill hash unchanged: `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`
- Live Molty workspace still contains no `EVAL-*` files and no `expected-after-eval.json`

## Remaining live work

A separate approval is required before:

- Exposing the evaluation tools to Molty
- Closing or otherwise changing the currently running Numbers session
- Running the prepared closed-state capability demonstration
