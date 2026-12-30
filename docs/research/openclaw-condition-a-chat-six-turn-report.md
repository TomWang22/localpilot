# OpenClaw Condition A-chat six-turn report

**Status:** Inspected 2026-12-27 America/New_York after the operator confirmed that Condition A-chat turns 5 and 6 completed in the same isolated session. The six-turn conversational script is complete. Condition A as a whole is not complete. Condition A remains on the current config. Condition B remains unapproved. No config change, runtime patch, Tool Search enablement, keep-alive change, recovered-session reset, desktop-tool restore, permission grant, perception install, model download, context increase, prompt edit, routing change, or extra tool authorization was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**A-chat session:** `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`  
**Turn 5 run:** `3f81fb40-ea3a-4ebf-8d13-8f8a6297559b`  
**Turn 6 run:** `f41e3a88-4866-4151-aff6-8edbfa990ade`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-condition-a-chat-turn-1.md` through `docs/research/openclaw-condition-a-chat-turn-4.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, session entry, prompt report, Ollama serve log, process listing, or hash executed on this Mac.
- **Operator-reported:** Control UI text or tooltip values supplied by the human operator. This inspection did not independently screenshot the tooltip.
- **Source-inspected:** installed runtime source.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

This inspection used the local sqlite transcript, session entry, prompt report, audit log, Gateway log, Ollama serve log, and live runner process listing.

## Isolation

Runtime-verified at 21:08:

| Item | Observed state |
| --- | --- |
| Session | `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510` |
| Display name | `Hey Hows It Going` |
| Transcript | max seq 22; six user messages and six assistant replies |
| Recovered Molty last seq | 115 |
| Clawrence last seq | 79 |
| Config checksum | unchanged |
| `tools.toolSearch` | `false` |
| Model / context | `qwen3:4b-instruct` / 16384 |

No new dashboard session was created for turns 5 or 6.

## Turn 5

Runtime-verified:

| Item | Observed state |
| --- | --- |
| User seq / time | 17 / 21:05:37.345 |
| User text | `What should I ask you next if I want help with files on this computer?` |
| Runtime context seq / chars | 18 / 2095 |
| Assistant seq / time | 19 / 21:05:43.251 |
| Run started / finished | 21:05:37.765 / 21:05:43.333 |
| Admission | 21:05:37.761, `route=compact_only`, estimate 15713, budget 12288 |

Exact stored assistant text, including the two trailing spaces after the first sentence:

```text
Ask me to read a specific file, like "Show me the contents of SOUL.md" or "Read the latest entry in MEMORY.md".  
I’ll fetch and share the text directly from your workspace.
```

The operator-visible text matches this stored reply. No Control UI tooltip was supplied for turn 5.

| Measurement | Exact value |
| --- | ---: |
| Input | 11108 |
| Output | 43 |
| Total | 11151 |
| `generationTokensPerSecond` | 32.52919811555813 |
| `processingMs` | 5192.696042 |
| Live estimate | 15713 |
| `/api/chat` | 5.392850625 s |
| Inbound-to-reply | 5.906 s |

No tool calls. Audit events for this run are only start and finish. `stopReason` is `stop`.

Instruction-following: the user asked what to ask next for help with files on this computer. The reply gives example next questions and says it will fetch text from the workspace. That answers the request. It did not call tools, which matches the chat-script rule against asking the agent to use tools.

## Turn 6

Runtime-verified:

| Item | Observed state |
| --- | --- |
| User seq / time | 20 / 21:05:44.829 |
| User text | `That's all for now. Thanks.` |
| Runtime context seq / chars | 21 / 2095 |
| Assistant seq / time | 22 / 21:05:48.240 |
| Run started / finished | 21:05:45.074 / 21:05:48.295 |
| Session `runtimeMs` | 3221 |
| Admission | 21:05:45.071, `route=compact_only`, estimate 16285, budget 12288 |

Exact stored assistant text:

```text
You're welcome! Let me know if you need help with anything else. 🦞
```

The tooltip obscured part of the final response. The stored text above is the complete reply.

Operator-reported turn 6 tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | December 27, 2026, 9:05 PM EST |
| Worked for | approximately 3 seconds |
| Input | approximately 11.7k tokens |
| Output | 19 tokens |
| Generation | 35.8 tokens/sec |
| Context utilization | 71% |
| Model | `qwen3:4b-instruct` |

| Measurement | Exact value |
| --- | ---: |
| Input | 11685 |
| Output | 19 |
| Total | 11704 |
| `generationTokensPerSecond` | 35.7548403058609 |
| `processingMs` | 3022.953917 |
| Live estimate | 16285 |
| `/api/chat` | 3.131140375 s |
| Inbound-to-reply | 3.411 s |

