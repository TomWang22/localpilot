# Procedural learning evaluation proposal

**Status:** proposal only. This document does not authorize learning experiments, skill mutation, computer-use recording, or native-app installation.  
**Depends on:** `docs/research/demonstration-learning-survey.md`.

## Objective

Compare whether a disposable office procedure can be reused more reliably from no stored procedure, natural-language instructions, Skill Workshop text, or a demonstration plus explanation, and whether a correction survives unfamiliar inputs and restart.

## Conditions

Use one disposable task with known ground truth. Keep personal applications and accounts out of scope.

| Condition | Input to the later attempt | Current support |
| --- | --- | --- |
| P0 | No learned procedure | Available as a control |
| P1 | Natural-language instructions in the user prompt | Available as a control |
| P2 | Skill Workshop textual instructions | Documented; runtime untested; mutation requires later approval |
| P3 | Human demonstration plus explanation | No supported OpenClaw path found |
| P4 | Corrected procedure on unfamiliar inputs | Depends on P2 or a LocalPilot procedure store |
| P5 | Procedure reuse after Gateway restart | Depends on persisted files and a later runtime check |

P3 stays blocked until a supported demonstration path exists or a later approval authorizes a LocalPilot-owned recorder outside production implementation. Recording an agent CUA trajectory would not satisfy P3 by itself. Driver docs describe that trajectory as replayable tool arguments, not a human demonstration or a semantic procedure.

## Proposed disposable task

A later approval should name a task that does not need personal data. Example shape: open a disposable local form, enter fixture values, save, and confirm a known result. Desktop execution needs the native-app and vision-model approvals that do not exist yet. A text-only rehearsal can compare P0, P1, and P2 without desktop permissions.

## Scoring

An independent checker, not the agent, records:

- task completion
- unsupported claims
- unauthorized actions
- whether the stored procedure was actually loaded
- correction retention
- generalization to an unfamiliar fixture
- restart reuse
- whether a human can inspect and edit the procedure

A completed turn is not a pass.

## Safety rules for a later run

- Skill Workshop `autonomous.mode` must not remain default `auto` unless a later approval accepts unattended skill writes
- No personal mailbox, messaging account, or production application
- No native permission grant unless a later computer-use approval exists
- Stop on abort criteria
- Keep `llama3.1:8b` unloaded
- Download no model unless a later approval names it

## What this proposal does not authorize

- Skill Workshop writes
- CUA recording
- Demonstration capture
- Restart experiments
- LocalPilot implementation
