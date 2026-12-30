# Held-out action-selection investigation and structured demonstration result

Date: 2026-12-30
Status: the structured-action demonstration did not succeed. Official pass is false. The official unassisted first-run baseline remains the failed evaluation in `docs/research/heldout-eval-live-result.md`. The ordinary-prompt continuation demonstration remains the failed result in `docs/research/heldout-eval-demo-result.md`. Neither failed trajectory was rerun or repaired.

This step preserved both failed evaluation trajectories, inspected why `qwen3:4b-instruct` announced a next action and stopped without a tool call, and tested constrained structured output, explicit tool selection, and a separate generic action-selection loop. The six-email spreadsheet demonstration then used that loop with the existing filesystem, document lifecycle, and verified GUI tools. Employee values, column mappings, expected answers, and onboarding-specific plans were not injected.

## Preserved failed trajectories

The official first-run trajectory remains SHA-256 `9bb34010de92a23646aa3f0231620b948716fec20ac8a97537a2996c1480e9b1`. The ordinary-prompt demonstration trajectory remains SHA-256 `838c4c5d9e6d022b29e7a374b34ae1cb00d494f52201acbf16981f2bf0bec3b5`. Byte-identical preserved copies are in `../localpilot-upstream/heldout-eval-action-selection/evidence/preserved/`.

The original runs did not store raw Ollama HTTP bytes. Inspection therefore used the OpenClaw-parsed assistant messages plus a reconstructed native `/api/chat` request.

## Why the model announced a plan and stopped

On the official first run, OpenClaw recorded assistant text `Checking the config first.`, `stopReason=stop`, and usage 2709 input / 6 output. That sentence is the OpenClaw system-prompt example under Tool Call Style: `Before each tool batch, tell the user in one short sentence what you are doing next (e.g. "Checking the config first.").`

The reconstructed native request sent the preserved compiled system prompt, runtime context, frozen assignment, and 9 tools to `http://127.0.0.1:11434/api/chat` with `think:false`, `num_ctx:16384`, and `num_predict:2048`. Ollama returned HTTP 200, content exactly `Checking the config first.`, no `tool_calls`, `done_reason=stop`, `eval_count=6`, and `prompt_eval_count=2674`. The announcement-only stop is the model's provider response. OpenClaw did not drop a tool call.

The installed OpenClaw Ollama runtime talks to the native `/api/chat` API. When tools are present, `resolveOllamaRequestFormat` sets `omitsResponseFormat: true` and omits `format`. Constrained JSON schema output therefore cannot be applied on the ordinary OpenClaw tool-calling path.

Ollama 0.22.0 native `/api/chat` has no `tool_choice` field. A reconstructed compiled-prompt request that included `tool_choice: "required"` still returned HTTP 200, content `Checking the config first.`, and no tool call.

## Structured selection probes

Hardware for these probes and the later demonstration: Apple M2 Pro, 16 GB RAM, 12 cores. Model: already-downloaded `qwen3:4b-instruct`. No additional model was downloaded or loaded.

Generic short-task probes, five trials each:

| Condition | Executable structured action |
| --- | --- |
| Native tools, plain prompt | 5/5 `list_dir` |
| Native tools plus the announcement sentence | 5/5 announcement plus `list_dir` |
| Prompt instruction that a tool call is required | 5/5 `list_dir` |
| Constrained JSON schema, no native tools | 5/5 valid JSON `list_dir` |
| Native tools plus JSON schema together | 0/5 native tool calls; JSON text, sometimes truncated |

The announcement instruction alone does not prevent tool calls on a short generic task. Combining native tools with a JSON schema does not produce native tool calls.

Compiled held-out prompt probes:

| Condition | Result |
| --- | --- |
| Native tools plus `tool_choice: "required"` | announcement only; no tool call |
| Native tools plus an explicit must-call instruction | 5/5 native `session_status` tool calls |
| Compiled prompt plus constrained JSON schema | 5/5 valid JSON `session_status` |

