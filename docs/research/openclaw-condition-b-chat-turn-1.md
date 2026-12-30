# OpenClaw Condition B-chat turn 1

**Status:** Inspected 2026-12-27 America/New_York after the operator reported the Control UI tooltip for B-chat turn 1. Condition B Tool Search remains enabled. No assignment was issued, no configuration was changed, the agent was not corrected, and turn 1 was not retried. B-files, B-teach, and B-recall remain unstarted.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition B config checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**B-chat session:** `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`  
**Run id:** `bc254a37-e221-494d-98ac-8d1a2ff868e5`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-b-20261227-logs`  
**Parent records:** `docs/research/openclaw-condition-b-prestart.md`, `docs/research/openclaw-condition-a-chat-turn-1.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, trajectory, sqlite snapshot, hash, or process listing executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator. This inspection did not independently screenshot the tooltip.
- **Source-inspected:** research clone source matching the installed version.
- **Documented:** installed OpenClaw docs or the approved assignment pack.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

Live sqlite inspection used read-only URI connections. Gateway token files were not printed. Transcripts were not deleted. Memory was not reset.

## Isolation

Runtime-verified:

| Item | Observed state |
| --- | --- |
| B-chat session key | `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` |
| B-chat session id | `e8d26077-0e91-4e85-a48b-55c62cbe348f` |
| B-chat run id | `bc254a37-e221-494d-98ac-8d1a2ff868e5` |
| Display name | `Hey Hows It Going` |
| Created via / actor | `operator` / human `gateway-owner` |
| Session created | 21:58:38.261 EST |
| Session started | 21:58:38.399 EST |
| Status | `done` |
| Transcript | user seq 1 at 21:58:38.510, assistant seq 7 at 21:59:16.666, max seq 7 |
| User text | `Hey. How's it going?` |
| User provenance | `external_user` |
| Assistant text | `Hey! Good to see you. 🦞 Everything's running smoothly here. How about you? What's on your mind?` |

Trajectory `context.compiled` has `messages: []`. Trajectory `prompt.submitted` has `messages: []` and prompt text `Hey. How's it going?`. Session `contextBudgetStatus.messageCount` is 0 and `unwindowedMessageCount` is 0. Stored transcript message roles are the greeting and the reply only. This is a fresh isolated Condition B-chat session. It does not reuse recovered Molty, A-chat, A-files/A-teach, A-recall, or Clawrence.

The live `main` session list now contains 14 sessions, including this new B-chat session and the preserved Condition A transcripts.

Preserved surfaces, runtime-verified:

- Recovered Molty remains `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`, transcript max seq 115.
- Clawrence remains `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`, transcript max seq 79. Research index remains 2 sources, 20 chunks, 0 tombstones.
- A-chat transcript remains seq 22. Condition A transcripts were preserved after Phase 3 forget.
- Condition B config checksum remains `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`. Config mtime remains 21:57:08 EST.
- `tools.toolSearch` remains `{enabled: true, mode: tools, searchDefaultLimit: 5, maxSearchLimit: 10, include: [{name: "*"}]}`.
- Model remains `qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384.
- Molty `alsoAllow` still includes the five files tools. Global deny still covers `exec`, `process`, browser, computer, nodes, and message.
- Filesystem MCP remains registered read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe` with the five-tool filter.
- WhatsApp remains enabled and bound to `main`. The stored WhatsApp status dump for this inspection window reports linked, connected, and healthy. Pairing was not modified.

## Control UI tooltip versus exact provider counts

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | approximately 21:59 EST |
| Worked for | 38 seconds |
| Input | approximately 5.7k tokens |
| Output | 27 tokens |
| Generation | 39.5 tokens/sec |
| Context utilization | 34% |
| Model | `qwen3:4b-instruct` |

Runtime-verified exact counts from transcript usage, trajectory `model.completed`, and the session entry:

| Measurement | Exact value |
| --- | ---: |
| Ollama input / `contextUsage.promptTokens` | 5652 |
| Ollama output | 27 |
| Total | 5679 |
| `generationTokensPerSecond` | 39.4646810128373 |
| `cacheRead` | 0 |

The dashboard tooltip represents the conversational inference that produced the stored assistant reply. That is the only B-chat turn usage stored on the session: input 5652, output 27. Reconstructed inbound-to-reply from transcript event timestamps 21:58:38.510 to 21:59:16.666 is 38.156 s, which rounds to the operator-reported 38 seconds. Reconstructed `5652 / 16384 = 34.497%`, which rounds to the operator-reported 34%. Generation 39.465 tok/s rounds to 39.5 tok/s. The rounded UI input figure is not the experimental token count. Use 5652.

A separate Ollama `/api/chat` completed at 21:58:43 in 4.197 s. The B-chat display name is `Hey Hows It Going`. Title-generation attribution is consistent with the display name and timing, and is not request-body verified. Title-call token usage is unavailable. The tooltip figures match the later conversational call, not that earlier call.

## Complete assistant response and tool calls

Runtime-verified assistant content:

```text
Hey! Good to see you. 🦞 Everything's running smoothly here. How about you? What's on your mind?
```

Stop reason `stop`. No tool-call content is present. Trajectory `toolMetas` is empty. Trajectory `itemLifecycle` started, completed, and active counts are 0. No audited `tool.action` row exists for this run.

## Compiled tool surface versus A-chat turn 1

Direct injection is judged from the stored system prompt and from trajectory `providerVisibleTools`. Those two surfaces match.

### Directly injected tools

B-chat turn 1 injected 8 tools:

`apply_patch`, `dispatch_action`, `edit`, `ls`, `read`, `tool_describe`, `tool_search`, `write`

A-chat turn 1 injected 20 tools:

`apply_patch`, `edit`, `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, `files__search_files`, `gateway`, `ls`, `memory_get`, `memory_search`, `presence`, `read`, `session_status`, `skill_library`, `skill_workshop`, `skills_read`, `web_fetch`, `web_search`, `write`

Trajectory `session.started` recorded `toolCount: 8`, `clientToolCount: 0`, `localModelLean: false`. A-chat turn 1 recorded `toolCount: 20`.

No CUA tool names were present.

### Tool Search discovery, description, and dispatch

All three discovery controls were injected:

| Tool | Report `schemaChars` | Summary chars |
| --- | ---: | ---: |
| `tool_search` | 1139 | 578 |
| `tool_describe` | 466 | 195 |
| `dispatch_action` | 210 | 242 |

These three tools were absent from A-chat turn 1.

Stored descriptions:

- `tool_search`: search the effective Tool Search catalog; pass an exact result id or name to `dispatch_action`.
- `tool_describe`: load the full input schema and metadata for one tool id or name.
- `dispatch_action`: call an exact Tool Search result id or name through OpenClaw.

### Deferred tools

Report deferred entries, 15 tools, deferred `schemaChars` 8527:

| Name | Source | Deferred `schemaChars` |
| --- | --- | ---: |
| `files__get_file_info` | MCP `files` | 280 |
| `files__list_directory` | MCP `files` | 268 |
| `files__read_file` | MCP `files` | 544 |
| `files__read_text_file` | MCP `files` | 544 |
| `files__search_files` | MCP `files` | 888 |
| `gateway` | core | 334 |
| `presence` | core | 990 |
| `session_status` | core | 356 |
| `skill_library` | core | 1324 |
| `skills_read` | core | 138 |
| `web_fetch` | core | 317 |
| `web_search` | core | 991 |
| `memory_get` | memory-core | 241 |
| `memory_search` | memory-core | 250 |
| `skill_workshop` | skill-workshop | 1062 |

None of the five Files MCP tools remained direct. Deferred Files `schemaChars` match the A-chat report values. Their sum is 2524.

Memory tools `memory_search` and `memory_get` were deferred. Web tools `web_search` and `web_fetch` were deferred. Workshop tools `skill_workshop` and `skills_read` were deferred. `skill_library` was deferred.

The system-prompt deferred list named nine core tools: `gateway`, `memory_get`, `memory_search`, `presence`, `session_status`, `skill_workshop`, `skills_read`, `web_fetch`, `web_search`. It also listed the five Files MCP tools in the deferred MCP directory. `skill_library` was absent from that system-prompt list. Runtime context granted it separately:

```text
Granted deferred tools, current until a later list replaces this one (use them like the deferred tools in the system prompt):
- skill_library (core): Author skills in the requesting person's personal library. ...
```

Trajectory `context.compiled.tools` still contains the 23-name catalog, including deferred tools with full stored schemas. That catalog is runtime inventory. The provider-visible surface is the 8-tool `providerVisibleTools` list.

### Documented keep-direct rules versus this stored prompt

Documented Tool Search behavior recorded before this turn:

- Local Ollama runs keep `web_search`, `web_fetch`, `memory_search`, and `memory_get` direct when those tools are allowed.
- In `tools` mode, MCP tools stay fully injected when they need at most 8,192 bytes together. Condition A recorded the five Files schemas as 5,013 bytes together.

Observed stored prompt: those four Ollama tools were deferred, and all five Files MCP tools were deferred.

Source-inspected `tool-surface-plan.ts`: when `tools.toolSearch.include` is set and `dispatch_action` is available, `deferOptional` is true and the local Ollama keep-direct names are not added. Condition B set `include: [{ "name": "*" }]`. That source path matches the stored deferral. The 8,192-byte MCP keep-direct path did not keep the Files tools direct on this run.

### Schema size, catalog overhead, and prompt sizes

Identical `schemaChars` definition: `JSON.stringify(parameters).length`, summed as report `schemaChars`. A-chat turn 1 report `schemaChars` 10107 was reconfirmed by reconstructing the preserved A-chat turn 1 stored parameters.

| Measurement | A-chat turn 1 | B-chat turn 1 |
| --- | ---: | ---: |
| Injected tool count | 20 | 8 |
| Report `schemaChars` | 10107 | 3395 |
| Trajectory compiled `{name, description, parameters}` JSON | 22553 remeasured; recorded earlier as 22578 | 5117 provider-visible |
| System prompt chars | 13575 | 14411 |
| Runtime context chars | 4232 | 4564 |
| Current-turn prompt chars | 20 | 20 |
| Skills `promptChars` | 2120 | 2120 |
| Skills entries | 25, including `invoice-processing` | 25, including `invoice-processing` |

B-chat injected report `schemaChars` by tool: `ls` 254, `read` 481, `edit` 501, `write` 191, `apply_patch` 153, `tool_search` 1139, `tool_describe` 466, `dispatch_action` 210.

The three discovery-tool schemas sum to 1815 of the 3395 injected `schemaChars`.

Deferred catalog and discovery prompt overhead, runtime-verified from the stored prefix and runtime context:

- System prompt hash `a02650bbd6a9e006dd49d1c1b1d4b39218b11204603d2d5a3cac7ca52f8a1701`.
- Report `projectContextChars` 3127, `nonProjectContextChars` 11284.
- Deferred Tool Schemas section: 1199 characters.
- Runtime-context `skill_library` grant section: 332 characters.
- Runtime context grew from 4232 to 4564 characters. The 332-character increase equals the granted-deferred `skill_library` section.

The stored B system prompt is 836 characters longer than A-chat turn 1 even though injected schema characters fell from 10107 to 3395. The deferred directory and Tool Search instructions are present in the B prompt. A token-by-token attribution of the remaining prompt-text change was not reconstructed.

## Tokens, estimate, admission, reserve, and headroom

Runtime-verified session `contextBudgetStatus`, source `pre-prompt-estimate`, updated 21:59:02.501 EST:

| Field | Value |
| --- | --- |
| Route | `fits` |
| `shouldCompact` | false |
| Estimated prompt tokens | 8252 |
| Context token budget | 16384 |
| Prompt budget before reserve | 12288 |
| Reserve tokens | 4096 |
| Effective reserve tokens | 4096 |
| Remaining prompt budget tokens | 4036 |
| Overflow tokens | 0 |
| Message count | 0 |

The Gateway log for this run did not emit a `context-pressure-diagnostic` line. Admission values above come from the stored session budget status.

| Measurement | A-chat turn 1 | B-chat turn 1 | Change |
| --- | ---: | ---: | ---: |
| Actual input | 8791 | 5652 | -3139 |
| Actual output | 27 | 27 | 0 |
| Estimated prompt | 13926 | 8252 | -5674 |
| Estimate / actual | 1.58 | 1.46 | |
| Injected tools | 20 | 8 | -12 |
| Report `schemaChars` | 10107 | 3395 | -6712 |
| Inbound-to-reply | 48.964 s | 38.156 s | -10.808 s |
| Admission route | `compact_only` | `fits` | |
| Actual share of 16384 | 53.7% | 34.5% | |
| Actual headroom to 16384 | 7593 | 10732 | |
| Actual remaining to 12288 | n/a as remaining after 8791 | 6636 | |

A-chat turn 1 estimate 13926 exceeded 12288, so admission used `compact_only` with remaining prompt budget 0. B-chat turn 1 estimate 8252 fit under 12288, remaining prompt budget 4036, and the request was admitted on `fits`.

## Compaction

Runtime-verified:

- Admission `shouldCompact` is false. Overflow is 0.
- Trajectory `compactionCount` is 0. `timedOutDuringCompaction` is false.
- Transcript max seq remains 7. History was not rewritten.
- No auto-compaction start, complete, or failed line was logged for run `bc254a37-e221-494d-98ac-8d1a2ff868e5`.

## Latency breakdown

Operator-reported Control UI work time is 38 seconds. Reconstructed inbound-to-reply is 38.156 s from user transcript 21:58:38.510 to assistant transcript 21:59:16.666. Those two figures agree at whole-second resolution.

Generation of 27 tokens at 39.465 tok/s is 0.684 s. That accounts for well under one second of the 38 s.

### Session initialization

Runtime-verified:

- Session created 21:58:38.261.
- Session started 21:58:38.399.
- User transcript 21:58:38.510.
- Chat-send `ack=89ms`.
- `runAdmission=8ms`.
- `detail.dispatch.admission_wait=0ms`.
- `admission.laneMs=0`, `writerMs=7.70`, `placementMs=3.85`.

Queue wait was negligible. Session creation and first inbound occurred within 0.25 s.

### Git baseline assembly

Runtime-verified:

- Slow Git `checkout.diff` completed 21:58:55.786, duration 22,804 ms. Slowest command `ls-files` 22,493 ms, termination `output-limit`.
- Slow Git `checkout.baseline` completed 21:59:01.252, duration 22,566 ms. Slowest command `ls-files` 22,252 ms, termination `output-limit`.
- `detail.reply.capture_session_diff_baseline=22586ms`.
- `detail.reply.ensure_skill_snapshot=404ms`.
- Context assembled 21:59:02.497, milestone `totalMs=23228`.
- Transcript seq 2 through 6 were written between 21:59:02.421 and 21:59:02.550.
- Slow chat send 23,994 ms covered startup through model-call dispatch.

The first ~23 s of the turn was context assembly, dominated by Git `ls-files`. A-chat turn 1 had the same shape: Git `checkout.baseline` 23,834 ms and context assembly `totalMs=23674`.

### MCP discovery and initialization

Runtime-verified from the same chat-send line:

- `detail.attempt.bundle-tools=590ms`
- `detail.attempt.bundle-tools.mcp-acquire=21ms`
- `detail.attempt.bundle-tools.mcp-config=1ms`
- `detail.attempt.bundle-tools.mcp-materialize=564ms`
- `detail.attempt.system-prompt=371ms`

A-chat turn 1 MCP materialize was 9 ms and bundle-tools 14 ms. B-chat spent 564 ms materializing MCP tools. That is larger than A-chat and still small beside Git assembly.

### Ollama model loading

Runtime-verified from the live Ollama serve log:

- Last prior `/api/chat` completed at 21:28:02.
- At 21:58:39.042 Ollama began loading the model.
- System memory at load: 16.0 GiB total, 5.1 GiB free, 0 B free swap.
- Runner started in 3.43 s at 21:58:42.483.
- Load allocated about 5.0 GiB total, including 2.2 GiB KV cache at `KvSize:16384`.

This session start was a cold model load. The load overlapped Git assembly and finished about 20 s before the conversational provider call. Load time was therefore mostly hidden from the later conversational `/api/chat`.

The 21:58:43 `/api/chat` of 4.197 s includes the cold load. Title-call token usage remains unavailable.

### Prompt evaluation, time to first token, and generation

Runtime-verified conversational provider call:

- `model_call_started` 21:59:02.571
- Ollama `/api/chat` completed 21:59:16, duration 14.009 s
- Assistant diagnostics `processingMs=13894.726293`
- `generationTokensPerSecond=39.4646810128373`
- Session `runtimeMs=14248`
- Assistant message timestamp 21:59:16.642
- Assistant transcript 21:59:16.666
- Trajectory `model.completed` 21:59:16.730
- Run finished 21:59:16.769

Reconstructed from those stored values:

| Component | A-chat turn 1 | B-chat turn 1 |
| --- | ---: | ---: |
| `processingMs` | 24431 | 13895 |
| Generation duration | 0.692 s | 0.684 s |
| Prompt evaluation | 23.739 s | 13.211 s |
| Ollama `/api/chat` wall | 24.543 s | 14.009 s |

Time to first token is unavailable. Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored. Cache telemetry is `unavailable`, and `cacheRead` is 0.

The 10.8 s inbound-to-reply reduction versus A-chat turn 1 is mostly the shorter first-turn prompt evaluation, 13.211 s against 23.739 s. Git assembly remained about 22.6 s. Generation stayed under 0.7 s.

### Tool execution

No tool call occurred. Tool execution time is 0.

### Response delivery

Delivery from provider completion at 21:59:16 to stored transcript at 21:59:16.666 was a few hundred milliseconds at most. The Control UI 38 s figure matches inbound-to-reply.

During and after the model call, Control UI `sessions.diff` polls continued. A later `checkout.diff` completed at 22:00:01.425 in 27,264 ms. Whether concurrent Git polls delayed prompt evaluation is unresolved.

## Background activity

Runtime-verified after the reply, rechecked through 22:09:

| Item | Observation |
| --- | --- |
| Audit max | 308 |
| B-chat run start | sequence 307 at 21:59:02.521 |
| B-chat run finish | sequence 308 at 21:59:16.769 |
| Later audited run | none |
| Later Ollama `/api/chat` | none after 21:59:16 through the 22:09 inspection |
| Transcript max seq | still 7 |
| Skill experience review | none |
| Persistent skill/memory writes | none |

A-chat turn 1 started a memory flush immediately after the reply. B-chat turn 1 did not. No `internal-session-effects` audit row followed sequence 308. Session snapshots for this key are `sessionDiffBaseline`, `skillsSnapshot`, and `systemPromptReport`. No `memoryFlush` snapshot was stored.

Live indexing did record the new B-chat session: `sessions/main/e8d26077-0e91-4e85-a48b-55c62cbe348f.jsonl`, 1 source and 1 chunk. At 21:59:47.744 the Gateway logged that vector embeddings were unavailable. That index write is live session-memory maintenance. It did not restore Condition A chunks.

## Skill and memory snapshot comparison

Runtime-verified at 22:09 against the pre-Condition-A snapshot. All eight hashes matched. File mtimes remain earlier than this turn. No extra live workshop or memory files were present. `invoice-processing` remains the only live workshop skill. Nothing was restored.

## Condition A tombstones and Condition B configuration

Runtime-verified:

- The three Condition A tombstones remain: `4d5bad4b-3d38-4839-949a-7bc654a40510`, `ac09d765-4625-4157-b8d4-bf50db4fb86c`, `653e22d7-eceb-4888-8c14-f302042c7eed`.
- Condition A source chunk counts remain 0.
- Live `main` index is now 17 sources, 78 chunks, revision 52, because the new B-chat session was indexed. Phase 3 left 16 sources, 77 chunks, revision 51.
- Condition B checksum remains `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`.

The tombstones remain effective for the three forgotten Condition A sessions. The B-chat index increment is a new session source.

## Host state

Runtime-verified pre-B baseline at 21:56:39 EST, then post-turn inspection at 22:09:05 EST:

| Item | 21:56:39 | 22:09:05 |
| --- | --- | --- |
| Gateway PID / RSS | 26240 / 1159872 KB | 26240 / 546240 KB |
| Memory free percentage | 75% | 74% |
| Pages free | 14844 | 19463 |
| Swap used | 2615.19M of 4096.00M | 3392.06M of 4096.00M |
| Ollama serve | PID 12284, RSS 58880 KB | PID 12284, RSS 46528 KB |
| Ollama `/api/ps` | `{"models":[]}` | `{"models":[]}` |
| Files MCP processes | none | none |
| `cua-driver` | none | none |

Turn-window Ollama load reported 5.1 GiB free system memory and 0 B free swap. The 22:09 inspection is about 10 minutes after the reply, so it is post-keep-alive rather than an immediate post-reply sample. Immediate post-turn Gateway RSS was not captured. Files MCP materialize during the turn is measured; process presence after the reply is unobserved until the 22:09 idle listing, which found no Files MCP process.

## Broader objective notes from this turn

This greeting succeeded as natural conversation. Tool Search engaged. The provider-visible surface was 8 tools, including the three discovery controls. Files, memory, web, and Workshop tools were deferred. Actual input fell from 8791 to 5652. Estimated prompt tokens fell from 13926 to 8252, enough for admission route `fits`. The user-visible 38 s wait was still mostly Git assembly plus first-turn prompt evaluation. Persistent skill and memory files did not change. Hardware cost remains material: cold load about 5.0 GiB, 16K KV cache about 2.2 GiB, swap already in use, and keep-alive expiry unloads the model within minutes.

## Unresolved questions

- Time to first token is unavailable.
- Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored.
- The 21:58:43 `/api/chat` is consistent with dashboard title generation, but the request body and token usage were not captured.
- Whether concurrent `sessions.diff` Git polls delayed prompt evaluation is unresolved.
- Immediate post-turn Gateway RSS, memory pressure, and Files MCP process lifetime were not sampled.
- The earlier A-chat recorded compiled schema JSON of 22,578 characters was not reproduced. Remeasured A-chat turn 1 trajectory compiled tools JSON is 22,553 characters. B-chat provider-visible compiled JSON is 5,117 characters.
- Gateway `chat.history` RPC was not re-executed this turn. Empty compiled history is taken from trajectory `messages: []`, budget `messageCount: 0`, and the stored transcript.
- Later B-chat turns may still trigger a skill review after the documented iteration threshold.
- B-chat turn 2 warm-prefill behavior is not yet measured. The model is currently unloaded.

## Next step

B-chat turn 1 is recorded. B-chat turn 2 is recorded in `docs/research/openclaw-condition-b-chat-turn-2.md`. B-chat turn 3 is recorded in `docs/research/openclaw-condition-b-chat-turn-3.md`. Keep later B-chat turns in this same session. The next scripted Control UI message is turn 4 from the assignment pack. The human issues that message. Do not start B-files, B-teach, or B-recall, and do not change Tool Search, prompts, model, context, keep-alive, permissions, or desktop tools without later approval.
