# Complete-record dispatch-gate implementation

Date: 2026-12-29
Status: implemented and tested. Live execution was not started.

The accepted continuation failure is preserved in `docs/research/complete-onboarding-record-execution-continuation-result.md`. Two findings were separated: a model protocol failure, and a controller outcome-classification defect.

## Outcome handling

`not_started` is classified as a confirmed pre-dispatch rejection. It is not recorded as an unresolved dispatched mutation.

`dispatched_unverified` means the action was sent. Independent readback is required before deciding whether the effect succeeded.

`unknown`, `timeout`, `cancelled`, and `verified_failure` remain uncertain dispatched outcomes.

## Dispatch-time sequence

A per-cell state machine now enforces:

1. observe target
2. `double_click`
3. observe editor
4. `type`
5. verify exact editor text
6. `return`
7. independent committed-value verification
8. checkpoint

The live desktop MCP path is gated by `scripts/desktop_dispatch_gate.py`. Molty still invokes `desktop__observe` and `desktop__act`. The gate refuses stale `type`, refuses `return` when the independently observed editor text does not match, refuses progression after a rejected or unverified operation until observe reconciles the GUI, allows one bounded recovery after a confirmed pre-dispatch rejection, and does not replay a dispatched operation.

## Tests executed

Runtime-verified on 2026-12-29: LocalPilot suite, 110 tests, OK. The new tests first failed on the missing outcome and gate modules, on `not_started` being recorded as unresolved, and on `dispatched_unverified` Return blocking checkpointing.
