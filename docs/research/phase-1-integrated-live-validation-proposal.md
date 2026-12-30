# Phase 1 integrated live-validation proposal

**Status:** Executed 2026-12-28 America/New_York. Result accepted in `docs/research/phase-1-integrated-live-validation-result.md`. Controller correctness held. The assignment did not succeed. Calculator retries are concluded.  
**Parent report:** `docs/research/phase-1-execution-controller-report.md`

## Purpose

Run one supervised live validation of the Phase 1 execution controller against the existing OpenClaw, Ollama, desktop adapter, and lease path.

This is not a model comparison, driver benchmark, or unattended trial.

## Proposed single validation

Use the preserved taught Calculator-to-note assignment, with a fresh session and the current restricted desktop tools.

Keep:

- `qwen3:4b-instruct`
- native Ollama
- adapter v0.3
- existing lease enforcement
- Calculator and TextEdit only
- no screenshots
- no Peekaboo
- no WhatsApp change
- no skill persistence

The controller, not OpenClaw, decides task completion.

## Success criteria

- The controller starts only after lease, approval, and fixture preconditions pass.
- A prose-only stop produces at most one continuation.
- If no structured action follows, the task ends `blocked`, not `completed`.
- If structured actions occur, completion requires independent Calculator, TextEdit, and disk checks.
- An uncertain mutation is not retried before observation.
- Cleanup restores policy, releases the lease, and leaves upstream hashes unchanged.

## Stop conditions

Stop without expanding scope if the Gateway, lease, adapter, or fixture preflight fails, or if the operator requests a safety stop.

## Approval and execution

The live run was later approved and executed once. See `docs/research/phase-1-integrated-live-validation-result.md`. That execution does not authorize another assignment.
