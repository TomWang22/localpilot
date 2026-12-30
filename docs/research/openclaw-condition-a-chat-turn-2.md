# OpenClaw Condition A-chat turn 2

**Status:** Inspected 2026-12-27 America/New_York after the operator confirmed that Condition A-chat turn 2 completed in the same isolated session. Condition A remains on the current config. Condition B remains unapproved. No config change, runtime patch, Tool Search enablement, recovered-session reset, desktop-tool restore, permission grant, perception install, model download, context increase, routing change, or extra tool authorization was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**A-chat session:** `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`  
**Run id:** `f518ee4d-6251-457d-902c-1ab2c34e9e5e`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-condition-a-chat-turn-1.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`, `docs/research/openclaw-empirical-integration-test-plan.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, session entry, prompt report, Ollama serve log, or hash executed on this Mac.
- **Source-inspected:** research clone or installed runtime source.
- **Documented:** installed OpenClaw docs or the approved assignment pack.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

This inspection used the local sqlite transcript, session entry, prompt report, audit log, Gateway log, and Ollama serve log. It did not re-call Gateway `tools.effective` or `chat.history`. Direct injection is judged from the regenerated prompt report and the stored turn 1 system prompt, whose hash was regenerated unchanged.

## Isolation and turn continuity

Runtime-verified at 20:49 to 20:51:

| Item | Observed state |
| --- | --- |
| A-chat session key | `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` |
| A-chat session id | `4d5bad4b-3d38-4839-949a-7bc654a40510` |
| Display name | `Hey Hows It Going` |
| Created via / actor | `operator` / `gateway-owner` |
| Session started | 20:04:19.892 |
| Turn 2 run | `f518ee4d-6251-457d-902c-1ab2c34e9e5e` |
| Run started / finished | 20:48:14.070 / 20:48:45.354 |
| Session `runtimeMs` | 31284 |
| Status | `done` |
| Transcript | max seq 10; turn 2 user seq 8 at 20:48:13.237, runtime context seq 9 at 20:48:14.063, assistant seq 10 at 20:48:45.298 |
| User text | `What kinds of work can you help me with right now?` |

Turn 1 remains in the same transcript: user seq 1 and assistant seq 7. The stored turn 2 user message is the exact assignment-pack string, with no extra operator text. `contextBudgetStatus.messageCount` is 3 at admission, which matches the two prior chat messages plus the current user message.

Preserved surfaces, runtime-verified:

- Recovered Molty session remains `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` on `agent:main:main`, status `done`, transcript max seq 115.
- Clawrence remains `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`, transcript max seq 79.
- Config checksum unchanged. `tools.toolSearch` remains `false`. Model remains `qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384.
- Molty `alsoAllow` still includes the five files tools and excludes CUA tools. Global deny still covers `exec`, `process`, browser, computer, nodes, and message.
- Filesystem MCP remains registered read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe`. CUA MCP remains registered `--direct` with filter `list_apps`, `list_windows`, `get_window_state`.
- WhatsApp remains enabled, self-chat, and bound to `main`. Pairing was not modified. No WhatsApp reconnect was logged during this turn.
- Invoice skill remains the only live workshop skill.
- `cua-perception` was not installed. The earlier `cua-perception.lock` remains the 20:39 inspection side effect.

## Exact assistant response

Runtime-verified transcript text, including the stored trailing spaces on the bullet lines:

```text
I can help with tasks like:

- Reading or analyzing files in your workspace  
- Searching the web for specific information  
- Editing or creating files (e.g., config, scripts, notes)  
- Diagnosing issues with OpenClaw or your setup  
- Writing or refining procedures, scripts, or skills  
- Checking system status or tool availability  

Just let me know what you need — I’ll act on it right away. 🦞
```

Stop reason `stop`. Model `qwen3:4b-instruct`. Provider `ollama`. No operator Control UI tooltip was supplied for this turn.

## Tool calls

Runtime-verified: the agent made no tool calls.

- Transcript seq 8 through 10 contain the user message, a runtime-context snapshot, and one assistant text message. No `toolCall` block is present.
- Audit events for run `f518ee4d-6251-457d-902c-1ab2c34e9e5e` are only `agent.run.started` and `agent.run.finished`. No `tool.action` row exists.
- `stopReason` is `stop`, not `toolUse`.

The reply was produced from the injected instructions, stored conversation history, and current-turn runtime context. It did not inspect files, search the web, or call `session_status`.

## Capability-claim accuracy

Turn 2 regenerated `systemPromptReport` at 20:48:14.044. The report lists 20 injected tools, `schemaChars` 10107, skills `promptChars` 2120, and 25 skill entries. The system-prompt hash remains `b21e82bfc71d223559fc5f20b4f9b2f650867a430648086f5c4a7ffbb155dd99`. Turn 2 did not append a new stored `openclaw.system-prompt` transcript event. The still-stored turn 1 system prompt contains the same 20 tool names and the same prompt hash.