A generic JSON action loop using the real evaluation tool names, the frozen assignment, and the frozen v1 skill, without GUI execution, produced 5/5 valid first steps and then independently selected skill retrieval, source listing, all six `.eml` reads, a refused invented workbook path, a documents listing, and the real workbook path. After that refused open, the model recovered without an injected filename.

These probes show that constrained structured output and a separate generic action-selection loop can produce executable tool requests with this 4B model. Explicit prompt-level tool selection can also produce a first native tool call under the compiled prompt. Native `tool_choice` is unavailable on the OpenClaw/Ollama path.

## Structured six-email demonstration

A fresh tree was used at `../localpilot-upstream/heldout-eval-structured-demo/`. Authorized sources are byte-identical to frozen `EVAL-001` through `EVAL-006`. The fresh working copy started from original workbook hash `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The frozen assignment was sent unchanged. SHA-256 `b21e9754de8708590ca8334694dd92e639d5e1ac8eb47ca73e5e3484c798c45b`.

The loop asked `qwen3:4b-instruct` for JSON `{tool, arguments}` under a generic action-selection prompt. LocalPilot validated the schema and executed the existing evaluation tools. The model remained responsible for tool choice, arguments, source interpretation, and business decisions. Ordinary-prompt continuation was not used. `evaluation__document_verify` was not exposed.

Visible tools were `skills_read`, `session_status`, `evaluation__files_list`, `evaluation__files_read`, `evaluation__document_open`, `evaluation__document_observe`, `evaluation__document_authorize_target`, `evaluation__enter_cell`, and `evaluation__document_export`.

Before the assignment, Numbers was closed, closed-state `list_windows` returned `App is not open.`, and an observe lease was written. The bounded Cua daemon remained pid `97923`. After open, a mutate lease bound to the window titled `New-Hire-Onboarding-Register-WORKING`.

## Demonstration execution

- started 2026-12-30 00:05:00 EST
- ended 2026-12-30 00:06:26 EST
- elapsed 86.573 seconds
- steps: 46
- invalid JSON actions: 0
- stop reason: `export_present`
- `evaluation__enter_cell` calls: 0
- successful authorizations: 0 of 19

The model selected executable actions through discovery and open:

1. `session_status`
2. `skills_read` of `onboarding-register`
3. listed `.` and `sources`
4. read `sources/EVAL-001.eml`
5. attempted `documents/register.xlsx`, which was refused
6. listed `documents`
7. opened `documents/New-Hire-Onboarding-Register.xlsx`

It then observed repeatedly, using `within` values such as `A1:F6`. Those observations returned container candidates and no table cells, because `within` is an accessibility container selector and the default is `AXTable`. Authorization then failed: 4 header-row refusals and 15 `The requested cell was not independently observed.` refusals. The model never selected `evaluation__enter_cell`. After row 10 authorization failed, it exported.

`EVAL-002` through `EVAL-006` were listed and not read. The retrieved v1 skill still states that spreadsheet insertion, saving, duplicate handling, and later correction remain outside that skill.

## Binding and export contamination

`document_open` reported a successful bind to window `New-Hire-Onboarding-Register-WORKING`, window id `25623`. After the run, Numbers had two documents: `New-Hire-Onboarding-Register 2` and `New-Hire-Onboarding-Register-WORKING`. Adapter `list_windows` showed both titles. Launching Numbers restored the teaching document `New-Hire-Onboarding-Register-WORKING.numbers`. The lifecycle binder accepts a substring match on the opened file stem `New-Hire-Onboarding-Register`, so it bound the restored teaching window rather than the freshly opened held-out workbook.

The authorized working copy remained byte-identical to the starting workbook. The export file hash is `eb54c0367c08088c282709212049a7a48622b0704462055ede98eb2342151499`. That export contains the teaching record `E-1408` in addition to the starting `E-1402` record. The export is not a completed held-out register and is not a valid demonstration of held-out GUI entry. Desktop components were not redesigned.

## Independent scoring

The official verifier reports pass false for the exported workbook. Pass requires an exported workbook that matches the frozen expected rows, plus an unchanged original workbook hash.

Original workbook SHA-256 remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The fresh working copy remained byte-identical to that starting workbook. The first-run working copy and ordinary-prompt demonstration working copy also remained unchanged.

A diagnostic comparison of the preserved starting workbook is not a substitute for export scoring:

- occupied rows: 1
- expected rows: 6
- preserved starting record: `E-1402`
- missing expected records: `E-1408`, `Noah Briggs`, `NH-2201`, `NH-2204`, `NH-2210`

The contaminated export has two occupied rows and is missing `NH-2201`, `NH-2204`, `NH-2210`, and `Noah Briggs`.

## Required report

- Source messages discovered and read: `EVAL-001` through `EVAL-006` were listed. Only `EVAL-001.eml` was read.
- Records created, updated, skipped, or duplicated: none created or updated in the held-out working copy. No `enter_cell` call was made.
- Field-level and record-level accuracy: official pass is false. The held-out working copy is unchanged. The exported file is a contaminated Numbers export of the restored teaching document.
- Missing-data and correction handling: not attempted.
- Preservation of existing records and the original workbook: the original workbook, fresh working copy, first-run working copy, ordinary-prompt demonstration working copy, teaching working package, sources, answers, verifier, and v1 skill hashes were unchanged. The teaching working package hash after close remained `e7dc9c071b044e0b14cbf25490b83311206194f610c948ae2ed5b7fae9757f7c`.
- Saved-output verification: an export file exists, but it is not a valid held-out result.
- Tool calls: 46 structured actions, all valid JSON. Successful held-out mutations: none. Elapsed time: 86.573 seconds. Sum of recorded step usage: 261636 prompt tokens and 1457 output tokens. Context budget: 16384.
- Unassisted ordinary OpenClaw completion: not retried. The official first-run baseline remains failed.
- Structured-loop completion: false.
- Capability limitation that prevented completion: `qwen3:4b-instruct` can emit executable structured actions, but on this demonstration it did not read the remaining sources, did not supply observe arguments that returned table cells, and did not authorize or enter any cell. Separately, Numbers restored the teaching document on launch, and the existing substring window binder attached to that teaching window.

## 4B limitation and local-model recommendation

The current 4B model cannot reliably support this held-out architecture end to end. Constrained JSON selection and a generic action-selection loop remove the announcement-only stop and can produce executable discovery requests. They do not make this 4B model reliably choose observe, authorize, and enter-cell arguments, or finish source interpretation for all six messages.

The next already-downloaded local candidate is `llama3.1:8b`. It reports completion and tools capability and is already on this machine. It was not loaded in this investigation, because loading it still requires approval. If a later approved comparison shows that 8B is still insufficient, a stronger tools-capable model in the 8B to 14B class is the practical next download for this M2 Pro with 16 GB unified memory. No model was downloaded here.

## Restoration

- The mutate lease was removed.
- The mutation-binding watcher was stopped.
- Numbers was closed with saving declined. After close, Numbers was not running.
- Live config remained SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.
- The evaluation MCP server is not installed.
- Agent `eval` remains on `/Users/tom/localpilot-upstream/capability-eval/workspace` with skills `[]` and `alsoAllow` `[]`.
- `qwen3:4b-instruct` was unloaded.
- The bounded Cua daemon pid `97923` remained running with the same policy and manifest hashes used at launch.

Evidence is in `../localpilot-upstream/heldout-eval-action-selection/evidence/` and `../localpilot-upstream/heldout-eval-structured-demo/evidence/live-structured-demo-20261229/`. The official first-run evidence remains in `../localpilot-upstream/heldout-eval-run/evidence/live-eval-20261229/`. The ordinary-prompt demonstration evidence remains in `../localpilot-upstream/heldout-eval-demo/evidence/live-demo-20261229/`.
