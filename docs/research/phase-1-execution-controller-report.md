# LocalPilot Phase 1 execution-controller report

**Status:** Implemented 2026-12-28 America/New_York. Mocked tests passed. The live evaluation is accepted in `docs/research/phase-1-integrated-live-validation-result.md`. The controller boundary held. The assignment did not succeed. Calculator retries are concluded. The controller is preserved.  
**ADR:** `docs/adr/ADR-0001-phase1-execution-controller.md`  
**Parent findings:** `docs/research/openclaw-supervised-teach-reuse-execution-architecture.md`  
**Live-validation proposal:** `docs/research/phase-1-integrated-live-validation-proposal.md`

## Research conclusion

Standalone OpenClaw computer-use research is concluded. The accepted finding is that OpenClaw can complete a conversational turn without completing a desktop task. The preserved failure remains `Checking the Calculator first.` with stop reason `stop`, 6 output tokens, and no desktop tool call.

## What was implemented

LocalPilot Phase 1 is a thin execution controller in `src/localpilot/`. It is separate from upstream OpenClaw.

The controller:

- Persists tasks in `pending`, `running`, `awaiting_approval`, `verifying`, `completed`, `blocked`, `failed`, and `cancelled`
- Uses a generic contract: objective, permitted applications and tools, procedure guidance, preconditions, completion criteria, action budget, timeout, and approval requirements
- Treats OpenClaw turn completion as distinct from independently verified task completion
- Allows at most one continuation after a prose-only stop, then marks the task `blocked`
- Records tool calls, outcomes, unresolved mutations, and verification evidence
- Refuses to retry an uncertain mutation before observation
- Accepts learned-procedure guidance through `LearnedProcedure` without demonstration capture or skill persistence

The existing desktop adapter, lease files, OpenClaw configuration, native Ollama integration, and `qwen3:4b-instruct` were not modified.

## Test evidence

Command:

```bash
python3 -m unittest discover -s tests -v
```

Result after the live-client work: 32 tests, 0 failures.

The preserved prose-only fixture is `tests/fixtures/prose_only_failure.json`. The controller issued one continuation and then blocked the task. It did not mark the task completed.

These tests use mocked OpenClaw responses, preserved Gateway JSON, and desktop observations. They are not by themselves end-to-end acceptance.

## Live client

`src/localpilot/openclaw_gateway.py` connects the controller to the existing Gateway with `openclaw agent --json` and session history. `src/localpilot/live_ports.py` reads lease state and independently observes Calculator, TextEdit, and disk. Runtime paths come from the environment. The client does not override the model and does not use `--local`.

## Live evaluation

The accepted live evaluation is recorded in `docs/research/phase-1-integrated-live-validation-result.md`. The controller issued one continuation, independently verified the unfinished desktop state, and marked the task `blocked`. The assignment did not succeed. Calculator retries are concluded. Current capability mapping is `docs/research/capability-exploration-map.md`.

## What this phase does not include

- Peekaboo, WhatsApp routing, unattended operation, or skill persistence
- A final LocalPilot product stack

## Remaining risks

- A live OpenClaw turn can end with stop reason `stop` after a structured observe and a false completion claim. The current controller then blocks because independent verification failed.
- Mocked success does not prove that later live assignments will complete.
