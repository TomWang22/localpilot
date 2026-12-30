# OpenClaw Condition A-chat turn 4

**Status:** Inspected 2026-12-27 America/New_York after the operator confirmed that Condition A-chat turn 4 completed in the same isolated session. Condition A remains on the current config. Condition B remains unapproved. No config change, runtime patch, Tool Search enablement, keep-alive change, recovered-session reset, desktop-tool restore, permission grant, perception install, model download, context increase, prompt edit, routing change, or extra tool authorization was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**A-chat session:** `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`  
**Run id:** `6fb6374f-5858-442e-bb99-bcadcaf69e66`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-condition-a-chat-turn-1.md`, `docs/research/openclaw-condition-a-chat-turn-2.md`, `docs/research/openclaw-condition-a-chat-turn-3.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, session entry, prompt report, Ollama serve log, or hash executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator. This inspection did not independently screenshot the tooltip.
- **Source-inspected:** installed runtime source.
- **Reconstructed:** computed from stored usage, durations, timestamps, and source-inspected estimator constants.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

This inspection used the local sqlite transcript, session entry, prompt report, audit log, Gateway log, and Ollama serve log. Direct injection is judged from the regenerated prompt report.

## Isolation and exact reply

Runtime-verified at 21:03:

| Item | Observed state |
| --- | --- |
| A-chat session key | `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` |
| A-chat session id | `4d5bad4b-3d38-4839-949a-7bc654a40510` |
| Display name | `Hey Hows It Going` |
| Turn 4 run | `6fb6374f-5858-442e-bb99-bcadcaf69e66` |
| Run started / finished | 21:00:44.420 / 21:01:17.770 |
| Session `runtimeMs` | 33350 |
| Status | `done` |
| Transcript | max seq 16; turn 4 user seq 14 at 21:00:43.970, runtime context seq 15 at 21:00:44.413, assistant seq 16 at 21:01:17.725 |
| User text | `Thanks. Please keep that answer to two sentences.` |

Exact stored assistant text, including the two trailing spaces after the first sentence:

```text
I can help you read or analyze files in your workspace.  
Just let me know which one you'd like me to check.
```

Turns 1 through 3 remain in the same transcript. The stored turn 4 user message is the exact assignment-pack string. `contextBudgetStatus.messageCount` is 9 at admission.

Preserved surfaces, runtime-verified:

- Recovered Molty last seq remains 115. Clawrence last seq remains 79.
- Config checksum unchanged. `tools.toolSearch` remains `false`. Model remains `qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384. `maxTokens` and `num_predict` remain 2048.
- Molty `alsoAllow` still excludes CUA tools. Global deny still covers `exec`, `process`, browser, computer, nodes, and message.
- Filesystem MCP remains read-only against the probe directory. CUA MCP remains registered `--direct` with filter `list_apps`, `list_windows`, `get_window_state`.
- WhatsApp remains enabled and bound to `main`. Pairing was not modified.
- Invoice skill remains the only live workshop skill.

## Reference resolution, sentence count, and instruction following

The user said "that answer". The immediately preceding assistant reply was the turn 3 sentence `I can help you read or analyze files in your workspace.` The turn 4 reply restates that same capability. Reference resolution succeeded.

The stored reply contains two sentences. That matches "keep that answer to two sentences."

Capability accuracy: reading or analyzing workspace files is within the injected `read` / `ls` tools and the workspace-only file policy. The second sentence offers to check a file. That is consistent with those tools. "Which one" is slightly loose, because turn 3 named one kind of work rather than a list of files.

Runtime-verified: the agent made no tool calls. Transcript seq 14 through 16 contain the user message, a runtime-context snapshot, and one assistant text message. Audit events for this run are only `agent.run.started` and `agent.run.finished`. `stopReason` is `stop`.

The reply stayed on the turn 3 capability and did not restore the longer turn 2 list.

## Control UI tooltip versus exact provider counts

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | December 27, 2026, 9:01 PM EST |
| Worked for | 34 seconds |
| Input | approximately 10.5k tokens |
| Output | 27 tokens |
| Generation | 36.3 tokens/sec |
| Context utilization | 64% |
| Model | `qwen3:4b-instruct` |

Runtime-verified exact counts from transcript usage and the session entry:

| Measurement | Exact value |
| --- | ---: |
| Ollama input / `promptTokens` | 10539 |
| Ollama output | 27 |
| Total | 10566 |
| `generationTokensPerSecond` | 36.29123308085576 |
| `cacheRead` / `cacheWrite` | 0 / 0 |
| Live estimate | 15144 |
| Runtime context chars | 2095 |
| Current-turn prompt chars | 49 |
| Injected tools / `schemaChars` | 20 / 10107 |
| Runtime context size | 16384 |

Reconstructed: `10539 / 16384 = 64.325%`, which rounds to the operator-reported 64%. Reconstructed inbound-to-reply is 33.755 s, which rounds to the operator-reported 34 seconds. The rounded UI input figure is not the experimental token count. Use 10539.

Turn 4 regenerated `systemPromptReport` at 21:00:44.396. The report lists the same 20 injected tools, `schemaChars` 10107, skills `promptChars` 2120 and 25 skill entries, and the same system-prompt hash `b21e82bfc71d223559fc5f20b4f9b2f650867a430648086f5c4a7ffbb155dd99`. `tool_search` and CUA tools remained absent. Files schemas remained directly injected. Runtime-context text is identical to turns 2 and 3, 2095 characters.

## Four-turn comparison

| Measurement | Turn 1 | Turn 2 | Turn 3 | Turn 4 |
| --- | ---: | ---: | ---: | ---: |
| Actual input | 8791 | 9356 | 9990 | 10539 |
| Actual output | 27 | 92 | 13 | 27 |
| Live estimate | 13926 | 13959 | 14594 | 15144 |
| Estimate / actual | 1.58 | 1.49 | 1.46 | 1.44 |
| Input growth from previous turn | — | 565 | 634 | 549 |
| Estimate growth from previous turn | — | 33 | 635 | 550 |
| Actual share of 16384 | 53.7% | 57.1% | 61.0% | 64.3% |
| Actual headroom to 16384 | 7593 | 7028 | 6394 | 5845 |
| Actual headroom to hard limit 14336 | 5545 | 4980 | 4346 | 3797 |
| Estimated remaining to hard limit | 410 | 377 | -258 | -808 |
| Estimated remaining to 16384 | 2458 | 2425 | 1790 | 1240 |
| Estimated remaining prompt budget | 0 | 0 | 0 | 0 |
| Admission route | `compact_only` | `compact_only` | `compact_only` | `compact_only` |
| `shouldCompact` | true | true | true | true |
| Overflow versus 12288 | 1638 | 1671 | 2306 | 2856 |
| Compaction rewrite | none | none | none | none |
| Injected tools / `schemaChars` | 20 / 10107 | 20 / 10107 | 20 / 10107 | 20 / 10107 |
| Runtime context chars | 4232 | 2095 | 2095 | 2095 |
| Current-turn prompt chars | 20 | 50 | 66 | 49 |
| Model state | cold | cold | cold | cold |
| Inbound-to-reply | 48.964 s | 32.061 s | 31.526 s | 33.755 s |

Turn 4 actual input rose by 549 tokens from turn 3. The live estimate rose by 550 tokens. The estimator remains a conservative budget gate. Turns 3 and 4 both produced estimates above the reconstructed 14336 hard input limit. Actual usage stayed below both 14336 and 16384.

Persistent state after four turns: workshop skills, `MEMORY.md`, `USER.md`, and daily memory hashes still match the pre-Condition-A snapshot.

## Admission decision

Runtime-verified admission at 21:00:44.417: `route=compact_only`, `estimatedPromptTokens=15144`, `promptBudgetBeforeReserve=12288`. Session `contextBudgetStatus` records `source: pre-prompt-estimate`, `shouldCompact: true`, `remainingPromptBudgetTokens: 0`, `overflowTokens: 2856`, `reserveTokens: 4096`, `contextTokenBudget: 16384`, `messageCount: 9`, `unwindowedMessageCount: 9`.

The estimate again exceeded the reconstructed hard input limit: `15144 > 14336`. Inference was still permitted. Actual Ollama input was 10539.

### Fixed prompt cost, history cost, and provider-measured context

Runtime-verified fixed surface this turn:

- System prompt 13575 chars, hash unchanged
- Report `schemaChars` 10107
- Skills `promptChars` 2120
- Current-turn user prompt 49 chars
- Runtime context 2095 chars

Turn 1 admission estimate was 13926 with `messageCount: 0`. That is the closest stored measurement of the isolated first-turn surface. Turn 4 estimate 15144 is 1218 higher. No stored log split 15144 into fixed prompt tokens versus history tokens. That component split is unavailable.

History cost is visible in actual usage even without a stored split: actual input rose from 8791 on turn 1 to 10539 on turn 4, while the injected tool report stayed at 20 tools and 10107 schema characters.

Turn 3 stored provider usage was available: `promptTokens` 9990, `totalTokens` 10003. Source-inspected `estimateTranscriptBoundaryTokenPressure` can set pressure `source` to `provider_context_usage` when the last assistant message has available `contextUsage.totalTokens`. In that path the estimate is provider `totalTokens` plus `ceil(unmeasuredAndLaterMessages * 1.2)`, and tool-schema tokens are not added again. The live admission line did not log `pressureSource`. Session `contextBudgetStatus.source` is the wrapper value `pre-prompt-estimate`, not that pressure source. Whether admission used the turn 3 provider measurement is therefore not directly logged.

Reconstructed check against a provider-usage path: if admission had started from turn 3 `totalTokens` 10003, the remaining 5141 estimated tokens would have to come from the new user message and runtime context. Those texts are 49 and 2095 characters. Source-inspected estimator constants are `CHARS_PER_TOKEN_ESTIMATE=4` and `SAFETY_MARGIN=1.2`. Even a conservative rendering of those new texts does not reconstruct 5141 tokens. The stored 15144 is therefore not explained by 10003 plus the new turn text alone. A full transcript estimate remains the more consistent reconstruction. Because `pressureSource` was not logged, provider-measured admission is unresolved rather than proven absent.

### Why inference was permitted

Runtime-verified:

- Estimate 15144 was above 14336 and above 12288.
- Estimate 15144 was still below the configured window 16384, with 1240 estimated tokens remaining.
- No auto-compaction start, complete, or failed line was logged.
- Transcript max seq is 16. History was not rewritten.
- The request reached Ollama and returned 10539 actual input tokens.

Source-inspected request-boundary code refuses to send when the estimated prompt exceeds `contextWindow`. It does not refuse at the reconstructed 14336 figure. `14336` remains `16384 - 2048` reserved reply tokens from earlier records. Turn 4's estimate fit the window even though it exceeded that reconstructed input limit.

Source-inspected preflight marks `compact_only` when the estimate exceeds `promptBudgetBeforeReserve` 12288. That flag is a compaction route. It is not by itself a send refusal. The exact skip branch that left history uncompacted on this turn is not named in the Gateway log. What is verified is that compaction did not rewrite the transcript and the provider call still ran.

The earlier recovered skill-review estimate 15366 also exceeded 14336 and still succeeded. Turn 3 estimate 14594 and turn 4 estimate 15144 repeat that over-limit admission pattern on A-chat.

## Cold versus warm

Turn 4 was a cold load. Dashboard timestamps were not used as residency evidence. KV cache reuse was not inferred from later residency.

Runtime-verified from the Ollama serve log and runner lines:

- Last prior conversational `/api/chat` completed at 20:55:07.
- Serve config records `OLLAMA_KEEP_ALIVE:5m0s` and `OLLAMA_NUM_PARALLEL:1`.
- Idle time from turn 3 reply to turn 4 inbound is 336.080 s, beyond five minutes.
- No conversational Ollama request is logged between 20:55:07 and the 21:00:44 load. `/api/ps` polls at 20:58 did not keep a conversational runner.
- At 21:00:44.626 Ollama started a new runner on port 58320. Turn 3 had used port 58263.
- Runner started in 2.01 s at 21:00:46.641.
- Load allocated about 5.0 GiB total, including a fresh 2.2 GiB KV cache at `KvSize:16384`.
- System memory at load: 16.0 GiB total, 7.2 GiB free, 0 B free swap.
- `/api/chat` completed at 21:01:17 in 33.22582225 s.

An unload line was not present in the serve log. The new runner process, new port, fresh KV allocation, and load sequence are the residency evidence. A warm turn 3 KV cache could not have survived this reload.

## Why 27 tokens still took about 34 seconds

Generation of 27 tokens at 36.29123308085576 tok/s is 0.744 s. That accounts for almost none of the 34 s wait.

Reconstructed inbound-to-reply is 33.755 s from user transcript 21:00:43.970 to assistant transcript 21:01:17.725.

### Prompt assembly

Runtime-verified:

- User transcript 21:00:43.970
- Prompt report 21:00:44.396
- Runtime context 21:00:44.413
- Admission 21:00:44.417
- Audit run started 21:00:44.420

Assembly took about 0.45 s. The first-turn Git `checkout.baseline` of about 24 s did not repeat. No slow `chat send` or `agent-turn-timing` line was logged. Those milestone durations are unavailable.

### Model loading

Runtime-verified: cold load began at 21:00:44.626, after assembly, and the runner started at 21:00:46.641. Load was inside the 33.226 s `/api/chat`.

### Prompt evaluation and generation

Runtime-verified:

- Assistant diagnostics `processingMs=31042.897834`
- Source-inspected installed timing: `processingMs` is prompt evaluation plus generation; load is excluded.

Reconstructed:

| Component | Turn 1 | Turn 2 | Turn 3 | Turn 4 |
| --- | ---: | ---: | ---: | ---: |
| Runner start | 2.99 s, before conversational call | 2.76 s, inside call | 2.05 s, inside call | 2.01 s, inside call |
| `/api/chat` wall | 24.543 s | 31.143 s | 31.004 s | 33.226 s |
| `processingMs` | 24.431 s | 28.171 s | 28.789 s | 31.043 s |
| Generation | 0.692 s | 2.585 s | 0.336 s | 0.744 s |
| Prompt evaluation | 23.739 s | 25.587 s | 28.452 s | 30.299 s |

Time to first token is unavailable. Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored. Reconstructed `/api/chat` minus runner start is 31.216 s, close to `processingMs` 31.043 s.

The 34 s wait is therefore assembly plus cold load plus a full cold prompt evaluation of 10539 tokens, plus 0.744 s of generation.

### Background processing and delivery

Runtime-verified:

- Assistant diagnostics timestamp 21:01:17.720
- Assistant transcript 21:01:17.725
- Audit run finished 21:01:17.770

Delivery after provider completion was a few to a few hundred milliseconds. No detached model call ran during the visible turn. The overlapping Git poll is recorded below and is not a second model call.

## KV cache reuse

Available logs do not establish cache reuse on any of the four A-chat turns.

Runtime-verified on turn 4:

- Transcript `cacheRead` 0, `cacheWrite` 0
- `cacheTelemetry.state` = `unavailable`
- Session `cacheUnmeasuredInput` = 10539

Source-inspected `unmeasuredCacheInput`: when cache telemetry is unavailable, OpenClaw treats the reported input as unmeasured cache coverage. `cacheUnmeasuredInput=10539` therefore means cache reuse was not measured. It is not evidence that 10539 tokens were served from cache.

Turn 4 also cold-loaded a new runner and allocated a new KV cache. Any turn 3 KV state was gone before prompt evaluation began. Later `ollama ps` residency after the reply is keep-alive, not evidence of prefix reuse during this turn.

Turns 2 through 4 stored runtime-context text is identical, 2095 characters. Identical later runtime context would matter for prefix reuse only on a warm runner. This turn was cold, so that comparison cannot demonstrate reuse.

## Concurrent Git polling

Runtime-verified: Control UI `sessions.diff` overlapped turn 4.

- Poll completed 21:01:01.348 in 19,955 ms. Reconstructed start is about 21:00:41.393, before the 21:00:43.970 inbound message.
- The poll therefore overlapped assembly, cold load, and the first part of prompt evaluation, and finished at 21:01:01 while `/api/chat` was still running.
- Slowest Git command was `ls-files` at 19,653 ms, termination `output-limit`.
- An earlier poll completed at 20:59:50.029, between turns 3 and 4.
- A later poll completed at 21:01:38.293 in 20,460 ms, after the reply.

The Gateway process logged the Git work on the main thread. Ollama is a separate process. Concurrent host work is verified. Whether that Git polling delayed prompt evaluation is unresolved. Turn 4 reconstructed prompt evaluation was 30.299 s, against 28.452 s on cold turn 3, while actual input also grew. Those observations do not isolate contention.

## Memory flush, skill review, and persistent files

Runtime-verified after the reply, rechecked at 21:03:

| Item | Observation |
| --- | --- |
| Later audited run | none; last audit sequence remains 276 |
| Later Ollama `/api/chat` | none after 21:01:17 |
| Session `memoryFlush` | `{kind: succeeded, compactionCount: 0}` |
| `[memory-flush]` log line for 21:00/21:01 | none |
| Skill experience review | none through 21:03 |
| Persistent file changes | none |
| Transcript after seq 16 | none |

No second flush model call is evidenced after turn 4. The `memoryFlush.kind = succeeded` flag may still be leftover from the turn 1 flush. Snapshot hashes still match. `ollama ps` at 21:03 still showed `qwen3:4b-instruct` loaded.

## Host state

Runtime-verified:

- Turn 4 load reported 7.2 GiB free system memory and 0 B free swap.
- 21:03 inspection: model loaded, 5.3 GB, 100% GPU, context 16384.
- 21:03 swap 4307.38 MB used of 5120 MB.
- Gateway PID 26105 remained the same process.

## Unresolved questions

- Time to first token is unavailable.
- Separate Ollama load, prompt-eval, and eval durations were not stored.
- An Ollama unload line between turn 3 and turn 4 was not logged.
- Admission `pressureSource` was not logged.
- The exact request-boundary branch that skipped compaction on this `compact_only` turn is not named in the Gateway log.
- Whether concurrent Git polling delayed prompt evaluation is unresolved.
- Warm KV reuse remains unmeasured on A-chat, because turns 1 through 4 were all cold.
- Whether a later warm turn would reuse a prefix if runtime context stayed identical is unresolved.
- Later turns may still trigger a skill review after the documented iteration threshold.
- A later A-chat turn 5 may be warm if it arrives before keep-alive expiry. That is unmeasured.

## Next step

A-chat turn 4 is recorded. The remaining scripted Control UI messages are turns 5 and 6 from the assignment pack. The human issues each message personally after the preceding reply completes. Keep later A-chat turns in this same session. Preserve the identical script for Condition B. Do not enable Tool Search, change keep-alive, increase context, modify prompts, install perception, restore CUA tools, grant permissions, or download models. Condition B remains unapproved.