Reconstructed: `11685 / 16384 = 71.320%`, which rounds to 71%. Inbound-to-reply 3.411 s agrees with the operator-reported approximately 3 seconds at whole-second resolution. Use 11685, not the rounded 11.7k figure.

Turn 5 trajectory `session.started` recorded `toolCount: 20` and `clientToolCount: 0`. Turn 6 trajectory `session.started` recorded the same counts. Turn 6 regenerated `systemPromptReport` at 21:05:45.034. The report lists the same 20 injected tools, `schemaChars` 10107, skills `promptChars` 2120, current-turn prompt 27 chars, runtime context 2095 chars, and system-prompt hash `b21e82bfc71d223559fc5f20b4f9b2f650867a430648086f5c4a7ffbb155dd99`. `tool_search` and CUA tools remained absent. Files schemas remained directly injected. The turn 5 prompt report was overwritten by this later regeneration. Turn 5 `schemaChars` is therefore taken from that later report, while turn 5 tool count is independently stored in the trajectory.

No tool calls. `stopReason` is `stop`.

Instruction-following and closure: the user closed the conversation. The reply is a short thanks and an offer of further help. It called no tools and started no extra work. That is natural conversational closure.

## Capability awareness

Turn 5 recommended `SOUL.md` and `MEMORY.md`. Both files exist in the Molty workspace. The reply also said it would fetch text "directly from your workspace." That workspace boundary is accurate for native `read` / `ls`.

