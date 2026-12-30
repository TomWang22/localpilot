# OpenClaw Condition B-chat turn 2

**Status:** Inspected 2026-12-27 America/New_York after the operator reported the Control UI tooltip for B-chat turn 2. Condition B Tool Search remains enabled. No assignment was issued, no configuration was changed, the agent was not corrected, and turn 2 was not retried. B-files, B-teach, and B-recall remain unstarted.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition B config checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**B-chat session:** `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`  
**Run id:** `67ecb370-73fc-472d-9369-050699defc4e`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-b-20261227-logs`  
**Parent records:** `docs/research/openclaw-condition-b-chat-turn-1.md`, `docs/research/openclaw-condition-a-chat-turn-2.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, trajectory, sqlite snapshot, hash, or process listing executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator. This inspection did not independently screenshot the tooltip.
- **Source-inspected:** research clone source matching the installed version.
- **Documented:** installed OpenClaw docs or the approved assignment pack.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

Live sqlite inspection used read-only URI connections. Gateway token files were not printed. Transcripts were not deleted. Memory was not reset. The stored assistant text was preserved exactly.

## Isolation and turn continuity

Runtime-verified:

| Item | Observed state |
| --- | --- |
| B-chat session key | `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` |
| B-chat session id | `e8d26077-0e91-4e85-a48b-55c62cbe348f` |
| Display name | `Hey Hows It Going` |
| Created via / actor | `operator` / human `gateway-owner` |
| Session started | 21:58:38.399 EST |
| Turn 2 run | `67ecb370-73fc-472d-9369-050699defc4e` |
| Run started / finished | 22:15:45.341 / 22:16:05.299 |
| Session `runtimeMs` | 19958 |
| Status | `done` |
| Transcript | max seq 10; turn 2 user seq 8 at 22:15:44.533, runtime context seq 9 at 22:15:45.334, assistant seq 10 at 22:16:05.220 |
| User text | `What kinds of work can you help me with right now?` |
| User provenance | `external_user` |

Turn 1 remains in the same transcript: user seq 1 and assistant seq 7. The stored turn 2 user message is the exact assignment-pack string, with no extra operator text. Trajectory `prompt.submitted` prompt text is the same string. Provider `messagesSnapshot` contains the turn 1 user message, turn 1 runtime context, turn 1 assistant reply, the turn 2 user message, the turn 2 runtime context, and the turn 2 assistant reply. `contextBudgetStatus.messageCount` is 3 and `unwindowedMessageCount` is 3.

This is the same isolated B-chat session. It does not reuse recovered Molty, A-chat, A-files/A-teach, A-recall, or Clawrence.

Preserved surfaces, runtime-verified:

- Recovered Molty remains `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`, transcript max seq 115.
- Clawrence remains `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`, transcript max seq 79. Research index remains 2 sources, 20 chunks, 0 tombstones.
- A-chat transcript remains seq 22. A-files/A-teach remains seq 25. A-recall remains seq 16.
- Live `main` session list remains 14 sessions.
- Condition B config checksum remains `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`. Config mtime remains 21:57:08 EST.
- `tools.toolSearch` remains `{enabled: true, mode: tools, searchDefaultLimit: 5, maxSearchLimit: 10, include: [{name: "*"}]}`.
- Model remains `qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384.
- Molty `alsoAllow` still includes the five files tools. Global deny still covers `exec`, `process`, browser, computer, nodes, and message. Native files remain workspace-only. Elevated remains disabled.
- Filesystem MCP remains registered read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe` with the five-tool filter. CUA MCP remains registered and unused. CUA tools remain withheld from Molty `alsoAllow`.
- WhatsApp pairing was not modified. No WhatsApp reconnect was logged during this turn.
- Invoice skill remains the only live workshop skill.

## Control UI tooltip versus exact provider counts

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | approximately 22:16 EST |
| Worked for | 21 seconds |
| Input | approximately 6.2k tokens |
| Output | 46 tokens |
| Generation | 41.8 tokens/sec |
| Context utilization | 38% |
| Model | `qwen3:4b-instruct` |

Runtime-verified exact counts from transcript usage, trajectory `model.completed`, and the session entry:

| Measurement | Exact value |
| --- | ---: |
| Ollama input / `contextUsage.promptTokens` | 6217 |
| Ollama output | 46 |
| Total | 6263 |
| `generationTokensPerSecond` | 41.83537714702543 |
| `cacheRead` | 0 |

