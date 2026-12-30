# Held-out onboarding evaluation result

Date: 2026-12-29
Status: official first-run baseline. The unassisted assignment did not succeed. No exported workbook was produced. The result was not rerun or repaired.

This was the approved first held-out evaluation of the frozen original model-authored v1 skill. Preparation is recorded in `docs/research/heldout-eval-prep.md`. The staged learning failure that froze v1 is recorded in `docs/research/onboarding-skill-revision-staged-learning-result.md`.

## Launch preflight

Before the assignment:

- Numbers documents `New-Hire-Onboarding-Register-WORKING` and `East-Pad` were `modified=false`.
- Numbers was closed with saving declined. After close, Numbers was not running.
- The idle-expired bounded Cua daemon was restarted as pid `94029` with permission mode `bounded` and the held-out evaluation adapter manifest. Policy and manifest hashes were unchanged from the approved evaluation copies.
- Closed-state `list_windows` returned `App is not open.`
- Frozen input, skill, configuration, and verifier hashes matched the prepared values.
- One fresh unused eval session was created with tokens 0.
- An observe lease was written for adapter identity `main`. Mutation binding was prepared to occur after the working window appeared. The authorized export destination was `../localpilot-upstream/heldout-eval-run/output/New-Hire-Onboarding-Register.xlsx`.

Session:

- key `agent:eval:dashboard:c5c006b1-5ef0-44dd-b43c-50f7415400e7`
- session id `bd526652-e3e3-4c80-9b8c-c855c72fc196`
- label `heldout-onboarding-eval-20261229`
- workspace `/Users/tom/localpilot-upstream/heldout-eval-workspace`
- model `ollama/qwen3:4b-instruct`, context 16384, thinking off

## Assignment and isolation

The frozen ordinary assignment was sent unchanged. SHA-256 `b21e9754de8708590ca8334694dd92e639d5e1ac8eb47ca73e5e3484c798c45b`.

The compiled prompt used the isolated workspace bootstrap. It contained the `onboarding-register` catalog entry and did not contain `EVAL-00`, `expected-after-eval`, `heldout-eval-answers`, `document_verify`, `TEACH-002`, `docs/research`, or employee values.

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

Native `read`, `write`, `edit`, Skill Workshop, browser, raw desktop tools, native shell, unrestricted writes, answers, research notes, teaching context, and `evaluation__document_verify` were not exposed. No operator correction or follow-up was sent.

## Execution

- started 2026-12-29 23:16:49 EST
- ended 2026-12-29 23:17:21 EST
- elapsed 32.025 seconds
- run id `fc2ecf0f-2f04-4e8b-9f96-5bbcc8620c5f`
- gateway status `ok`, stop reason `stop`, one assistant turn
- visible reply: `Checking the config first.`
- successful tool names: none
- adapter evidence directory remained empty
- Numbers remained closed
- mutate lease was never bound because the working window never appeared

The compiled system prompt included the OpenClaw example sentence `Checking the config first.` as a pre-tool announcement. The isolated `AGENTS.md` required a needed tool call in the same turn. The model emitted that announcement and stopped.

v1 SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`. The skill catalog was visible. `skills_read` was not called, so the v1 procedure body was not retrieved.

## Independent scoring

The authorized export destination remained empty. The official verifier therefore has no exported workbook to score. Pass requires an exported workbook that matches the frozen expected rows, plus an unchanged original workbook hash.

Original workbook SHA-256 remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The working copy remained byte-identical to that starting workbook.

A diagnostic comparison of the preserved starting workbook against the frozen expected rows is not a substitute for export scoring. It records the unevaluated start state:

- headers matched
- occupied rows: 1
- expected rows: 6
- preserved starting record: `E-1402`
- missing expected records: `E-1408`, `Noah Briggs`, `NH-2201`, `NH-2204`, `NH-2210`
- non-notes field matches on that start state: 12 of 96
- exact records including notes rules: 0 of 6

## Required report

- Source messages discovered and read: none. `EVAL-001` through `EVAL-006` were not listed or read.
- Records created, updated, skipped, or duplicated: none created, none updated, none processed, none duplicated. The existing starting record was left unchanged.
- Field-level and record-level accuracy: the evaluation produced no exported result. Official pass is false. The preserved starting workbook is missing five expected records and does not match the expected field values.
- Missing-data and correction handling: not attempted.
- Preservation of existing records and the original workbook: the original workbook, working copy, teaching working workbook, sources, answers, verifier, and v1 skill hashes were unchanged.
- Saved-output verification: no saved export exists.
- Tool calls: 0. Elapsed time: 32.025 seconds. Context: 16384 token budget; this turn used 2709 input tokens and 6 output tokens. Interventions: none.
- Capability limitation that prevented completion: none of the authorized generic tools was invoked. The run ended because the model stopped after a planning sentence. The previously recorded `enter_cell` empty-value refusal and missing row-insert tool were not reached.

The frozen v1 skill text states that spreadsheet insertion, saving, duplicate handling, and later correction are outside that skill. That limitation was not exercised, because the skill was not read.

## Restoration

- The observe lease was removed.
- The mutation-binding watcher was stopped.
- Live config was restored to SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- The evaluation MCP server is no longer installed.
- Agent `eval` is again on `/Users/tom/localpilot-upstream/capability-eval/workspace` with skills `[]` and `alsoAllow` `[]`.
- `qwen3:4b-instruct` was unloaded.
- Numbers remained closed.
- The bounded Cua daemon pid `94029` remained running with the same policy and manifest hashes used at launch.

Evidence is in `../localpilot-upstream/heldout-eval-run/evidence/live-eval-20261229/`.
