# Held-out fixture discrepancy

Date: 2026-12-30
Status: confirmed. The official unassisted evaluation remains the failed result in `docs/research/heldout-eval-live-result.md`. That official result is not rewritten.

The frozen expected output `../localpilot-upstream/heldout-eval-answers/expected-after-eval.json` contains six records. The authorized starting workbook contains only `Priya Shah` / `E-1402`. The six authorized source messages support only three additional identities:

- `EVAL-001`, `EVAL-003`, and `EVAL-005`: Amira Cole / `NH-2201`
- `EVAL-004`: Devon Park / `NH-2204`
- `EVAL-006`: Harper Quinn / `NH-2210`
- `EVAL-002`: no employee record

`Felix Ortega` / `E-1408` and `Noah Briggs` are absent from the authorized starting workbook and from `EVAL-001` through `EVAL-006`. The six-record expected rows cite `TEACH-002` and `TEACH-004`. Those teaching messages were not authorized held-out evaluation input. The six-record expected output is therefore inconsistent with the authorized starting workbook and six source messages.

No Felix or Noah record was invented to close that gap. The original verifier `../localpilot-upstream/heldout-eval-answers/verify_register.py` remains SHA-256 `0f122627cac8a674475b0be342296c5c48436129f0798d3d54fd02b02b2c9934` and is unchanged.

A separate input-consistent demonstration verifier is isolated in `../localpilot-upstream/heldout-eval-input-consistent/`. Its expected rows were derived from the authorized starting workbook, the six source messages, and the teaching rules. Those expectations were not derived from a produced demonstration workbook and are not supplied to execution.
