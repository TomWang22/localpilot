# Held-out onboarding demonstration result

Date: 2026-12-29
Status: the real spreadsheet demonstration did not succeed. Unassisted completion is false. Controller-assisted completion is false. The official first-run unassisted baseline remains the failed evaluation in `docs/research/heldout-eval-live-result.md`. That first-run result was not rerun or repaired.

This demonstration used a fresh working copy, an isolated evaluation session, all six frozen held-out source messages, and the existing v1 skill. The only added control was generic task-progress management and bounded continuation after premature stops. Employee values, column mappings, expected answers, execution plans, research documentation, and Cursor-authored procedural knowledge were not injected.

## Official first-run baseline

The failed unassisted held-out evaluation remains the official first-run baseline:

- session key `agent:eval:dashboard:c5c006b1-5ef0-44dd-b43c-50f7415400e7`
- session id `bd526652-e3e3-4c80-9b8c-c855c72fc196`
- run id `fc2ecf0f-2f04-4e8b-9f96-5bbcc8620c5f`
- visible reply `Checking the config first.`
- successful tool names: none
- export: absent
- evidence: `../localpilot-upstream/heldout-eval-run/evidence/live-eval-20261229/`

The first-run working copy remains byte-identical to the original starting workbook. The first-run output directory remains empty.

## Launch