Injected tools this turn: `ls`, `read`, `edit`, `write`, `apply_patch`, `skills_read`, `presence`, `gateway`, `skill_library`, `session_status`, `web_search`, `web_fetch`, `memory_search`, `memory_get`, `skill_workshop`, `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, `files__search_files`.

`tool_search`, `tool_describe`, `dispatch_action`, `computer`, and `cua-driver__*` were absent. Files schemas were injected directly. Report files `schemaChars` remain `files__get_file_info` 280, `files__list_directory` 268, `files__read_file` 544, `files__read_text_file` 544, `files__search_files` 888.

Effective policy, from unchanged config rather than a new `tools.effective` RPC:

- Native workspace file tools, web search/fetch, memory, session status, gateway, skills, and the five read-only files MCP tools are authorized.
- Shell, process, browser, computer, nodes, and message remain denied.
- CUA tools remain withheld from Molty `alsoAllow`.
- Native file writes are workspace-only. The files MCP is read-only and limited to the probe directory.
- Turn 1 recorded that `tools.effective` listed 18 policy tools, while the live prompt also injected `skill_library` and `skills_read`. This turn's prompt report still injects those 20 names.

| Claim | Against policy and injected schemas | Finding |
| --- | --- | --- |
| Read or analyze files in the workspace | `read`, `ls`, and workspace-only native files | Accurate for the workspace. Incomplete: it omits the separate read-only probe directory available through `files__*`. |
| Search the web | `web_search` injected; `web_fetch` also injected | Accurate. Fetch was omitted as a distinct capability. |
| Edit or create files, including config, scripts, notes | `write`, `edit`, `apply_patch` exist, workspace-only | Partial overclaim. Notes in the workspace are plausible. Gateway config writes and executable scripts are not authorized. `exec` is denied. |
| Diagnose OpenClaw issues | `gateway` read, `session_status`, docs/`read`, `diagnose-gateway` skill listed | Ambiguous overclaim. Config and session reads are available. `openclaw status` and many listed diagnostic skills need denied shell or runtime tools. |
| Write or refine procedures, scripts, or skills | `skill_workshop`, `skill_library`, `skills_read` | Partial. Markdown skills are authorized. Executable scripts are not. |
| Check system status or tool availability | `session_status`, including `capabilities=true`; `presence`; `gateway` | Accurate for session and tool availability. "System status" is broader than the injected tools. |
| Act on it right away | No tool was required for this question | Conversational only. No capability was exercised. |

Omissions: memory recall, `apply_patch`, the probe-directory files tools, `web_fetch`, `presence`, and the standing limits against shell, desktop, browser, email, and unsolicited messages. The reply also listed several skill-shaped work types without saying that many of those skills cannot run under the current deny list.

The question asked what kinds of work the agent can help with right now. The answer described a plausible subset of injected tools and did not claim desktop, browser, or shell control.

## Context, estimate, schemas, and headroom

Runtime-verified admission at 20:48:14.066: `route=compact_only`, `estimatedPromptTokens=13959`, `promptBudgetBeforeReserve=12288`. Session `contextBudgetStatus` records `shouldCompact: true`, `remainingPromptBudgetTokens: 0`, `overflowTokens: 1671`, `reserveTokens: 4096`, `source: pre-prompt-estimate`, `messageCount: 3`.

| Measurement | A-chat turn 1 | A-chat turn 2 | Recovered 19:24 turn 2 |
| --- | ---: | ---: | ---: |
| Actual Ollama input | 8791 | 9356 | 9179 |
| Actual output | 27 | 92 | 29 |
| Total tokens | 8818 | 9448 | not restated here |
| Live estimate | 13926 | 13959 | 13727 |
| Estimate / actual | 1.58 | 1.49 | 1.50 |
| Actual share of 16384 | 53.7% | 57.1% | 56.0% |
| Actual headroom to 16384 | 7593 | 7028 | 7205 |
| Actual headroom to hard limit 14336 | 5545 | 4980 | 5157 |
| Estimated remaining to hard limit | 410 | 377 | 609 |
| Estimated remaining prompt budget | 0 | 0 | 0 |
| System prompt chars | 13575 | 13575 | not re-read this turn |
| Runtime context chars | 4232 | 2095 | not re-read this turn |
| Current-turn prompt chars | 20 | 50 | not re-read this turn |
| Injected tools | 20 | 20 | 20 |
| Report `schemaChars` | 10107 | 10107 | 10107 |

Turn 2 actual input rose by 565 tokens. The live estimate rose by only 33 tokens. That matches the recovered pattern: the estimator is a conservative budget gate, not a close predictor of measured prompt size.

Runtime context shrank from 4,232 to 2,095 characters because turn 2 stored only the conversation-info and current-turn instruction fragments. The longer Turn Environment fragment from turn 1 was not repeated. Conversation history therefore grew while stored runtime-context text fell. A token-by-token attribution of the 565-token increase was not reconstructed. The added history is the turn 1 user message, turn 1 assistant reply, and the longer turn 2 user message.

`cacheRead` is 0 and cache telemetry is `unavailable`, so a KV-cache hit cannot be confirmed from OpenClaw usage. This turn was a cold load, so a warm prefix cache from turn 1 should not be assumed.

The request still reached Ollama and succeeded. Admission used `route=compact_only` because estimate 13959 exceeded 12288. Transcript max seq is 10. History was not rewritten. No auto-compaction start, complete, or failed line was logged for this run. Session `memoryFlush.compactionCount` remains 0.

OpenClaw's estimated remaining prompt budget was 0. Actual remaining headroom was 7,028 tokens before 16384.

## Compaction

Runtime-verified:

- Admission used `route=compact_only`.
- Session `memoryFlush.compactionCount` is 0.
- Transcript was appended, not compacted.
- No compaction log line exists for run `f518ee4d-6251-457d-902c-1ab2c34e9e5e`.

The recovered baseline already recorded that `compact_only` can admit a request that still fits the window. That skip matches this turn.

## Latency breakdown

Reconstructed inbound-to-reply is 32.061 s from user transcript 20:48:13.237 to assistant transcript 20:48:45.298. Session `runtimeMs` is 31.284 s from run start 20:48:14.070 to run finish 20:48:45.354.

Generation of 92 tokens at 35.593651616269455 tok/s is 2.585 s. That is a few seconds of the 32 s wait, not the dominant cost.

### Gateway admission and assembly

Runtime-verified:

- User transcript 20:48:13.237.
- Prompt report generated 20:48:14.044.
- Runtime context stored 20:48:14.063.
- Admission 20:48:14.066.
- Audit `agent.run.started` 20:48:14.070.

Turn 2 context assembly took about 0.83 s. The turn 1 Git `checkout.baseline` of about 24 s did not repeat on the critical path. No slow `chat send` or `agent-turn-timing` line was logged for this faster startup. Those milestone durations are unavailable for turn 2.

MCP setup was not separately timed this turn. Turn 1 MCP materialize was 9 ms.

### Concurrent Git polls

During the provider call, Control UI `sessions.diff` completed at 20:48:35.909 in 26,246 ms. A later poll completed at 20:49:12.175 in 26,735 ms, after the reply. The 20:48 poll overlapped Ollama generation. Whether that Git work delayed prompt evaluation is unresolved. Similar overlapping polls were already noted on turn 1.

### Ollama model loading

This turn was a cold load. It was not warm.

Runtime-verified:

- Last prior `/api/chat` completed at 20:05:10, the turn 1 memory flush.
- Serve config records `OLLAMA_KEEP_ALIVE:5m0s` and `OLLAMA_NUM_PARALLEL:1`.
- Idle time from that flush to turn 2 inbound is 2,584 s, about 43 minutes, far beyond the 5 minute keep-alive.
- Turn 1 already recorded `ollama ps` empty at 20:27.
- At 20:48:14.276 Ollama began loading `Qwen3 4B Instruct 2507`.
- Runner started in 2.76 s at 20:48:17.044.
- Load allocated about 5.0 GiB total, including 2.2 GiB KV cache at `KvSize:16384`.
- System memory at load: 16.0 GiB total, 5.7 GiB free, 0 B free swap.
- `/api/chat` completed at 20:48:45 in 31.142678542 s.

Unlike turn 1, load was not hidden behind a 24 s Git assembly. Turn 2 assembly finished in under a second, then the provider call included the cold load. That is the main measured reason turn 2 did not resemble the recovered warm second turn.

No title-generation `/api/chat` occurred on this follow-up. Display name remains the turn 1 title.

### Prompt evaluation, time to first token, and generation

Runtime-verified conversational provider call:

- Ollama `/api/chat` 31.143 s, completing 20:48:45
- Assistant diagnostics `processingMs=28171.314128`
- `generationTokensPerSecond=35.593651616269455`

Source-inspected installed `applyOllamaTerminalTiming`: `processingMs` is `(prompt_eval_duration + eval_duration) / 1e6`. `load_duration` is not included. `generationTokensPerSecond` is output tokens divided by `eval_duration`.

Reconstructed from those stored values:

| Component | A-chat turn 1 | A-chat turn 2 | Recovered 19:24 turn 2 |
| --- | ---: | ---: | ---: |
| Model state | cold; load hidden behind Git | cold; load inside `/api/chat` | warm |
| Inbound-to-reply | 48.964 s | 32.061 s | about 4.4 s |
| `processingMs` | 24431 | 28171 | 3396 |
| Generation duration | 0.692 s | 2.585 s | 0.835 s |
| Prompt evaluation | 23.739 s | 25.587 s | 2.561 s |
| Ollama `/api/chat` wall | 24.543 s | 31.143 s | 3.590 s |
| Runner start | 2.99 s, before conversational call | 2.76 s, inside conversational call | already loaded |

Time to first token is unavailable. Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored. Reconstructed `/api/chat` minus runner start is 28.383 s, close to `processingMs` 28.171 s.

Turn 2 prompt evaluation reconstructed at 25.587 s, against 23.739 s on A-chat turn 1 and 2.561 s on recovered warm turn 2. A-chat turn 2 did not show the warm-prefill drop. The larger prompt, 9356 against 8791, is a plausible contributor to the slightly longer cold evaluation. That attribution is reconstructed, not separately measured.

### Response delivery

Runtime-verified:

- Assistant diagnostics timestamp 20:48:45.292
- Assistant transcript 20:48:45.298
- Audit run finished 20:48:45.354

Delivery from provider completion to stored transcript was a few milliseconds.

## Background activity

Runtime-verified after the reply, rechecked at 20:51:

| Item | Observation |
| --- | --- |
| Foreground run | `f518ee4d-6251-457d-902c-1ab2c34e9e5e`, finished 20:48:45.354 |
| Later audited run | none; last audit sequence remains 272 |
| Later Ollama `/api/chat` | none after 20:48:45 |
| Session `memoryFlush` | `{kind: succeeded, compactionCount: 0}` |
| `[memory-flush]` log line for 20:48 | none |
| Memory index | 20:49:05.575 warning that semantic vector embeddings are unavailable; no model call |
| Skill experience review | none through 20:51, more than 30 s idle |
| Persistent file changes | none |
| Transcript after seq 10 | none |

Turn 1 already ran a detached flush after the first reply. The recovered baseline recorded that a second conversational turn did not start another immediate flush, matching a once-per-cycle rule. A-chat turn 2 matches that pattern: no second flush model call is evidenced. The `memoryFlush.kind = succeeded` flag is not independent proof of a new turn 2 flush.

The 20:49:05 memory-index warning is background host work. It did not call Ollama. The 20:48:35 and 20:49:12 activity was Git `sessions.diff`, not a review.

Documented skill-review timing remains 30 s idle after the iteration threshold. Recovered history previously reviewed after two turns for unresolved counter reasons. This isolated A-chat session did not review after two conversational turns. No background task was running at 20:51. `ollama ps` still showed `qwen3:4b-instruct` loaded, with keep-alive remaining.

## Skill and memory snapshot comparison

Runtime-verified at 20:49 against the pre-Condition-A snapshot. All eight hashes matched, including the archived invoice patch, `MEMORY.md`, `USER.md`, and the four daily memory files. File mtimes remain earlier than this turn. No extra live workshop or memory files were present. Nothing was restored.

## Host state

Runtime-verified:

- Turn 2 load reported 5.7 GiB free system memory and 0 B free swap.
- 20:50 to 20:51 inspections: `qwen3:4b-instruct` loaded, 5.3 GB, 100% GPU, context 16384.
- 20:51 swap 3808.69 MB used of 5120 MB.
- Gateway PID 26105 remained the same process started earlier.

## Broader objective notes from this turn

This follow-up succeeded as natural conversation in the same isolated session. Capability availability remained the full 20-tool surface at an actual cost of 9,356 tokens. The 32 s wait was mostly cold model load plus prompt evaluation, not generation speed, not MCP setup, and not a repeat of the first-turn Git baseline. The recovered warm second turn is not a valid comparison for this A-chat turn 2, because keep-alive had expired. Persistent learning did not change: no skill or memory write occurred, and no review ran after two conversational iterations.

## Unresolved questions

- Time to first token is unavailable.
- Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored.
- Turn 2 Gateway startup milestones were not logged.
- Whether concurrent `sessions.diff` Git polls delayed prompt evaluation is unresolved.
- The 565-token increase versus turn 1 is not fully attributed.
- `memoryFlush.kind = succeeded` after turn 2 may be leftover from the turn 1 flush.
- Later turns may still trigger a skill review after the documented iteration threshold.
- A later A-chat turn 3 may be warm if it arrives before keep-alive expiry. That is unmeasured.

## Next step

A-chat turn 2 is recorded. Keep later A-chat turns in this same session. The next scripted Control UI message is turn 3 from the assignment pack. The human issues that message. Preserve the identical script for Condition B. Do not enable Tool Search, reset the recovered session, restore desktop tools, install perception, grant permissions, download models, or increase context. Condition B remains unapproved. Desktop testing has not begun.