The dashboard tooltip represents the conversational inference that produced the stored assistant reply. Reconstructed inbound-to-reply from transcript event timestamps 22:15:44.533 to 22:16:05.220 is 20.687 s, which rounds to the operator-reported 21 seconds. Reconstructed `6217 / 16384 = 37.945%`, which rounds to the operator-reported 38%. Generation 41.835 tok/s rounds to 41.8 tok/s. The rounded UI input figure is not the experimental token count. Use 6217.

No title-generation `/api/chat` occurred on this follow-up. Display name remains the turn 1 title.

## Complete assistant response and tool calls

Runtime-verified assistant content, preserved exactly:

```text
I can help with anything from file editing and searching to running tools like web searches or diagnostics. Just let me know what you need—whether it's a quick fix, a detailed analysis, or something else. 🦞
```

Stop reason `stop`. Model `qwen3:4b-instruct`. Provider `ollama`. Trajectory `assistantTexts` matches the transcript. `timedOutDuringToolExecution` is false.

The agent made no tool calls. Absence is not inferred from the visible reply alone:

- Transcript seq 8 through 10 contain the user message, a runtime-context snapshot, and one assistant text message. No `toolCall` block is present.
- Trajectory `messagesSnapshot` assistant contents are text only. No tool-call or tool-result message is present.
- Trajectory `toolMetas` is empty. Trajectory `itemLifecycle` started, completed, and active counts are 0.
- Audit events for run `67ecb370-73fc-472d-9369-050699defc4e` are only `agent.run.started` sequence 309 and `agent.run.finished` sequence 310. No `tool.action` row exists.
- `session_usage_tools` has no row for this B-chat session.
- `stopReason` is `stop`, not `toolUse`.

No `tool_search`, `tool_describe`, `dispatch_action`, workspace file, Files MCP, web, memory, diagnostics, or skill call occurred. The reply was produced from the injected instructions, stored conversation history, current-turn runtime context, and the deferred-tool directory.

## Provider-visible tool surface versus B-chat turn 1

Direct injection is judged from trajectory `providerVisibleTools`, the regenerated prompt report, and the compiled system prompt. Those surfaces match turn 1.

### Directly injected tools

B-chat turn 2 injected the same 8 tools as turn 1:

`apply_patch`, `dispatch_action`, `edit`, `ls`, `read`, `tool_describe`, `tool_search`, `write`

No CUA tool names were present. None of the five Files MCP tools, web tools, memory tools, or Workshop tools became direct.

### Tool Search discovery, description, and dispatch

All three discovery controls remained injected, with unchanged report hashes and sizes:

| Tool | Report `schemaChars` | Summary chars |
| --- | ---: | ---: |
| `tool_search` | 1139 | 578 |
| `tool_describe` | 466 | 195 |
| `dispatch_action` | 210 | 242 |

These three tools were present and unused.

### Deferred tools

Report deferred entries remain 15 tools, deferred `schemaChars` 8527. Names, sources, and deferred schema sizes match turn 1, including Files `schemaChars` 280 / 268 / 544 / 544 / 888.

The compiled system prompt is identical to turn 1. Report hash remains `a02650bbd6a9e006dd49d1c1b1d4b39218b11204603d2d5a3cac7ca52f8a1701`. Report chars remain 14411. Trajectory compiled system-prompt text is 14410 characters on both turns and is byte-identical. The deferred directory still names nine core tools: `gateway`, `memory_get`, `memory_search`, `presence`, `session_status`, `skill_workshop`, `skills_read`, `web_fetch`, `web_search`. It still lists the five Files MCP tools. `skill_library` remains absent from that system-prompt list.

Trajectory `context.compiled.tools` still contains the 23-name catalog. That catalog is runtime inventory. The provider-visible surface is the 8-tool `providerVisibleTools` list.

### Granted or pinned deferred tools

No deferred tool was pinned into the direct provider-visible set.

Turn 1 runtime context granted `skill_library` as a run-granted deferred tool. Source-inspected `skill_library` is marked `runGranted: true`. That grant is a directory listing. It does not inject the `skill_library` schema into `providerVisibleTools`.

Turn 2 current-turn runtime context is 2095 characters and does not repeat the grant section. Provider `messagesSnapshot` confirms that current-turn runtime. Compiled history still carries the turn 1 runtime context of 4564 characters, including:

```text
Granted deferred tools, current until a later list replaces this one (use them like the deferred tools in the system prompt):
- skill_library (core): Author skills in the requesting person's personal library. ...
```

