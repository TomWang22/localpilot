# Complete-record execution initiation inspection

Date: 2026-12-29
Status: inspected. The accepted execution failure is preserved. Extraction, planning, header canonicalization, and skill development were not reopened.

The failed run is `docs/research/complete-onboarding-record-execution-result.md`. The successful comparison is the accepted single-cell entry in `docs/research/desktop-targeted-observation.md`, with evidence in `../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/semantic-entry/result/`.

## Failed execute turn

Session `agent:main:dashboard:38b24ab6-a505-4f87-80a6-29e9d319d552` / `e905c49b-b0ff-4633-ba9d-0a083b9c305c`.

The controller prompt began `A validated plan is stored.` It asked Molty to enter every remaining row-3 cell and included the full 17-cell plan. Remaining cells were listed as `A` through `Q`, including the preserved name cell and the required blank cells.

Provider-visible tools were `desktop__act`, `desktop__observe`, `read`, `session_status`, and `skills_read`.

The assistant message contained one text part and no `toolCall` part:

`Checking the config first. I'll read the teaching file to get the employee details before acting on the onboarding register.`

Recorded provider fields:

- `stopReason`: `stop`
- content types: `text` only
- usage: 4616 prompt tokens, 25 output tokens, 4641 total
- controller `tool_calls`: empty
- controller `last_stop_reason`: `stop`

The trajectory end marker also recorded `stopReason` `stop`. OpenClaw did not drop a tool call. The model finished with a statement of intent and no tool invocation.

## Successful single-cell turn

Session `agent:main:dashboard:d0d7caf9-fd26-445c-ba76-2597f5768785` / `5472d59b-8ef0-4a54-9f1b-790cc9159598`.

The assignment named one window, one cell, and one value. It required this sequence:

1. `desktop__observe`, then `desktop__act` `double_click`
2. `desktop__observe`, then `desktop__act` `type`
3. `desktop__observe`, then `desktop__act` `key` `return`
4. `desktop__observe` and report the committed value

Each action used `table_row` and `table_col` from the preceding observation.

Provider-visible tools were the same five tools as the failed execute turn.

The first seven assistant messages each contained one `toolCall` and `stopReason` `toolUse`: observe, `double_click`, observe, `type`, observe, `key` `return`, observe. The final assistant message was text with `stopReason` `stop`, after the seven verified calls.

## Comparison

| Item | Successful single-cell | Failed complete-record execute |
| --- | --- | --- |
| Scope | One cell, one value, numbered observe/act sequence | Entire remaining row and full stored plan |
| First model finish | `toolUse` with `desktop__observe` | `stop` with text only |
| Tool calls | Seven, all `verified_success` | None |
| Provider tools | Same five tools | Same five tools |
| Tool-call handling | `toolCall` parts recorded and executed | No `toolCall` part to handle |

The observed failure is execution initiation. The persisted plan was not the blocker. The next controller strategy therefore dispatches one bounded cell-entry instruction at a time, using the successful single-cell interaction pattern, while Molty still performs the desktop calls.
