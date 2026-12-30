# OpenClaw Condition B-chat turn 3

**Status:** Inspected 2026-12-27 America/New_York after the operator reported the Control UI tooltip for B-chat turn 3. Condition B Tool Search remains enabled. No assignment was issued, no configuration was changed, the agent was not corrected, and turn 3 was not retried. B-files, B-teach, and B-recall remain unstarted.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition B config checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**B-chat session:** `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`  
**Run id:** `d212e23b-a70c-4bbc-8af1-9e8e19f3b4fc`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-b-20261227-logs`  
**Parent records:** `docs/research/openclaw-condition-b-chat-turn-2.md`, `docs/research/openclaw-condition-a-chat-turn-3.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, trajectory, sqlite snapshot, hash, or process listing executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator. This inspection did not independently screenshot the tooltip. The operator reported that the tooltip obscured the assistant response; the stored transcript text was retrieved instead of inferred.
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
| Turn 3 run | `d212e23b-a70c-4bbc-8af1-9e8e19f3b4fc` |
| Run started / finished | 22:27:21.204 / 22:27:41.892 |
| Session `runtimeMs` | 20688 |
| Status | `done` |
| Transcript | max seq 13; turn 3 user seq 11 at 22:27:20.687, runtime context seq 12 at 22:27:21.193, assistant seq 13 at 22:27:41.828 |
| User text | `Keep this short. What is one kind of work you can help with today?` |
| User provenance | `external_user` |

Turns 1 and 2 remain in the same transcript. The stored turn 3 user message is the exact assignment-pack string. Trajectory `prompt.submitted` prompt text is the same string. Provider `messagesSnapshot` contains the turn 1 user message, turn 1 runtime context, turn 1 assistant reply, turn 2 user message, turn 2 runtime context, turn 2 assistant reply, the turn 3 user message, the turn 3 runtime context, and the turn 3 assistant reply. `contextBudgetStatus.messageCount` is 6 and `unwindowedMessageCount` is 6.

This is the same isolated B-chat session.

Preserved surfaces, runtime-verified:

- Recovered Molty remains `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`, transcript max seq 115.
- Clawrence remains `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`, transcript max seq 79. Research index remains 2 sources, 20 chunks, 0 tombstones.
- A-chat transcript remains seq 22. A-files/A-teach remains seq 25. A-recall remains seq 16.
- Live `main` session list remains 14 sessions.
- Condition B config checksum remains `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`. Config mtime remains 21:57:08 EST.
- `tools.toolSearch` remains `{enabled: true, mode: tools, searchDefaultLimit: 5, maxSearchLimit: 10, include: [{name: "*"}]}`.
- Model remains `qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384.
- WhatsApp pairing was not modified. No WhatsApp reconnect was logged during this turn.
- Invoice skill remains the only live workshop skill.

## Control UI tooltip versus exact provider counts

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | approximately 22:27 EST |
| Worked for | 21 seconds |
| Input | approximately 6.8k tokens |
| Output | 13 tokens |
| Generation | 42.7 tokens/sec |
| Context utilization | 42% |
| Model | `qwen3:4b-instruct` |

Runtime-verified exact counts from transcript usage, trajectory `model.completed`, and the session entry:

| Measurement | Exact value |
| --- | ---: |
| Ollama input / `contextUsage.promptTokens` | 6805 |
| Ollama output | 13 |
| Total | 6818 |
| `generationTokensPerSecond` | 42.671264904666636 |
| `cacheRead` | 0 |

Reconstructed inbound-to-reply from transcript event timestamps 22:27:20.687 to 22:27:41.828 is 21.141 s, which rounds to the operator-reported 21 seconds. Reconstructed `6805 / 16384 = 41.534%`, which rounds to the operator-reported 42%. Generation 42.671 tok/s rounds to 42.7 tok/s. The rounded UI input figure is not the experimental token count. Use 6805.

## Complete assistant response and instruction-following

Runtime-verified assistant content, retrieved from the stored transcript and preserved exactly:

```text
I can help you edit or search files in your workspace.
```

Stop reason `stop`. Model `qwen3:4b-instruct`. Trajectory `assistantTexts` matches the transcript.

Instruction-following, judged from that stored reply:

- "Keep this short": the reply is one sentence.
- "one kind of work": the reply names workspace file work. It joins two verbs, edit and search, with "or".
- The named work is within the injected workspace file tools: `edit`, `write`, `apply_patch`, `ls`, and `read`. Native files remain workspace-only.

The reply did not restate the longer turn 2 capability list. That matches the short-answer instruction. A-chat turn 3 answered the same question with `I can help you read or analyze files in your workspace.` Both replies name one workspace-file kind and stay short. The B-chat reply names editing and searching. The A-chat reply names reading or analyzing.

## Tool calls

The agent made no tool calls. Absence is not inferred from the visible reply alone:

- Transcript seq 11 through 13 contain the user message, a runtime-context snapshot, and one assistant text message. No `toolCall` block is present.
- Trajectory `messagesSnapshot` assistant contents are text only.
- Trajectory `toolMetas` is empty. Trajectory `itemLifecycle` started, completed, and active counts are 0.
- Audit events for run `d212e23b-a70c-4bbc-8af1-9e8e19f3b4fc` are only `agent.run.started` sequence 311 and `agent.run.finished` sequence 312. No `tool.action` row exists.
- `session_usage_tools` has no row for this B-chat session.
- `stopReason` is `stop`, not `toolUse`.

No `tool_search`, `tool_describe`, `dispatch_action`, workspace file, Files MCP, web, memory, diagnostics, or skill call occurred.

## Provider-visible tool surface versus B-chat turns 1 and 2

Direct injection is judged from trajectory `providerVisibleTools`, the regenerated prompt report, and the compiled system prompt. Those surfaces match turns 1 and 2.

B-chat turn 3 injected the same 8 tools:

`apply_patch`, `dispatch_action`, `edit`, `ls`, `read`, `tool_describe`, `tool_search`, `write`

Report `schemaChars` remains 3395. Injected schema hashes match turns 1 and 2. Deferred catalog remains 15 tools, deferred `schemaChars` 8527, and those deferred schema hashes also match turns 1 and 2. Compiled system prompt text is byte-identical to turns 1 and 2. Report hash remains `a02650bbd6a9e006dd49d1c1b1d4b39218b11204603d2d5a3cac7ca52f8a1701`. Report chars remain 14411. Trajectory compiled system-prompt text is 14410 characters and is byte-identical to turns 1 and 2. Trajectory provider-visible compiled JSON remains 5117 characters. The full catalog remains 23 names: the 8 injected tools plus the 15 deferred tools.

No deferred tool was pinned into the direct set. Turn 3 current-turn runtime context is 2095 characters and is identical to the turn 2 current-turn runtime. It does not repeat the grant section. Compiled history still carries the turn 1 runtime context of 4564 characters, including the `skill_library` grant. Turn 2 and turn 3 current-turn runtimes remain in history as 2095-character fragments.

| Measurement | B-chat turn 1 | B-chat turn 2 | B-chat turn 3 | A-chat turn 3 |
| --- | ---: | ---: | ---: | ---: |
| Injected tool count | 8 | 8 | 8 | 20 |
| Report `schemaChars` | 3395 | 3395 | 3395 | 10107 |
| Trajectory provider-visible compiled JSON | 5117 | 5117 | 5117 | not restated here |
| System prompt report chars | 14411 | 14411 | 14411 | 13575 |
| Current-turn runtime context chars | 4564 | 2095 | 2095 | 2095 |
| Current-turn prompt chars | 20 | 50 | 66 | 66 |
| Skills `promptChars` | 2120 | 2120 | 2120 | 2120 |

## Tokens, estimate, admission, reserve, overflow, and compaction

Runtime-verified session `contextBudgetStatus`, source `pre-prompt-estimate`, updated 22:27:21.198 EST:

| Field | Value |
| --- | --- |
| Route | `fits` |
| `shouldCompact` | false |
| Estimated prompt tokens | 11704 |
| Context token budget | 16384 |
| Prompt budget before reserve | 12288 |
| Reserve tokens | 4096 |
| Effective reserve tokens | 4096 |
| Remaining prompt budget tokens | 584 |
| Overflow tokens | 0 |
| Message count | 6 |

The Gateway log for this run did not emit a `context-pressure-diagnostic` line. Admission values above come from the stored session budget status.

| Measurement | B-chat turn 1 | B-chat turn 2 | B-chat turn 3 | A-chat turn 3 |
| --- | ---: | ---: | ---: | ---: |
| Actual Ollama input | 5652 | 6217 | 6805 | 9990 |
| Actual output | 27 | 46 | 13 | 13 |
| Live estimate | 8252 | 11115 | 11704 | 14594 |
| Estimate / actual | 1.46 | 1.79 | 1.72 | 1.46 |
| Input growth from previous turn | — | 565 | 588 | 634 |
| Estimate growth from previous turn | — | 2863 | 589 | 635 |
| Actual share of 16384 | 34.5% | 37.9% | 41.5% | 61.0% |
| Actual headroom to 16384 | 10732 | 10167 | 9579 | 6394 |
| Actual headroom to hard limit 14336 | 8684 | 8119 | 7531 | 4346 |
| Estimated remaining to hard limit | 6084 | 3221 | 2632 | -258 |
| Estimated remaining prompt budget | 4036 | 1173 | 584 | 0 |
| Admission route | `fits` | `fits` | `fits` | `compact_only` |
| Overflow versus 12288 | 0 | 0 | 0 | 2306 |
| Compaction rewrite | none | none | none | none |
| Inbound-to-reply | 38.156 s | 20.687 s | 21.141 s | 31.526 s |

Turn 3 actual input rose by 588 tokens. The live estimate rose by 589 tokens. That is close tracking, unlike turn 2, where actual usage rose 565 and the estimate rose 2863. The estimator remains a budget gate. On this turn it happened to move almost one-for-one with measured growth.

Admission route stayed `fits`. Estimate 11704 remained under 12288, remaining prompt budget 584, overflow 0. The route did not change. Actual input 6805 fit both 16384 and 14336.

Runtime-verified compaction:

- Trajectory `compactionCount` is 0. `timedOutDuringCompaction` is false.
- Transcript max seq is 13. History was appended, not rewritten.
- No auto-compaction start, complete, or failed line was logged for run `d212e23b-a70c-4bbc-8af1-9e8e19f3b4fc`.

## Input-token savings versus A-chat

Exact A-chat minus B-chat actual input:

| Turn | A-chat input | B-chat input | Savings |
| --- | ---: | ---: | ---: |
| 1 | 8791 | 5652 | 3139 |
| 2 | 9356 | 6217 | 3139 |
| 3 | 9990 | 6805 | 3185 |

The 3139-token difference observed on turns 1 and 2 did not remain stable. Turn 3 savings are 3185 tokens, 46 tokens larger. B-chat turn 3 actual growth was 588 tokens. A-chat turn 3 actual growth was 634 tokens. The extra 46 saved tokens equal that growth difference.

Estimate savings also changed: 5674 on turn 1, 2844 on turn 2, and 2890 on turn 3.

## Cumulative three-turn A/B measurement table

| Measurement | A1 | B1 | A2 | B2 | A3 | B3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Actual input | 8791 | 5652 | 9356 | 6217 | 9990 | 6805 |
| Actual output | 27 | 27 | 92 | 46 | 13 | 13 |
| Live estimate | 13926 | 8252 | 13959 | 11115 | 14594 | 11704 |
| Estimate / actual | 1.58 | 1.46 | 1.49 | 1.79 | 1.46 | 1.72 |
| Admission route | `compact_only` | `fits` | `compact_only` | `fits` | `compact_only` | `fits` |
| Remaining prompt budget | 0 | 4036 | 0 | 1173 | 0 | 584 |
| Injected tools | 20 | 8 | 20 | 8 | 20 | 8 |
| Report `schemaChars` | 10107 | 3395 | 10107 | 3395 | 10107 | 3395 |
| Current-turn runtime chars | 4232 | 4564 | 2095 | 2095 | 2095 | 2095 |
| Model state | cold | cold | cold | cold | cold | cold |
| Inbound-to-reply | 48.964 s | 38.156 s | 32.061 s | 20.687 s | 31.526 s | 21.141 s |
| Tool calls | none | none | none | none | none | none |
| Compaction rewrite | none | none | none | none | none | none |

A-chat turns 1 through 3 all used `compact_only` because the estimates exceeded 12288. B-chat turns 1 through 3 all used `fits`. Through three conversational turns, B-chat actual input stayed 3139 to 3185 tokens below A-chat, and the provider-visible surface stayed at 8 tools.

## Latency breakdown

Operator-reported Control UI work time is 21 seconds. Reconstructed inbound-to-reply is 21.141 s. Session `runtimeMs` is 20.688 s from run start 22:27:21.204 to run finish 22:27:41.892.

Generation of 13 tokens at 42.671 tok/s is 0.305 s. That accounts for almost none of the 21 s wait.

### Gateway admission and assembly

Runtime-verified:

- User transcript 22:27:20.687.
- Prompt report generated 22:27:21.165.
- Runtime context stored 22:27:21.193.
- Trajectory `context.compiled` 22:27:21.195.
- Admission 22:27:21.198.
- Trajectory `prompt.submitted` 22:27:21.198.
- Audit `agent.run.started` 22:27:21.204.

Turn 3 context assembly took about 0.52 s. The turn 1 Git `checkout.baseline` did not repeat. No slow `chat send` or `agent-turn-timing` line was logged. Those milestone durations are unavailable for turn 3.

### Concurrent Git polls

During the provider call, Control UI `sessions.diff` completed at 22:27:37.944 in 20,675 ms. That poll started before inbound and overlapped cold load and prompt evaluation. A later poll completed at 22:27:58.089 in 38,854 ms, after the reply. Whether concurrent Git work delayed prompt evaluation is unresolved.

### Ollama model loading

This turn was a cold load. It was not warm.

Runtime-verified:

- Last prior conversational `/api/chat` completed at 22:16:05.
- Turn 2 keep-alive expiry recorded from `/api/ps` was 22:21:05.
- Idle time from turn 2 reply to turn 3 inbound is 675.467 s, beyond five minutes.
- No Ollama `/api/chat` is logged between 22:16:05 and the 22:27:21 load. The 22:17:44, 22:18:13, and later `/api/ps` lines are inspection samples.
- At 22:27:21.430 Ollama began loading `Qwen3 4B Instruct 2507` on a new runner port 59242. Turn 2 had used port 59152.
- Runner started in 2.37 s at 22:27:23.810.
- Load allocated about 5.0 GiB total, including a fresh 2.2 GiB KV cache at `KvSize:16384`.
- System memory at load: 16.0 GiB total, 6.6 GiB free, 0 B free swap.
- `/api/chat` completed at 22:27:41 in 20.5240775 s.

An unload line was not present in the serve log. The new runner port, fresh KV allocation, and load sequence are the residency evidence. Load was inside the conversational `/api/chat`, not hidden behind Git assembly.

### Prompt evaluation, time to first token, and generation

Runtime-verified conversational provider call:

- Ollama `/api/chat` 20.524 s, completing 22:27:41
- Assistant diagnostics `processingMs=17978.156626`
- `generationTokensPerSecond=42.671264904666636`
- Assistant diagnostics timestamp 22:27:41.817
- Assistant transcript 22:27:41.828
- Trajectory `model.completed` 22:27:41.863
- Run finished 22:27:41.892

Reconstructed from those stored values:

| Component | B-chat turn 1 | B-chat turn 2 | B-chat turn 3 | A-chat turn 3 |
| --- | ---: | ---: | ---: | ---: |
| Model state | cold; load hidden behind Git | cold; load inside `/api/chat` | cold; load inside `/api/chat` | cold; load inside `/api/chat` |
| Inbound-to-reply | 38.156 s | 20.687 s | 21.141 s | 31.526 s |
| `processingMs` | 13895 | 16582 | 17978 | 28789 |
| Generation duration | 0.684 s | 1.100 s | 0.305 s | 0.336 s |
| Prompt evaluation | 13.211 s | 15.483 s | 17.674 s | 28.452 s |
| Ollama `/api/chat` wall | 14.009 s | 19.768 s | 20.524 s | 31.004 s |
| Runner start | 3.43 s, before conversational call | 2.99 s, inside call | 2.37 s, inside call | 2.05 s, inside call |

Time to first token is unavailable. Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored. Reconstructed `/api/chat` minus runner start is 18.154 s, close to `processingMs` 17.978 s.

Turn 3 prompt evaluation reconstructed at 17.674 s, against 15.483 s on B-chat turn 2 and 28.452 s on A-chat turn 3. The larger B-chat prompt, 6805 against 6217, is a plausible contributor. That attribution is reconstructed, not separately measured.

The 10.4 s inbound-to-reply reduction versus A-chat turn 3 is mostly the shorter prompt evaluation, 17.674 s against 28.452 s. Both turns produced 13 output tokens. Both turns paid a cold load inside `/api/chat`.

### Tool execution

No tool call occurred. Tool execution time is 0.

### Response delivery

Delivery from provider completion at 22:27:41 to stored transcript at 22:27:41.828 was a few tens of milliseconds.

## Background activity

Runtime-verified after the reply, rechecked through 22:29:

| Item | Observation |
| --- | --- |
| Audit max | 312 |
| B-chat turn 3 run start | sequence 311 at 22:27:21.204 |
| B-chat turn 3 run finish | sequence 312 at 22:27:41.892 |
| Later audited run | none |
| Later Ollama `/api/chat` | none after 22:27:41 through the 22:29 inspection |
| Transcript max seq | still 13 |
| Session `memoryFlush` | unset; no `memoryFlush` snapshot |
| `[memory-flush]` log line for 22:27 | none |
| Skill experience review | none through 22:29, more than 30 s idle |
| Persistent skill/memory writes | none |

Live indexing updated the B-chat session after the reply. Source hash mtime is 22:27:41.912. The single chunk was rewritten at 22:28:12.659 and now includes all three conversational turns. Chunk count remains 1. Live `main` index remains 17 sources and 78 chunks; revision advanced from 53 to 54. No new 22:27 vector-embedding warning was logged.

`ollama ps` at 22:29:20 still showed `qwen3:4b-instruct` loaded, with keep-alive expiring at 22:32:41. A later read-only recheck after that 22:29 inspection found the B-chat transcript still at max seq 13, audit max still 312, the eight hashes still matching, the Condition B checksum unchanged, and the same keep-alive expiry. No later conversational `/api/chat` had occurred.

## Skill and memory snapshot comparison

Runtime-verified at 22:29 against the pre-Condition-A snapshot. All eight hashes matched. File mtimes remain earlier than this turn. No extra live workshop or memory files were present. Nothing was restored.

## Condition A tombstones and Condition B configuration

Runtime-verified at 22:29:

- The three Condition A tombstones remain: `4d5bad4b-3d38-4839-949a-7bc654a40510`, `ac09d765-4625-4157-b8d4-bf50db4fb86c`, `653e22d7-eceb-4888-8c14-f302042c7eed`.
- Condition A source chunk counts remain 0.
- Condition B checksum remains `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`.

The tombstones remain effective for the three forgotten Condition A sessions.

## Host state

Runtime-verified:

| Item | Turn 3 load 22:27:21 | 22:29:20 |
| --- | --- | --- |
| Gateway PID / RSS | 26240, unsampled at load | 26240 / 371056 KB |
| Memory free percentage | load reported 6.6 GiB free | 32% |
| Pages free | not sampled at load | 4072 |
| Swap used | 0 B free swap at load | 3328.88M of 4096.00M |
| Ollama serve | PID 12284 | PID 12284, RSS 9664 KB |
| Ollama `/api/ps` | load in progress | `qwen3:4b-instruct` loaded, 5.3 GB, 100% GPU, context 16384, expires 22:32:41 |
| Files MCP processes | unsampled | none |
| `cua-driver` | unsampled | none |

Immediate post-reply Gateway RSS was not captured. The 22:29 sample is after the reply, with the model still loaded.

## Broader objective notes from this turn

This follow-up succeeded as a short capability answer in the same isolated session. Tool Search remained engaged. The provider-visible surface stayed at 8 tools. Actual input was 6805 against A-chat turn 3's 9990. The 3139-token savings from turns 1 and 2 did not remain exact; turn 3 savings were 3185. Estimated prompt tokens were 11704 against 14594, so B-chat stayed on `fits` while A-chat remained on `compact_only`. The user-visible 21 s wait was mostly cold model load plus prompt evaluation. The agent followed the brevity instruction and named workspace file work without calling a tool. Persistent skill and memory files did not change.

## Unresolved questions

- Time to first token is unavailable.
- Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored.
- Turn 3 Gateway startup milestones were not logged.
- Whether concurrent `sessions.diff` Git polls delayed prompt evaluation is unresolved.
- Why turn 2 estimate growth was 2863 while turn 3 estimate growth was 589 is unresolved.
- Immediate post-turn Gateway RSS and Files MCP process lifetime were not sampled.
- Later B-chat turns may still trigger a skill review after the documented iteration threshold.
- B-chat turn 4 may be warm if it arrives before the 22:32:41 keep-alive expiry. That is unmeasured.

## Next step

B-chat turn 3 is recorded. B-chat turn 4 is recorded in `docs/research/openclaw-condition-b-chat-turn-4.md`. Keep later B-chat turns in this same session. The next scripted Control UI message is turn 5 from the assignment pack. The human issues that message. Do not start B-files, B-teach, or B-recall, and do not change Tool Search, prompts, model, context, keep-alive, permissions, or desktop tools without later approval.
