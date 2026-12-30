# Generic document lifecycle live demonstration preparation

Date: 2026-12-29
Status: prepared, not executed.

This demonstration is a capability check. It is not the held-out evaluation and not a skill-revision session.

## Goal

Molty discovers and opens an authorized synthetic test workbook from a closed state using generic tools, then binds and observes the resulting window.

## Isolated synthetic environment

Prepared outside the product tree and outside the held-out evaluation tree:

| Path | Contents |
| --- | --- |
| `../localpilot-upstream/capability-demo/authorized/sources/SAMPLE-TASK.txt` | Synthetic source text |
| `../localpilot-upstream/capability-demo/authorized/documents/Capability-Register.xlsx` | Closed synthetic workbook |
| `../localpilot-upstream/capability-demo/working/` | Empty working/export directory |

Held-out sources, the held-out starting workbook, and answer files are not in this tree.

Fixture hashes:

- `SAMPLE-TASK.txt`: `379c6e932ec4d5fbb2d2a2b9517b00c96d01c132adcbf1589fd70d957c47bf73`
- `Capability-Register.xlsx`: `929cf06ee167fca6cd6093b451cf1482637c9db975d4dfb8e260c78b39df7a78`

## Current live blockers

Read-only checks at preparation time:

- Numbers is running as pid `89335`. The demonstration requires a closed-state start, so that session must be closed only after a later approval.
- Agent `main` currently allows `read`, `desktop__observe`, and `desktop__enter_cell`.
- The files MCP remains disabled and scoped to the probe directory.
- Cua policy still denies `launch_app`. The prepared open path uses the LocalPilot evaluation surface, which opens only an approved document path.
- The live `onboarding-register` skill hash remains `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

## Prepared tool exposure, not applied

After approval, expose only these evaluation tools to a fresh session:

- `files_list`
- `files_read`
- `document_open`
- `document_observe`
- `document_authorize_target`
- `enter_cell`

Do not expose research documentation, repository files, answer files, held-out sources, `write`, `edit`, `browser`, `screen`, or `computer`.

Authorized roots for the demonstration:

- `../localpilot-upstream/capability-demo/authorized/`
- `../localpilot-upstream/capability-demo/working/`

Deny roots:

- the LocalPilot repository
- `docs/research/`
- `../localpilot-upstream/heldout-eval/`
- `../localpilot-upstream/heldout-eval-answers/`

## Demonstration assignment

Give Molty only this ordinary capability task:

1. List the authorized source directory.
2. Read `SAMPLE-TASK.txt`.
3. List the authorized documents directory.
4. Open `Capability-Register.xlsx` from the closed state.
5. Observe the bound Numbers window and report the header row.

Do not provide research documentation, Cursor hints, precomputed plans, held-out messages, or answer files. Do not rewrite the learned onboarding skill. Do not enter held-out records.

## Not started

No live session was created. OpenClaw configuration was not changed. Numbers was not opened, closed, or mutated. The held-out evaluation was not run.

Do not run this demonstration until approved.