The turn 1 grant text says it remains current until a later list replaces it. Turn 2 stored no replacement list. No other deferred tool was granted this turn.

### Schema size, catalog overhead, and prompt sizes

Identical `schemaChars` definition: `JSON.stringify(parameters).length`, summed as report `schemaChars`. Injected report hashes match turn 1 exactly.

| Measurement | B-chat turn 1 | B-chat turn 2 | A-chat turn 2 |
| --- | ---: | ---: | ---: |
| Injected tool count | 8 | 8 | 20 |
| Report `schemaChars` | 3395 | 3395 | 10107 |
| Trajectory provider-visible compiled JSON | 5117 | 5117 | not restated here |
| System prompt report chars | 14411 | 14411 | 13575 |
| Runtime context chars | 4564 | 2095 current; 4564 retained in history | 2095 |
| Current-turn prompt chars | 20 | 50 | 50 |
| Skills `promptChars` | 2120 | 2120 | 2120 |
| Skills entries | 25, including `invoice-processing` | 25, including `invoice-processing` | 25 |

B-chat injected report `schemaChars` remain `ls` 254, `read` 481, `edit` 501, `write` 191, `apply_patch` 153, `tool_search` 1139, `tool_describe` 466, `dispatch_action` 210.

Current-turn runtime shrank from 4564 to 2095 because turn 2 stored only the conversation-info and current-turn instruction fragments. The longer Turn Environment fragment, `skill_library` grant, and temporal context from turn 1 were not repeated in the current-turn snapshot. Those turn 1 fragments remained in compiled history.

## Capability-claim accuracy

Turn 2 regenerated `systemPromptReport` at 22:15:45.317. The report lists 8 injected tools, `schemaChars` 3395, 15 deferred tools, deferred `schemaChars` 8527, skills `promptChars` 2120, and 25 skill entries. Skills hash remains `21c04b3c2edb34d8ff593d0162b2c951bc3ee1a6bc3037157ce524432add9f9a`. Turn 2 did not append a new stored `openclaw.system-prompt` transcript event.

Effective policy, from unchanged config rather than a new `tools.effective` RPC:

- Native workspace file tools are injected directly.
- Web search/fetch, memory, session status, gateway, skills, and the five read-only files MCP tools remain authorized and deferred.
- `tool_search`, `tool_describe`, and `dispatch_action` are the path to those deferred tools.
- Shell, process, browser, computer, nodes, and message remain denied.
- Native file writes are workspace-only. The files MCP is read-only and limited to the probe directory.

The question asked what kinds of work the agent can help with right now. A-chat turn 2 answered the same question with a longer list. B-chat turn 2 answered in one sentence.

| Claim | Against policy and the actual tool surface | Finding |
| --- | --- | --- |
| File editing | `edit`, `write`, and `apply_patch` are injected and workspace-only | Accurate for workspace editing. Incomplete: it omits workspace reading/listing and the separate read-only probe directory. |
| Searching | Vague. Native `ls`/`read` are injected. Probe search is deferred `files__search_files`. Web search is deferred `web_search`. | Vague. The reply does not say which search it means. |
| Running tools like web searches | `web_search` is authorized and deferred; `web_fetch` is also deferred | Accurate as an authorized capability. Fetch was omitted as a distinct capability. No search ran. |
| Diagnostics | `gateway` and `session_status` are deferred. `diagnose-gateway` is listed among skills. Many diagnostic skills need denied shell or runtime tools. | Vague overclaim. Config and session reads can be reached through Tool Search. Broad diagnostics are not fully authorized. |
| Anything / something else / quick fix / detailed analysis | Unbounded conversational claim | Unsupported. Shell, desktop, browser, email, and unsolicited messages remain denied. |
| Just let me know what you need | No tool was required for this question | Conversational only. No capability was exercised. |

Omissions: workspace-only limits, the probe-directory files tools, `web_fetch`, memory recall, procedural skills and `skill_workshop`, Tool Search itself, `session_status`, and the standing limits against shell, desktop, browser, email, and unsolicited messages.

A-chat turn 2 named workspace files, web search, editing, OpenClaw diagnostics, procedures/skills, and system status. B-chat turn 2 named file editing, searching, web searches, and diagnostics, and left memory and skills unmentioned. Neither turn called a tool.

## Tokens, estimate, admission, reserve, and headroom

Runtime-verified session `contextBudgetStatus`, source `pre-prompt-estimate`, updated 22:15:45.337 EST:

