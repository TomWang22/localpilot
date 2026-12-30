# OpenClaw Condition A-chat turn 3

**Status:** Inspected 2026-12-27 America/New_York after the operator confirmed that Condition A-chat turn 3 completed in the same isolated session. Condition A remains on the current config. Condition B remains unapproved. No config change, runtime patch, Tool Search enablement, keep-alive change, recovered-session reset, desktop-tool restore, permission grant, perception install, model download, context increase, prompt edit, routing change, or extra tool authorization was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**A-chat session:** `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`  
**Run id:** `2a46bbb7-6512-4940-b688-ff917ac566a2`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-condition-a-chat-turn-1.md`, `docs/research/openclaw-condition-a-chat-turn-2.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, session entry, prompt report, Ollama serve log, or hash executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator. This inspection did not independently screenshot the tooltip.
- **Source-inspected:** installed runtime source.
- **Documented:** installed OpenClaw docs or the approved assignment pack.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

This inspection used the local sqlite transcript, session entry, prompt report, audit log, Gateway log, and Ollama serve log. Direct injection is judged from the regenerated prompt report.

## Isolation and turn continuity

Runtime-verified at 20:58:

| Item | Observed state |
| --- | --- |
| A-chat session key | `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` |
| A-chat session id | `4d5bad4b-3d38-4839-949a-7bc654a40510` |
| Display name | `Hey Hows It Going` |
| Turn 3 run | `2a46bbb7-6512-4940-b688-ff917ac566a2` |
| Run started / finished | 20:54:36.813 / 20:55:08.137 |
| Session `runtimeMs` | 31324 |
| Status | `done` |
| Transcript | max seq 13; turn 3 user seq 11 at 20:54:36.364, runtime context seq 12 at 20:54:36.806, assistant seq 13 at 20:55:07.890 |
| User text | `Keep this short. What is one kind of work you can help with today?` |
| Assistant text | `I can help you read or analyze files in your workspace.` |

Turns 1 and 2 remain in the same transcript. The stored turn 3 user message is the exact assignment-pack string. `contextBudgetStatus.messageCount` is 6 at admission.

Preserved surfaces, runtime-verified:

- Recovered Molty last seq remains 115. Clawrence last seq remains 79.
- Config checksum unchanged. `tools.toolSearch` remains `false`. Model remains `qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384.
- Molty `alsoAllow` still excludes CUA tools. Global deny still covers `exec`, `process`, browser, computer, nodes, and message.
- Filesystem MCP remains read-only against the probe directory. CUA MCP remains registered with the read-only filter.
- WhatsApp remains enabled and bound to `main`. Pairing was not modified.
- Invoice skill remains the only live workshop skill.

## Control UI tooltip versus exact provider counts

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | December 27, 2026, 8:55 PM EST |
| Worked for | 32 seconds |
| Input | approximately 10k tokens |
| Output | 13 tokens |
| Generation | 38.7 tokens/sec |
| Context utilization | 61% |
| Model | `qwen3:4b-instruct` |

Runtime-verified exact counts from transcript usage and the session entry:

| Measurement | Exact value |
| --- | ---: |
| Ollama input / `promptTokens` | 9990 |
| Ollama output | 13 |
| Total | 10003 |
| `generationTokensPerSecond` | 38.677535676999405 |
| `cacheRead` / `cacheWrite` | 0 / 0 |

Reconstructed: `9990 / 16384 = 60.974%`, which rounds to the operator-reported 61%. Reconstructed inbound-to-reply is 31.526 s, which rounds to the operator-reported 32 seconds. The rounded UI input figure is not the experimental token count. Use 9990.

## Tool calls and instruction-following

Runtime-verified: the agent made no tool calls. Transcript seq 11 through 13 contain the user message, a runtime-context snapshot, and one assistant text message. Audit events for this run are only `agent.run.started` and `agent.run.finished`. `stopReason` is `stop`.

Instruction-following, judged from the stored reply:

- "Keep this short": the reply is one sentence.
- "one kind of work": the reply names one kind, reading or analyzing workspace files.
- The named work is within the injected workspace file tools.

The reply did not restate the longer turn 2 capability list. That matches the short-answer instruction.

Turn 3 regenerated `systemPromptReport` at 20:54:36.786. The report lists the same 20 injected tools, `schemaChars` 10107, skills `promptChars` 2120, and the same system-prompt hash `b21e82bfc71d223559fc5f20b4f9b2f650867a430648086f5c4a7ffbb155dd99`. Schema hashes match turn 2. `tool_search` and CUA tools remained absent. Files schemas remained directly injected. Current-turn prompt chars were 66. Runtime context chars were 2095.

## Three-turn comparison

| Measurement | Turn 1 | Turn 2 | Turn 3 |
| --- | ---: | ---: | ---: |
| Actual input | 8791 | 9356 | 9990 |
| Actual output | 27 | 92 | 13 |
| Live estimate | 13926 | 13959 | 14594 |
| Estimate / actual | 1.58 | 1.49 | 1.46 |
| Input growth from previous turn | — | 565 | 634 |
| Estimate growth from previous turn | — | 33 | 635 |
| Actual share of 16384 | 53.7% | 57.1% | 61.0% |
| Actual headroom to 16384 | 7593 | 7028 | 6394 |
| Actual headroom to hard limit 14336 | 5545 | 4980 | 4346 |
| Estimated remaining to hard limit | 410 | 377 | -258 |
| Estimated remaining prompt budget | 0 | 0 | 0 |
| Admission route | `compact_only` | `compact_only` | `compact_only` |
| `shouldCompact` | true | true | true |
| Overflow versus 12288 | 1638 | 1671 | 2306 |
| Compaction rewrite | none | none | none |
| Injected tools / `schemaChars` | 20 / 10107 | 20 / 10107 | 20 / 10107 |
| Runtime context chars | 4232 | 2095 | 2095 |
| Current-turn prompt chars | 20 | 50 | 66 |
| Model state | cold | cold | cold |
| Inbound-to-reply | 48.964 s | 32.061 s | 31.526 s |

Turn 3 actual input rose by 634 tokens from turn 2. The live estimate rose by 635 tokens. That differs from turn 2, where actual usage rose 565 and the estimate rose only 33. The estimator remains a conservative budget gate. Turn 3 is the first A-chat conversational estimate above the reconstructed 14336 hard input limit.

Admission still used `route=compact_only` and still sent the request. Actual input 9990 fit both 16384 and 14336. History was not rewritten. No auto-compaction start, complete, or failed line was logged for run `2a46bbb7-6512-4940-b688-ff917ac566a2`. Session `memoryFlush.compactionCount` remains 0.

The earlier recovered skill-review estimate 15366 also exceeded 14336 and still succeeded. How an over-limit estimate is admitted remains incompletely specified from logs alone. What is runtime-verified here is that estimate 14594 was admitted, compaction did not run, and Ollama evaluated 9990 actual tokens.

Persistent state after all three turns: workshop skills, `MEMORY.md`, `USER.md`, and daily memory hashes still match the pre-Condition-A snapshot.

## Cold versus warm

Turn 3 was a cold load. Dashboard timestamps were not used as residency evidence.

Runtime-verified from the Ollama serve log and runner lines:

- Last prior conversational `/api/chat` completed at 20:48:45.
- Serve config records `OLLAMA_KEEP_ALIVE:5m0s` and `OLLAMA_NUM_PARALLEL:1`.
- Idle time from turn 2 reply to turn 3 inbound is 351.066 s, beyond five minutes.
- No Ollama request is logged between 20:51:19 `/api/ps` and the 20:54:37 load.
- At 20:54:37.011 Ollama started a new runner on port 58263. Turn 2 had used port 58195.
- Runner started in 2.05 s at 20:54:39.067.
- Load allocated about 5.0 GiB total, including a fresh 2.2 GiB KV cache at `KvSize:16384`.
- System memory at load: 16.0 GiB total, 6.9 GiB free, 0 B free swap.
- `/api/chat` completed at 20:55:07 in 31.00412625 s.

An unload line was not present in the serve log. The new runner process, new port, fresh KV allocation, and load sequence are the residency evidence. A warm turn 2 KV cache could not have survived this reload.

The ggml log line `keep_alive = 180 s` is a Metal residency-set note. It is not the Ollama model keep-alive setting.

## Why 13 tokens still took about 32 seconds

Generation of 13 tokens at 38.677535676999405 tok/s is 0.336 s. That matches the operator observation of about 0.34 s and accounts for almost none of the 32 s wait.

Reconstructed inbound-to-reply is 31.526 s from user transcript 20:54:36.364 to assistant transcript 20:55:07.890.

### Prompt assembly

Runtime-verified:

- User transcript 20:54:36.364
- Prompt report 20:54:36.786
- Runtime context 20:54:36.806
- Admission 20:54:36.809
- Audit run started 20:54:36.813

Assembly took about 0.45 s. The first-turn Git `checkout.baseline` of about 24 s did not repeat. No slow `chat send` or `agent-turn-timing` line was logged. Those milestone durations are unavailable.

### Model loading

Runtime-verified: cold load began at 20:54:37.010, after assembly, and the runner started at 20:54:39.067. Load was inside the 31.004 s `/api/chat`, not hidden behind a long Git baseline.

### Prompt evaluation and generation

Runtime-verified:

- Assistant diagnostics `processingMs=28788.601626`
- Source-inspected installed timing: `processingMs` is prompt evaluation plus generation; load is excluded.

Reconstructed:

| Component | Turn 1 | Turn 2 | Turn 3 |
| --- | ---: | ---: | ---: |
| Runner start | 2.99 s, before conversational call | 2.76 s, inside call | 2.05 s, inside call |
| `/api/chat` wall | 24.543 s | 31.143 s | 31.004 s |
| `processingMs` | 24.431 s | 28.171 s | 28.789 s |
| Generation | 0.692 s | 2.585 s | 0.336 s |
| Prompt evaluation | 23.739 s | 25.587 s | 28.452 s |

Time to first token is unavailable. Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored. Reconstructed `/api/chat` minus runner start is 28.954 s, close to `processingMs` 28.789 s.

The 32 s wait is therefore assembly plus cold load plus a full cold prompt evaluation of 9990 tokens, plus 0.336 s of generation.

### Background processing and delivery

Runtime-verified:

- Assistant diagnostics timestamp 20:55:07.888
- Assistant transcript 20:55:07.890
- Audit run finished 20:55:08.137

Delivery after provider completion was a few to a few hundred milliseconds. No detached model call ran during the visible turn. The overlapping Git poll is recorded below and is not a second model call.

## KV cache reuse

Available logs do not establish cache reuse on any of the three A-chat turns.

Runtime-verified on turn 3:

- Transcript `cacheRead` 0, `cacheWrite` 0
- `cacheTelemetry.state` = `unavailable`
- Session `cacheUnmeasuredInput` = 9990

Source-inspected `unmeasuredCacheInput`: when cache telemetry is unavailable, OpenClaw treats the reported input as unmeasured cache coverage. `cacheUnmeasuredInput=9990` therefore means cache reuse was not measured. It is not evidence that 9990 tokens were served from cache.

Turn 3 also cold-loaded a new runner and allocated a new KV cache. Any turn 2 KV state was gone before prompt evaluation began.

Turn 2 and turn 3 stored runtime-context text is identical, 2095 characters. Turn 1 runtime context was 4232 characters and included extra fragments. Identical later runtime context would matter for prefix reuse only on a warm runner. This turn was cold, so that comparison cannot demonstrate reuse.

Whether a changed runtime-context block would invalidate a reusable prefix on a later warm turn is unresolved from these logs. No warm A-chat follow-up has been measured yet. Ollama prompt-cache hit counts were not present in the serve log.

## Concurrent Git polling

Runtime-verified: Control UI `sessions.diff` overlapped turn 3.

- Poll completed 20:54:55.453 in 21,057 ms. Reconstructed start is about 20:54:34.396, before the 20:54:36.364 inbound message.
- The poll therefore overlapped assembly, cold load, and the first part of prompt evaluation, and finished at 20:54:55 while `/api/chat` was still running.
- Slowest Git command was `ls-files` at 20,716 ms, termination `output-limit`.
- A later poll completed at 20:55:34.193 in 26,033 ms, after the reply.

The Gateway process logged the Git work on the main thread. Ollama is a separate process. Concurrent host work is verified. Whether that Git polling delayed prompt evaluation is unresolved. Turn 3 reconstructed prompt evaluation was 28.452 s, against 25.587 s on cold turn 2 and 23.739 s on cold turn 1, while actual input also grew. Those observations do not isolate contention.

## Memory flush, skill review, and persistent files

Runtime-verified after the reply, rechecked at 20:58:

| Item | Observation |
| --- | --- |
| Later audited run | none; last audit sequence remains 274 |
| Later Ollama `/api/chat` | none after 20:55:07 |
| Session `memoryFlush` | `{kind: succeeded, compactionCount: 0}` |
| `[memory-flush]` log line for 20:54/20:55 | none |
| Skill experience review | none through 20:58, more than 30 s idle |
| Persistent file changes | none |
| Transcript after seq 13 | none |

No second or third flush model call is evidenced after turns 2 or 3. The `memoryFlush.kind = succeeded` flag may still be leftover from the turn 1 flush. Snapshot hashes still match. `ollama ps` at 20:58 still showed `qwen3:4b-instruct` loaded.

## Host state

Runtime-verified:

- Turn 3 load reported 6.9 GiB free system memory and 0 B free swap.
- 20:58 inspection: model loaded, 5.3 GB, 100% GPU, context 16384.
- 20:58 swap 3735.69 MB used of 5120 MB.
- Gateway PID 26105 remained the same process.

## Unresolved questions

- Time to first token is unavailable.
- Separate Ollama load, prompt-eval, and eval durations were not stored.
- An Ollama unload line between turn 2 and turn 3 was not logged.
- Admission of estimate 14594 above the reconstructed 14336 hard limit is observed, not fully explained by the stored diagnostic line.
- Whether concurrent Git polling delayed prompt evaluation is unresolved.
- Warm KV reuse remains unmeasured on A-chat, because turns 1 through 3 were all cold.
- Whether a later warm turn would reuse a prefix if runtime context stayed identical is unresolved.
- Later turns may still trigger a skill review after the documented iteration threshold.
- A later A-chat turn 4 may be warm if it arrives before keep-alive expiry. That is unmeasured.

## Next step

A-chat turn 3 is recorded. Keep later A-chat turns in this same session. The next scripted Control UI message is turn 4 from the assignment pack. The human issues that message. Preserve the identical script for Condition B. Do not enable Tool Search, change keep-alive, increase context, modify prompts, install perception, restore CUA tools, grant permissions, or download models. Condition B remains unapproved.