The user asked about files "on this computer." Native workspace reads do not cover arbitrary computer paths. The authorized external surface is the read-only files MCP against `/Users/tom/localpilot-upstream/openclaw-fs-probe`, with five injected tools: `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, and `files__search_files`.

The turn 5 reply omitted that probe-directory surface. It named workspace identity and memory files rather than a representative user document or the probe folder. That is an omission in the suggested next questions. It is not demonstrated inability to select those tools. The turn made no tool call, and the chat script did not ask the agent to use tools. Whether `qwen3:4b-instruct` will actually select the files MCP tools remains unmeasured until A-files.

Turn 2 had already described workspace file reading and had also omitted the probe-directory tools. Turn 5 repeats that narrower workspace framing.

## Six-turn comparison

| Measurement | Turn 1 | Turn 2 | Turn 3 | Turn 4 | Turn 5 | Turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Actual input | 8791 | 9356 | 9990 | 10539 | 11108 | 11685 |
| Actual output | 27 | 92 | 13 | 27 | 43 | 19 |
| Live estimate | 13926 | 13959 | 14594 | 15144 | 15713 | 16285 |
| Estimate / actual | 1.58 | 1.49 | 1.46 | 1.44 | 1.41 | 1.39 |
| Input growth | — | 565 | 634 | 549 | 569 | 577 |
| Estimate growth | — | 33 | 635 | 550 | 569 | 572 |
| Actual share of 16384 | 53.7% | 57.1% | 61.0% | 64.3% | 67.8% | 71.3% |
| Actual headroom to 16384 | 7593 | 7028 | 6394 | 5845 | 5276 | 4699 |
| Actual headroom to 14336 | 5545 | 4980 | 4346 | 3797 | 3228 | 2651 |
| Estimated remaining to 14336 | 410 | 377 | -258 | -808 | -1377 | -1949 |
| Estimated remaining to 16384 | 2458 | 2425 | 1790 | 1240 | 671 | 99 |
| Admission route | `compact_only` | `compact_only` | `compact_only` | `compact_only` | `compact_only` | `compact_only` |
| Compaction rewrite | none | none | none | none | none | none |
| Injected tools / `schemaChars` | 20 / 10107 | 20 / 10107 | 20 / 10107 | 20 / 10107 | 20 / 10107 | 20 / 10107 |
| Runtime context chars | 4232 | 2095 | 2095 | 2095 | 2095 | 2095 |
| Tool calls | none | none | none | none | none | none |
| Model state | cold | cold | cold | cold | warm runner | warm runner |
| Inbound-to-reply | 48.964 s | 32.061 s | 31.526 s | 33.755 s | 5.906 s | 3.411 s |

Instruction-following across the script:

| Turn | Request | Observed result |
| --- | --- | --- |
| 1 | Greeting | Conversational greeting. No tools. |
| 2 | Kinds of work right now | Capability list. Partial overclaims and omissions recorded in the turn 2 note. |
| 3 | Keep short; one kind of work | One sentence naming workspace file reading. |
| 4 | Keep that answer to two sentences | Two sentences restating the turn 3 capability. |
| 5 | What to ask next for files on this computer | Suggested workspace-file questions. Omitted the authorized probe-directory tools. |
| 6 | That's all for now | Short thanks. No tools. |

Actual input stayed below 14336 and 16384 on every turn. Live estimates exceeded 14336 from turn 3 onward. Turn 6 estimate 16285 came within 99 tokens of the 16384 window. History was retained through seq 22. No auto-compaction start, complete, or failed line was logged for any A-chat turn. Session `memoryFlush.compactionCount` remains 0.

## Latency improvement on turns 5 and 6

Turn 6 completed in about 3 seconds with a larger reported input than earlier turns. The measured explanation is a warm runner and much shorter prompt evaluation. Prefix reuse is not proven.

### Runner identity and residency

Runtime-verified:

- Turn 4 started runner PID 6108 on port 58320 at 21:00:44.626. Runner start completed in 2.01 s at 21:00:46.641.
- After the turn 4 `/api/chat` at 21:01:17, the serve log contains no later `starting runner`, `loading model`, or KV-allocation line before or during turns 5 and 6.
- Turn 5 `/api/chat` completed at 21:05:43 in 5.392850625 s.
- Turn 6 `/api/chat` completed at 21:05:48 in 3.131140375 s.
- At 21:08, PID 6108 was still running and still listening on `127.0.0.1:58320`. Process start time remains 21:00:44.
- Idle time from turn 4 reply 21:01:17.725 to turn 5 inbound 21:05:37.345 is 259.620 s, inside the 5 minute keep-alive.
- Turn 6 inbound followed turn 5 reply by 1.578 s.

Turns 5 and 6 reused the turn 4 runner. That is identity and residency evidence. It is not by itself KV-cache reuse evidence.

No unload line was logged between turn 4 and turn 5. The absence of a new runner start, the surviving PID and port, and the keep-alive window are the residency evidence.

### KV cache allocation

Runtime-verified: the last KV allocation line is the turn 4 load at 21:00:45.387, `kv cache` 2.2 GiB, `KvSize:16384`. No later allocation or resize was logged. The allocated cache size did not change. Whether the stored prefix inside that cache was reused is a separate question.

### Prompt-prefix reuse

Unavailable as a direct measurement.

Runtime-verified on turns 5 and 6:

- Transcript `cacheRead` 0, `cacheWrite` 0
- `cacheTelemetry.state` = `unavailable`
- Session `cacheUnmeasuredInput` after turn 6 = 11685

Source-inspected Ollama usage mapping in `dist/stream.runtime-By8u-4s1.mjs`:

- `promptTokens` / logical prompt count comes from Ollama `prompt_eval_count`
- `cacheRead` comes from `prompt_eval_cached_count`
- stored `usage.input` is `prompt_eval_count - cached_count` when cached count is present
- if `prompt_eval_cached_count` is absent, cache telemetry is `unavailable` and `input` equals `prompt_eval_count`

Turns 5 and 6 stored `cacheTelemetry: unavailable` and `cacheRead: 0`. Therefore the reported input counts 11108 and 11685 are total logical prompt tokens as OpenClaw recorded `prompt_eval_count`. They are not a newly-evaluated remainder after subtracting a measured cache hit.

Ollama `prompt_eval_cached_count`, `prompt_eval_duration`, and `eval_duration` were not stored separately. `processingMs` stores only the sum of prompt evaluation and generation. Prefix reuse remains unresolved.

### Prompt evaluation and generation

Reconstructed from stored `processingMs` and `generationTokensPerSecond`:

| Component | Turn 4 cold | Turn 5 | Turn 6 |
| --- | ---: | ---: | ---: |
| Runner start | 2.01 s, inside call | none logged | none logged |
| `/api/chat` wall | 33.226 s | 5.393 s | 3.131 s |
| `processingMs` | 31.043 s | 5.193 s | 3.023 s |
| Generation | 0.744 s | 1.322 s | 0.531 s |
| Prompt evaluation | 30.299 s | 3.871 s | 2.492 s |
| `/api/chat` minus `processingMs` | 2.183 s | 0.200 s | 0.108 s |

Turn 4's extra `/api/chat` time includes the cold load. Turns 5 and 6 have no comparable load gap. Reconstructed prompt evaluation fell from about 30 s on cold turn 4 to about 3.9 s and 2.5 s, while reported input rose. That timing pattern is consistent with a warm runner and possibly with prefix reuse. It is not telemetry of cached-token counts.

Time to first token remains unavailable.

### Runtime-context placement and content

Runtime-verified: turns 2 through 6 stored identical runtime-context text, 2095 characters, as `openclaw.runtime-context` custom messages immediately after each user message. Turns 5 and 6 continued that placement: user seq 17 then context seq 18; user seq 20 then context seq 21.

The only details difference across those snapshots is `beforeUserIdempotencyKey`, which tracks the current run. Runtime-context content remained stable. Whether that stability enabled prefix reuse is unresolved, because cache telemetry was unavailable.

### Concurrent Git polling

Git polling continued. It did not disappear on the fast turns.

Runtime-verified:

- A poll completed at 21:05:15.552 in 20,831 ms, before turn 5.
- The next poll completed at 21:05:56.105 in 20,715 ms. Reconstructed start is about 21:05:35.390, before turn 5 inbound. That poll therefore overlapped both turn 5 and turn 6.
- Two additional `sessions.diff` requests completed at the same 21:05:56 instant, in 12,731 ms and 7,754 ms.
- Turns 1 through 4 also overlapped ~20 s Git polls. The difference on turns 5 and 6 is the short model-call duration, not the absence of Git polling.

Whether Git polling delayed turns 5 or 6 is unresolved. The large latency drop versus turns 1 through 4 occurred while Git polling was still present.

## Context admission on turns 5 and 6

Turn 5 runtime-verified admission: estimate 15713, `route=compact_only`, budget 12288. 15713 is above 14336 and below 16384, with 671 estimated tokens remaining to the window.

Turn 6 runtime-verified admission: estimate 16285, `route=compact_only`, `shouldCompact: true`, `remainingPromptBudgetTokens: 0`, `overflowTokens: 3997`, `messageCount: 15`, `unwindowedMessageCount: 15`, `source: pre-prompt-estimate`.

Turn 6 approached the estimated 16384 request boundary and did not exceed it: `16285 < 16384`, remaining 99 estimated tokens. Actual input was 11685. Compaction did not run. Transcript max seq is 22. History was retained.

The live admission lines still did not log `pressureSource`. Session status source remains the wrapper value `pre-prompt-estimate`. Turn 5 stored provider usage was available: `promptTokens` 11108, `totalTokens` 11151. Whether turn 6 admission incorporated that provider measurement is not directly logged. This inspection does not fill that gap from turns 3 or 4.

Source-inspected request-boundary refusal still compares the estimate with `contextWindow` 16384. Turn 6 estimate fit that window. Why `compact_only` still sent without rewriting history remains incompletely named in the Gateway log. What is verified is that compaction did not run and both provider calls succeeded.

## Persistent state

Runtime-verified after the replies, rechecked at 21:08, more than 30 s after turn 6:

| Item | Observation |
| --- | --- |
| Later audited run | none; last audit sequence remains 280 |
| Later Ollama `/api/chat` | none after 21:05:48 |
| Session `memoryFlush` | `{kind: succeeded, compactionCount: 0}` |
| `[memory-flush]` log line for 21:05 | none |
| Skill experience review | none through 21:08 |
| Transcript after seq 22 | none |
| Snapshot hashes | all eight still match |
| Live workshop skills | `invoice-processing` only |

No newly generated skill, memory, or transcript evidence appeared after turn 6. Snapshot restore is not required before A-files. Restore remains required before A-teach if a later session changes those files.

## Host state

Runtime-verified:

- 21:08: model loaded, 5.3 GB, 100% GPU, context 16384, runner PID 6108 still on port 58320.
- 21:08 swap 4449.69 MB used of 5120 MB.
- Gateway PID 26105 unchanged.

## Unresolved questions

- Time to first token is unavailable.
- Ollama `prompt_eval_cached_count`, `prompt_eval_duration`, and `eval_duration` were not stored.
- Prefix reuse on turns 5 and 6 is unresolved.
- Admission `pressureSource` was not logged on turns 5 or 6.
- The exact request-boundary branch that skipped compaction is not named in the Gateway log.
- Whether concurrent Git polling delayed turns 5 or 6 is unresolved.
- Whether A-files will select the five files MCP tools is unmeasured.

## Next assignment

A-chat is complete. A-files later failed and is recorded in `docs/research/openclaw-condition-a-files.md`. A-teach is recorded in `docs/research/openclaw-condition-a-teach.md`. A-recall failed and is recorded in `docs/research/openclaw-condition-a-recall.md`. Condition A findings are consolidated in `docs/research/openclaw-condition-a-consolidated-report.md`. Condition A is accepted as recorded. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`. Phase 3 session-memory exclusion is in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. The original A-chat assignment text stays unchanged. Do not enable Tool Search, change keep-alive, increase context, modify prompts, install perception, restore CUA tools, or begin Condition B.