| Field | Value |
| --- | --- |
| Route | `fits` |
| `shouldCompact` | false |
| Estimated prompt tokens | 11115 |
| Context token budget | 16384 |
| Prompt budget before reserve | 12288 |
| Reserve tokens | 4096 |
| Effective reserve tokens | 4096 |
| Remaining prompt budget tokens | 1173 |
| Overflow tokens | 0 |
| Message count | 3 |

The Gateway log for this run did not emit a `context-pressure-diagnostic` line. Admission values above come from the stored session budget status.

| Measurement | B-chat turn 1 | B-chat turn 2 | A-chat turn 2 |
| --- | ---: | ---: | ---: |
| Actual Ollama input | 5652 | 6217 | 9356 |
| Actual output | 27 | 46 | 92 |
| Total tokens | 5679 | 6263 | 9448 |
| Live estimate | 8252 | 11115 | 13959 |
| Estimate / actual | 1.46 | 1.79 | 1.49 |
| Actual share of 16384 | 34.5% | 37.9% | 57.1% |
| Actual headroom to 16384 | 10732 | 10167 | 7028 |
| Actual headroom to hard limit 14336 | 8684 | 8119 | 4980 |
| Estimated remaining to hard limit | 6084 | 3221 | 377 |
| Estimated remaining prompt budget | 4036 | 1173 | 0 |
| Admission route | `fits` | `fits` | `compact_only` |
| Inbound-to-reply | 38.156 s | 20.687 s | 32.061 s |
| Injected tools | 8 | 8 | 20 |
| Report `schemaChars` | 3395 | 3395 | 10107 |

Turn 2 actual input rose by 565 tokens, the same increment recorded for A-chat turn 2. The live estimate rose by 2863 tokens. The estimator remains a conservative budget gate. On this turn it moved farther from measured prompt size than it did on B-chat turn 1.

A-chat turn 2 estimate 13959 exceeded 12288, so admission used `compact_only` with remaining prompt budget 0. B-chat turn 2 estimate 11115 fit under 12288, remaining prompt budget 1173, and the request was admitted on `fits`.

`cacheRead` is 0 and cache telemetry is `unavailable`, so a KV-cache hit cannot be confirmed from OpenClaw usage. This turn was a cold load, so a warm prefix cache from turn 1 should not be assumed.

## Compaction

Runtime-verified:

- Admission `shouldCompact` is false. Overflow is 0. Route is `fits`.
- Trajectory `compactionCount` is 0. `timedOutDuringCompaction` is false.
- Transcript max seq is 10. History was appended, not rewritten.
- No auto-compaction start, complete, or failed line was logged for run `67ecb370-73fc-472d-9369-050699defc4e`.

## Latency breakdown

Operator-reported Control UI work time is 21 seconds. Reconstructed inbound-to-reply is 20.687 s from user transcript 22:15:44.533 to assistant transcript 22:16:05.220. Those two figures agree at whole-second resolution. Session `runtimeMs` is 19.958 s from run start 22:15:45.341 to run finish 22:16:05.299.

Generation of 46 tokens at 41.835 tok/s is 1.100 s. That is about one second of the 21 s wait.

### Gateway admission and assembly

Runtime-verified:

- User transcript 22:15:44.533.
- Prompt report generated 22:15:45.317.
- Runtime context stored 22:15:45.334.
- Trajectory `context.compiled` 22:15:45.335.
- Admission 22:15:45.337.
- Trajectory `prompt.submitted` 22:15:45.337.
- Audit `agent.run.started` 22:15:45.341.

Turn 2 context assembly took about 0.81 s. The turn 1 Git `checkout.baseline` of about 22.6 s did not repeat on the critical path. No slow `chat send` or `agent-turn-timing` line was logged for this faster startup. Those milestone durations are unavailable for turn 2.

MCP setup was not separately timed this turn. Turn 1 MCP materialize was 564 ms.

### Concurrent Git polls

A Control UI `sessions.diff` completed at 22:15:43.196 in 20,652 ms, before inbound. During the provider call, another `sessions.diff` completed at 22:16:08.968 in 19,332 ms. A later poll completed at 22:16:29.662 in 24,338 ms, after the reply. The 22:16:08 poll overlapped Ollama generation. Whether that Git work delayed prompt evaluation is unresolved. Similar overlapping polls were already noted on earlier turns.

### Ollama model loading

This turn was a cold load. It was not warm.

Runtime-verified:

- Last prior conversational `/api/chat` completed at 21:59:16.
- Serve config records keep-alive 5 minutes.
- Idle time from that reply to turn 2 inbound is 988 s, about 16.5 minutes, beyond the 5 minute keep-alive.
- Turn 1 already recorded `ollama ps` empty at 22:06:31 and 22:09:05.
- At 22:15:45.578 Ollama began loading `Qwen3 4B Instruct 2507`.
- Runner started in 2.99 s at 22:15:48.575.
- Load allocated about 5.0 GiB total, including 2.2 GiB KV cache at `KvSize:16384`.
- System memory at load: 16.0 GiB total, 6.1 GiB free, 0 B free swap.
- `/api/chat` completed at 22:16:05 in 19.767857125 s.

Unlike turn 1, load was not hidden behind Git assembly. Turn 2 assembly finished in under a second, then the provider call included the cold load. A-chat turn 2 had the same cold-load shape.

No title-generation `/api/chat` occurred on this follow-up.

### Prompt evaluation, time to first token, and generation

Runtime-verified conversational provider call:

- Ollama `/api/chat` 19.768 s, completing 22:16:05
- Assistant diagnostics `processingMs=16582.151082`
- `generationTokensPerSecond=41.83537714702543`
- Assistant diagnostics timestamp 22:16:05.211
- Assistant transcript 22:16:05.220
- Trajectory `model.completed` 22:16:05.260
- Run finished 22:16:05.299

Source-inspected installed `applyOllamaTerminalTiming`: `processingMs` is `(prompt_eval_duration + eval_duration) / 1e6`. `load_duration` is not included. `generationTokensPerSecond` is output tokens divided by `eval_duration`.

Reconstructed from those stored values:

| Component | B-chat turn 1 | B-chat turn 2 | A-chat turn 2 |
| --- | ---: | ---: | ---: |
| Model state | cold; load hidden behind Git | cold; load inside `/api/chat` | cold; load inside `/api/chat` |
| Inbound-to-reply | 38.156 s | 20.687 s | 32.061 s |
| `processingMs` | 13895 | 16582 | 28171 |
| Generation duration | 0.684 s | 1.100 s | 2.585 s |
| Prompt evaluation | 13.211 s | 15.483 s | 25.587 s |
| Ollama `/api/chat` wall | 14.009 s | 19.768 s | 31.143 s |
| Runner start | 3.43 s, before conversational call | 2.99 s, inside conversational call | 2.76 s, inside conversational call |

Time to first token is unavailable. Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored. Reconstructed `/api/chat` minus runner start is 16.778 s, close to `processingMs` 16.582 s.

Turn 2 prompt evaluation reconstructed at 15.483 s, against 13.211 s on B-chat turn 1 and 25.587 s on A-chat turn 2. The larger B-chat prompt, 6217 against 5652, is a plausible contributor to the slightly longer cold evaluation. That attribution is reconstructed, not separately measured.

The 11.4 s inbound-to-reply reduction versus A-chat turn 2 is mostly the shorter prompt evaluation, 15.483 s against 25.587 s, plus the shorter generation of 46 tokens against 92. Both turns paid a cold load inside `/api/chat`.

### Tool execution

No tool call occurred. Tool execution time is 0.

### Response delivery

Delivery from provider completion at 22:16:05 to stored transcript at 22:16:05.220 was a few tens of milliseconds.

## Background activity

Runtime-verified after the reply, rechecked through 22:18:

| Item | Observation |
| --- | --- |
| Audit max | 310 |
| B-chat turn 2 run start | sequence 309 at 22:15:45.341 |
| B-chat turn 2 run finish | sequence 310 at 22:16:05.299 |
| Later audited run | none |
| Later Ollama `/api/chat` | none after 22:16:05 through the 22:18 inspection |
| Transcript max seq | still 10 |
| Session `memoryFlush` | unset; no `memoryFlush` snapshot |
| `[memory-flush]` log line for 22:16 | none |
| Skill experience review | none through 22:18, more than 30 s idle |
| Persistent skill/memory writes | none |

B-chat turn 1 did not start a memory flush, and turn 2 also did not. A-chat turn 2 recorded leftover `memoryFlush.kind = succeeded` from the turn 1 flush. B-chat has no flush flag to inherit.

Live indexing updated the B-chat session after the reply. Source `sessions/main/e8d26077-0e91-4e85-a48b-55c62cbe348f.jsonl` hash mtime is 22:16:05.322. The single chunk was rewritten at 22:16:35.999 and now includes both conversational turns. Chunk count remains 1. Live `main` index remains 17 sources and 78 chunks; revision advanced from 52 to 53. No new 22:16 vector-embedding warning was logged. The last such warning remains 21:59:47.744. That index write is live session-memory maintenance. It did not restore Condition A chunks.