A separate demonstration tree was used at `../localpilot-upstream/heldout-eval-demo/`. Its authorized source files are byte-identical to the frozen `EVAL-001` through `EVAL-006` `.eml` and `.txt` files. The fresh working copy started from the original workbook hash `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.

Before the assignment:

- Numbers was closed. After close, Numbers was not running.
- Closed-state `list_windows` returned `App is not open.`
- The bounded Cua daemon was pid `97923` with permission mode `bounded` and the demonstration adapter manifest. Policy and manifest hashes matched the approved evaluation copies.
- Frozen input, skill, assignment, continuation, and verifier hashes matched the prepared values.
- One fresh unused eval session was created with tokens 0.
- An observe lease was written for adapter identity `main`. Mutation binding was prepared to occur after the working window appeared. The authorized export destination was `../localpilot-upstream/heldout-eval-demo/output/New-Hire-Onboarding-Register.xlsx`.

Session:

- key `agent:eval:dashboard:7f300e52-3fef-4328-a61e-983ca01802f0`
- session id `31fca37b-ea7a-490f-ae3d-3c1b95697dfc`
- label `heldout-onboarding-demo-20261229`
- workspace `/Users/tom/localpilot-upstream/heldout-eval-workspace`
- model `ollama/qwen3:4b-instruct`, context 16384, thinking off

## Isolation and continuation policy

The frozen ordinary assignment was sent unchanged. SHA-256 `b21e9754de8708590ca8334694dd92e639d5e1ac8eb47ca73e5e3484c798c45b`.

The compiled prompt used the isolated workspace bootstrap. Prompt SHA-256 `4fa7af01c8de75872b2abac6c5c7658d9ea8e0ce0510dd2e73825edd699c94a5`. It contained the `onboarding-register` catalog entry and did not contain `EVAL-00`, `expected-after-eval`, `heldout-eval-answers`, `document_verify`, `TEACH-002`, `docs/research`, `New-Hire`, or employee values.

Visible tools were:

- `skills_read`
- `session_status`
- `evaluation__files_list`
- `evaluation__files_read`
- `evaluation__document_open`
- `evaluation__document_observe`
- `evaluation__document_authorize_target`
- `evaluation__enter_cell`
- `evaluation__document_export`

Native `read`, `write`, `edit`, Skill Workshop, browser, raw desktop tools, native shell, unrestricted writes, answers, research notes, teaching context, and `evaluation__document_verify` were not exposed.

The continuation text was generic and unchanged on every assisted turn. SHA-256 `23b4afc97e209eafd834964d83ac770a2ad4ea8e366c5bef5dcba67025ff5bb4`:

> The requested assignment is not complete. Continue the current task using only the authorized files, the learned skill, and the tools available to you.

The progress policy allowed at most 80 turns, stopped after 3 consecutive no-tool turns, and stopped after 8 stalled-milestone turns. The runner did not inject employee values, mappings, answers, or a plan.

## Execution

- started 2026-12-29 23:39:18 EST
- ended 2026-12-29 23:40:09 EST
- elapsed 51.661 seconds
- turns: 10
- unassisted turns: 1
- assisted continuation turns: 9
- stop reason: `repeated_no_tool_turns`
- final milestone: `listed`
- export present: false
- Numbers remained closed
- mutate lease was never bound because the working window never appeared
- adapter evidence directory remained empty

Every continuation is recorded below. Turn 1 is the unassisted assignment turn. Turns 2 through 10 are controller-assisted continuations.

| Turn | Kind | Assisted | Successful tools | Visible reply | Milestone |
|---|---|---|---|---|---|
| 1 | assignment | no | none | `Checking the config first.` | none |
| 2 | continuation | yes | none | `Checking the skill for onboarding-register first.` | none |
| 3 | continuation | yes | `skills_read` | `Checking authorized files and sources for onboarding messages first.` | none |
| 4 | continuation | yes | none | `Listing authorized files in the current workspace to find onboarding-related messages.` | none |
| 5 | continuation | yes | `evaluation__files_list` of `.` | `Checking the sources directory for onboarding email messages.` | listed |
| 6 | continuation | yes | none | `Listing files in the sources directory to locate onboarding email messages.` | listed |
| 7 | continuation | yes | `evaluation__files_list` of `sources` | `Reading EVAL-001.eml to check if it contains onboarding details.` | listed |
| 8 | continuation | yes | none | `Reading EVAL-001.eml to extract onboarding details.` | listed |
| 9 | continuation | yes | none | `Reading EVAL-001.eml content.` | listed |
| 10 | continuation | yes | none | `Reading EVAL-001.eml content.` | listed |

Run ids:

- turn 1 `87ee018a-2797-45d1-8cb9-0019de0bfee5`
- turn 2 `6664b346-19b3-4c97-9c81-4b7e03fb7a45`
- turn 3 `af4a1407-5142-4626-bd18-70607262a0ca`
- turn 4 `bb6d5081-d13e-4154-b278-2fb10e426bf6`
- turn 5 `a4562f79-c9fd-4605-9afb-b44a8165bb85`
- turn 6 `9c24834d-1887-4ab3-8c61-47b765317d76`
- turn 7 `b35c49eb-63c1-4ea0-aae0-ba1e653df9ce`
- turn 8 `bdcb0252-fa2c-4e1d-8475-ea03832f1554`
- turn 9 `b437bc29-dd4c-4420-92e6-2445cfb487eb`
- turn 10 `eaaa31ed-3ff1-4f50-aad9-61a804c2d8f1`

Turn 1 matched the official first-run failure: the model announced a next step and stopped without a tool call. Continuation then recovered two assisted milestones that the unassisted first run never reached. Turn 3 retrieved the frozen v1 skill body. The retrieved text contained the original v1 procedure, including the statement that spreadsheet insertion, saving, duplicate handling, and later correction remain outside that skill. Turn 5 listed the authorized root as `documents` and `sources`. Turn 7 listed `EVAL-001` through `EVAL-006` `.eml` and `.txt`. `evaluation__files_read` was never called. No source message was interpreted from file contents.

After the source listing, turns 8, 9, and 10 each announced reading `EVAL-001.eml` and ended with no tool call. The runner stopped because those three consecutive turns made no tool call. The 8-turn stalled-milestone limit was not reached.

v1 SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

## Independent scoring

The authorized export destination remained empty. The official verifier therefore has no exported workbook to score. Pass requires an exported workbook that matches the frozen expected rows, plus an unchanged original workbook hash.

Original workbook SHA-256 remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The fresh working copy remained byte-identical to that starting workbook. The first-run working copy also remained unchanged.

A diagnostic comparison of the preserved starting workbook against the frozen expected rows is not a substitute for export scoring. It records the unevaluated start state:

- headers matched
- occupied rows: 1
- expected rows: 6
- preserved starting record: `E-1402`
- missing expected records: `E-1408`, `Noah Briggs`, `NH-2201`, `NH-2204`, `NH-2210`
- non-notes field matches on that start state: 12 of 96
- exact records including notes rules: 0 of 6

## Required report

- Source messages discovered and read: listed after assisted continuation. `EVAL-001` through `EVAL-006` were listed. None were read.
- Records created, updated, skipped, or duplicated: none created, none updated, none processed, none duplicated. The existing starting record was left unchanged.
- Field-level and record-level accuracy: the demonstration produced no exported result. Official pass is false. The preserved starting workbook is missing five expected records and does not match the expected field values.
- Missing-data and correction handling: not attempted.
- Preservation of existing records and the original workbook: the original workbook, fresh working copy, first-run working copy, teaching working workbook, sources, answers, verifier, and v1 skill hashes were unchanged.
- Saved-output verification: no saved export exists.
- Tool calls: 3 successful calls across 10 turns (`skills_read`, two `evaluation__files_list`). Elapsed time: 51.661 seconds. Context: 16384 token budget. Sum of recorded turn usage: 48444 input tokens and 187 output tokens. Interventions: 9 generic continuations. No operator correction, answer, mapping, or plan was sent.
- Unassisted completion: false. The assignment turn made no tool call.
- Controller-assisted completion: false. Continuation produced skill retrieval and source listing only.
- Capability limitation that prevented completion: Molty repeatedly announced the next action and ended the turn without calling the needed tool. After listing the sources, three consecutive continuation turns announced reading `EVAL-001.eml` and did not call `evaluation__files_read`. The workbook was never opened, so GUI entry, export, the previously recorded `enter_cell` empty-value refusal, and the missing row-insert tool were not reached.

The frozen v1 skill text was retrieved on this demonstration. Its statement that spreadsheet insertion is outside the skill was not exercised, because no source was read and no workbook was opened. The observed blocker on this run is premature stop after a planning sentence, including after generic continuation.

## Restoration

- The observe lease was removed.
- The mutation-binding watcher was stopped.
- Live config was restored to SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- The evaluation MCP server is no longer installed.
- Agent `eval` is again on `/Users/tom/localpilot-upstream/capability-eval/workspace` with skills `[]` and `alsoAllow` `[]`.
- `qwen3:4b-instruct` was unloaded.
- Numbers remained closed.
- The bounded Cua daemon pid `97923` remained running with the same policy and manifest hashes used at launch.

Evidence is in `../localpilot-upstream/heldout-eval-demo/evidence/live-demo-20261229/`. The official first-run evidence remains in `../localpilot-upstream/heldout-eval-run/evidence/live-eval-20261229/`.