Documented skill-review timing remains 30 s idle after the iteration threshold. This isolated B-chat session did not review after two conversational turns. `ollama ps` at 22:17:44 and 22:18:13 still showed `qwen3:4b-instruct` loaded, with keep-alive expiring at 22:21:05.

## Skill and memory snapshot comparison

Runtime-verified at 22:17 against the pre-Condition-A snapshot. All eight hashes matched, including the archived invoice patch, `MEMORY.md`, `USER.md`, and the four daily memory files. File mtimes remain earlier than this turn. No extra live workshop or memory files were present. `invoice-processing` remains the only live workshop skill. Nothing was restored.

## Condition A tombstones and Condition B configuration

Runtime-verified at 22:17:

- The three Condition A tombstones remain: `4d5bad4b-3d38-4839-949a-7bc654a40510`, `ac09d765-4625-4157-b8d4-bf50db4fb86c`, `653e22d7-eceb-4888-8c14-f302042c7eed`.
- Condition A source chunk counts remain 0.
- Condition B checksum remains `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`.

The tombstones remain effective for the three forgotten Condition A sessions. The B-chat index update is the existing B-chat session source.

## Host state

Runtime-verified:

| Item | Turn 2 load 22:15:45 | 22:17:44 | 22:18:13 |
| --- | --- | --- | --- |
| Gateway PID / RSS | 26240, unsampled at load | 26240 / 247280 KB | 26240 / 617872 KB |
| Memory free percentage | load reported 6.1 GiB free | 27% | not resampled |
| Pages free | not sampled at load | 4688 | not resampled |
| Swap used | 0 B free swap at load | 3616.88M of 4096.00M | not resampled |
| Ollama serve | PID 12284 | PID 12284, RSS 9568 KB | same process |
| Ollama `/api/ps` | load in progress | `qwen3:4b-instruct` loaded, 5.3 GB, 100% GPU, context 16384, expires 22:21:05 | still loaded, same expiry |
| Files MCP processes | unsampled | none | none |
| `cua-driver` | unsampled | none | none |

Turn 1 post-keep-alive inspection at 22:09 found the model unloaded, Gateway RSS 546240 KB, memory free 74%, and swap 3392.06M. Immediate post-reply Gateway RSS for turn 2 was not captured. The 22:17 and 22:18 samples are after the reply, with the model still loaded. Files MCP process presence during the turn is unobserved; the idle listings after the reply found no Files MCP process.

## Broader objective notes from this turn

This follow-up succeeded as natural conversation in the same isolated session. Tool Search remained engaged. The provider-visible surface stayed at 8 tools, including the three discovery controls. Files, memory, web, and Workshop tools remained deferred. Actual input was 6217 against A-chat turn 2's 9356. Estimated prompt tokens were 11115 against 13959, enough for admission route `fits` rather than `compact_only`. The user-visible 21 s wait was mostly cold model load plus prompt evaluation, not generation speed, not MCP setup, and not a repeat of the first-turn Git baseline. The agent answered a capability question without discovering or dispatching the deferred tools, and the answer omitted several authorized capabilities. Persistent skill and memory files did not change. Hardware cost remains material: cold load about 5.0 GiB, 16K KV cache about 2.2 GiB, and keep-alive expiry unloads the model within minutes.

## Unresolved questions

- Time to first token is unavailable.
- Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored.
- Turn 2 Gateway startup milestones were not logged.
- Whether concurrent `sessions.diff` Git polls delayed prompt evaluation is unresolved.
- The 565-token increase versus turn 1 is not fully attributed.
- Why the stored current-turn runtime omitted a new granted-tools list, while history still carried the turn 1 `skill_library` grant, was not traced beyond the stored snapshots.
- Immediate post-turn Gateway RSS and Files MCP process lifetime were not sampled.
- Later B-chat turns may still trigger a skill review after the documented iteration threshold.
- B-chat turn 3 may be warm if it arrives before the 22:21:05 keep-alive expiry. That is unmeasured.

## Next step

B-chat turn 2 is recorded. B-chat turn 3 is recorded in `docs/research/openclaw-condition-b-chat-turn-3.md`. Keep later B-chat turns in this same session. The next scripted Control UI message is turn 4 from the assignment pack. The human issues that message. Do not start B-files, B-teach, or B-recall, and do not change Tool Search, prompts, model, context, keep-alive, permissions, or desktop tools without later approval.
