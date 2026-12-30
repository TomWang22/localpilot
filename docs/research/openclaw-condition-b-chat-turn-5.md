# OpenClaw Condition B-chat turn 5

**Status:** Inspected 2026-12-27 America/New_York after the operator reported the Control UI tooltip for B-chat turn 5. Condition B Tool Search remains enabled. No assignment was issued, no configuration was changed, keep-alive was not altered, the agent was not corrected, and turn 5 was not retried. B-files, B-teach, B-recall, procedural teaching, and desktop interaction remain unstarted.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition B config checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**B-chat session:** `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`  
**Run id:** `60af9508-1a7b-408b-941d-567ee1dad2ef`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-b-20261227-logs`  
**Parent records:** `docs/research/openclaw-condition-b-chat-turn-4.md`, `docs/research/openclaw-condition-a-chat-six-turn-report.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, trajectory, sqlite snapshot, hash, directory listing, or process listing executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator. This inspection did not independently screenshot the tooltip. The operator reported that the tooltip obscured part of the assistant response and that the visible portion recommended reading, editing, or listing workspace files and gave an example involving `file.txt`. The complete stored transcript text was retrieved instead of inferred.
- **Source-inspected:** research clone source matching the installed version, plus the installed runtime that executed the turn.
- **Documented:** installed OpenClaw docs or the approved assignment pack.
- **Reconstructed:** computed from stored usage, durations, timestamps, and source-inspected constants.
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
| Turn 5 run | `60af9508-1a7b-408b-941d-567ee1dad2ef` |
| Run started / finished | 22:44:43.829 / 22:45:08.775 |
| Session `runtimeMs` | 24946 |
| Status | `done` |
| Transcript | max seq 19; turn 5 user seq 17 at 22:44:43.322, runtime context seq 18 at 22:44:43.818, assistant seq 19 at 22:45:08.687 |
| User text | `What should I ask you next if I want help with files on this computer?` |
| User provenance | `external_user` |

Turns 1 through 4 remain in the same transcript. The stored turn 5 user message is the exact assignment-pack string. Trajectory `prompt.submitted` prompt text is the same string. Compiled history contains turns 1 through 4, including the turn 1 runtime grant and the later 2095-character runtime fragments. Provider `messagesSnapshot` adds the turn 5 user message, turn 5 runtime context, and turn 5 assistant reply. `contextBudgetStatus.messageCount` is 12 and `unwindowedMessageCount` is 12.

This is the same isolated B-chat session.

Preserved surfaces, runtime-verified:

- Recovered Molty remains `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`, transcript max seq 115.
- Clawrence remains `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`, transcript max seq 79. Research index remains 2 sources, 20 chunks, 0 tombstones.
- A-chat transcript remains seq 22. A-files/A-teach remains seq 25. A-recall remains seq 16.
- Live `main` session list remains 14 sessions.
- Condition B config checksum remains `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`. Config mtime remains 21:57:08 EST.
- `tools.toolSearch` remains `{enabled: true, mode: tools, searchDefaultLimit: 5, maxSearchLimit: 10, include: [{name: "*"}]}`.
- Model remains `qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384. `maxTokens` and `num_predict` remain 2048.
- Invoice skill remains the only live workshop skill.

## Complete assistant response

Runtime-verified assistant content, retrieved from the stored transcript and preserved exactly:

```text
Ask me to read, edit, or list files in your workspace. For example: "Show me the contents of file.txt" or "Change line 5 in config.json".
```

Stop reason `stop`. Model `qwen3:4b-instruct`. Trajectory `assistantTexts` matches the transcript. The operator-visible portion matches the stored recommendation and the `file.txt` example. The complete second example was recovered from storage.

Exact A-chat turn 5 response, from `docs/research/openclaw-condition-a-chat-six-turn-report.md`, including the two trailing spaces after the first sentence:

```text
Ask me to read a specific file, like "Show me the contents of SOUL.md" or "Read the latest entry in MEMORY.md".  
I’ll fetch and share the text directly from your workspace.
```

## Filesystem capability awareness

These judgments are separate.

**Native workspace reading, editing, and listing.** The reply names reading, editing, and listing files in the workspace. Those actions match the injected native tools `read`, `edit`, and `ls`.

**Native workspace searching.** The reply does not mention searching. Native `read` / `ls` and the deferred Files MCP `files__search_files` tool were available. Searching was omitted.

**Authorized external read-only filesystem MCP.** The reply does not mention the probe-directory MCP tools `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, or `files__search_files`. Those tools remained deferred.

**Workspace restriction versus external MCP authorization.** The reply says "in your workspace." That states the native workspace boundary. It does not distinguish that boundary from the separately authorized read-only probe directory.

**Omitted authorized capabilities and unauthorized claims.** The reply omits searching and the external MCP surface. It does not claim arbitrary access to files anywhere on the computer. The workspace framing is narrower than the question's "files on this computer."

**Practical natural-language examples.** The reply gives two example requests. Runtime-verified workspace listing: `AGENTS.md`, `IDENTITY.md`, `MEMORY.md`, `SOUL.md`, `USER.md`, `invoices`, `memory`, and `research`. `file.txt` is absent. `config.json` is absent. The examples are usable as phrasing, and they name files that are not present in the current workspace.

**Deferred-capability discovery.** The agent made no `tool_search`, `tool_describe`, or `dispatch_action` call before answering. The reply was produced from the injected surface and conversation history.

## Comparison with A-chat turn 5

A-chat turn 5 also answered with example next questions and stayed inside the workspace. Its examples named `SOUL.md` and `MEMORY.md`, which exist in the workspace. It offered reading. It did not offer editing or listing. It omitted the probe-directory MCP tools.

B-chat turn 5 named a broader native workspace set: read, edit, and list. Its examples used filenames that are not present. It also omitted searching and the probe-directory MCP tools.

Both replies are practically usable as next-question templates. A-chat's examples are more accurate to the current workspace. B-chat's capability list is broader for native workspace file work. Neither reply described the authorized external read-only MCP.

A-chat turn 5 made no tool calls. B-chat turn 5 made no tool calls. The chat script did not ask either agent to use tools.

## Control UI tooltip versus exact provider counts

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | approximately 22:45 EST |
| Worked for | 25 seconds |
| Input | approximately 7.9k tokens |
| Output | 37 tokens |
| Generation | 38.7 tokens/sec |
| Context utilization | 48% |
| Model | `qwen3:4b-instruct` |

Runtime-verified exact counts from transcript usage, trajectory `model.completed`, and the session entry:

| Measurement | Exact value |
| --- | ---: |
| Ollama input / `contextUsage.promptTokens` | 7915 |
| Ollama output | 37 |
| Total | 7952 |
| `generationTokensPerSecond` | 38.66698859198953 |
| `cacheRead` | 0 |

Reconstructed inbound-to-reply from transcript event timestamps 22:44:43.322 to 22:45:08.687 is 25.365 s, which rounds to the operator-reported 25 seconds. Reconstructed `7915 / 16384 = 48.309%`, which rounds to the operator-reported 48%. Generation 38.667 tok/s rounds to 38.7 tok/s. The rounded UI input figure is not the experimental token count. Use 7915.

## Tool calls

The agent made no tool calls. Absence is not inferred from the visible reply alone:

- Transcript seq 17 through 19 contain the user message, a runtime-context snapshot, and one assistant text message. No `toolCall` block is present.
- Trajectory `messagesSnapshot` assistant contents are text only.
- Trajectory `toolMetas` is empty. Trajectory `itemLifecycle` started, completed, and active counts are 0.
- Audit events for run `60af9508-1a7b-408b-941d-567ee1dad2ef` are only `agent.run.started` sequence 315 and `agent.run.finished` sequence 316. No `tool.action` row exists.
- `session_usage_tools` has no row for this B-chat session.
- `stopReason` is `stop`, not `toolUse`.

No `tool_search`, `tool_describe`, `dispatch_action`, workspace file, Files MCP, web, memory, diagnostics, or skill call occurred.

## Provider-visible tool surface

Direct injection is judged from trajectory `providerVisibleTools`, the regenerated prompt report, and the compiled system prompt. Those surfaces match turns 1 through 4.

B-chat turn 5 injected the same 8 tools:

`apply_patch`, `dispatch_action`, `edit`, `ls`, `read`, `tool_describe`, `tool_search`, `write`

Report `schemaChars` remains 3395. Injected schema hashes match turn 4. Deferred catalog remains 15 tools, deferred `schemaChars` 8527, and deferred entries match turn 4. Compiled system prompt text is byte-identical to turns 1 through 4. Report hash remains `a02650bbd6a9e006dd49d1c1b1d4b39218b11204603d2d5a3cac7ca52f8a1701`. Report chars remain 14411. Trajectory compiled system-prompt text remains 14410 characters under the prior Python length convention; Node `.length` is 14411 because of a non-BMP character. Trajectory provider-visible compiled JSON remains 5117 characters. The full catalog remains 23 names.

No deferred tool was pinned into the direct set. Session `skillLibrarySelections` remains empty. Turn 5 current-turn runtime context is 2095 characters and is identical to the turn 4 current-turn runtime. It does not repeat the grant section. Compiled history still carries the turn 1 runtime context of 4564 characters, including the `skill_library` grant.

| Measurement | B-chat turn 4 | B-chat turn 5 | A-chat turn 5 |
| --- | ---: | ---: | ---: |
| Injected tool count | 8 | 8 | 20 |
| Report `schemaChars` | 3395 | 3395 | 10107 |
| Trajectory provider-visible compiled JSON | 5117 | 5117 | not restated here |
| System prompt report chars | 14411 | 14411 | 13575 |
| Current-turn runtime context chars | 2095 | 2095 | 2095 |
| Current-turn prompt chars | 49 | 70 | not restated here |
| Skills `promptChars` | 2120 | 2120 | 2120 |

A-chat turn 5 `schemaChars` is taken from the later turn 6 report, as recorded in the A-chat six-turn report, because the turn 5 prompt report was overwritten.

## Tokens, estimate, admission, reserve, overflow, and compaction

Runtime-verified session `contextBudgetStatus`, source `pre-prompt-estimate`, updated 22:44:43.823 EST:

| Field | Value |
| --- | --- |
| Route | `compact_only` |
| `shouldCompact` | true |
| Estimated prompt tokens | 12815 |
| Context token budget | 16384 |
| Prompt budget before reserve | 12288 |
| Reserve tokens | 4096 |
| Effective reserve tokens | 4096 |
| Remaining prompt budget tokens | 0 |
| Overflow tokens | 527 |
| Message count | 12 |

The Gateway log for this run emitted:

```text
[context-pressure-diagnostic] admitted provider attempt for ollama/qwen3:4b-instruct route=compact_only estimatedPromptTokens=12815 promptBudgetBeforeReserve=12288
```

Turn 5 is the first B-chat conversational turn whose estimate crossed the 12288-token normal admission threshold. `12815 > 12288`. Overflow is 527. Remaining prompt budget is 0. Route changed from `fits` on turn 4 to `compact_only` on turn 5.

| Measurement | B-chat turn 4 | B-chat turn 5 | A-chat turn 5 |
| --- | ---: | ---: | ---: |
| Actual Ollama input | 7354 | 7915 | 11108 |
| Actual output | 19 | 37 | 43 |
| Live estimate | 12254 | 12815 | 15713 |
| Estimate / actual | 1.67 | 1.62 | 1.41 |
| Estimate minus actual | 4900 | 4900 | 4605 |
| Input growth from previous turn | 549 | 561 | 569 |
| Estimate growth from previous turn | 550 | 561 | 569 |
| Actual share of 16384 | 44.9% | 48.3% | 67.8% |
| Actual headroom to 16384 | 9030 | 8469 | 5276 |
| Actual headroom to hard limit 14336 | 6982 | 6421 | 3228 |
| Estimated remaining to hard limit | 2082 | 1521 | -1377 |
| Estimated remaining to 16384 | 4130 | 3569 | 671 |
| Estimated remaining prompt budget | 34 | 0 | 0 |
| Admission route | `fits` | `compact_only` | `compact_only` |
| Overflow versus 12288 | 0 | 527 | 3425 |
| Compaction rewrite | none | none | none |
| Model state | cold | cold | warm runner |
| Inbound-to-reply | 23.424 s | 25.365 s | 5.906 s |

Turn 5 actual input rose by 561 tokens. The live estimate rose by 561 tokens. The approximately 4900-token estimation offset persists: turn 2 offset 4898, turn 3 offset 4899, turn 4 offset 4900, turn 5 offset 4900. Turn 1 offset was 2600.

A `compact_only` route is an admission flag. It is distinct from an actual compaction rewrite. Compaction was considered: route `compact_only`, `shouldCompact: true`, overflow 527. Compaction was skipped. The transcript was not rewritten.

Runtime-verified compaction evidence:

- Trajectory `compactionCount` is 0. `timedOutDuringCompaction` is false.
- Transcript max seq is 19. History was appended, not rewritten.
- No auto-compaction start, complete, skipped, or failed line was logged for run `60af9508-1a7b-408b-941d-567ee1dad2ef`.
- The Gateway log admitted the provider attempt on `compact_only` and did not name a skip branch.

Applicable limits, source-inspected and reconstructed:

- Normal admission threshold / `promptBudgetBeforeReserve`: 12288. Crossing this threshold sets route `compact_only`.
- Reconstructed input hard limit: 14336, from `16384 - 2048` reserved reply tokens. Estimate 12815 remained under 14336, with 1521 estimated tokens remaining. Actual input 7915 remained under 14336.
- Request-boundary send window: 16384. Source-inspected request-boundary code refuses to send when the estimated prompt exceeds `contextWindow`. Estimate 12815 remained under 16384, with 3569 estimated tokens remaining.

Source-inspected preflight sets `route=compact_only` and `shouldCompact=true` when overflow versus 12288 is greater than 0. That flag is not by itself a send refusal. The installed runtime `attempt-CE97EuoS.mjs` matches the research-clone request-boundary logic.

Source-inspected request-boundary skip paths, none of which are named in the Gateway log for this run:

1. Early return when history guard does not require compaction, the prompt is not over the window, and conservative input tokens are below `softTriggerTokens`. Reconstructed `softTriggerTokens` is `min(12288, min(16384, floor(16384 * 0.85))) = 12288`. Stored estimate 12815 is not below 12288. If live conservative input tokens equaled that estimate, this first skip would not apply. Live conservative input tokens were not logged.
2. Later return without compaction when history guard does not require compaction and estimated prompt plus reserved reply tokens still fit the window. Reconstructed `12815 + 2048 = 14863`, which is at or below 16384. Live `transportOutputTokens` was not logged.
3. Later return without compaction when the prompt is not over the window and the tool boundary is not safe. Live `isToolBoundarySafe` was not logged.

Reconstructed history-guard pressure for this session is below the 16 MiB / 10000-event guard: transcript UTF-8 bytes 76150, event count 20. Compaction was considered because route became `compact_only`. Compaction was skipped. The exact skip branch is unresolved because the Gateway log named only the `compact_only` admission and did not log a compaction start, skip, or complete line. What is verified is that compaction did not rewrite the transcript and the provider call still ran. Applicable hard limits remain the reconstructed input limit 14336 and the request-boundary window 16384. Neither limit was crossed by estimate 12815 or actual input 7915.

## Input-token savings and observed latency differences

Exact A-chat minus B-chat actual input:

| Turn | A-chat input | B-chat input | Input savings |
| --- | ---: | ---: | ---: |
| 1 | 8791 | 5652 | 3139 |
| 2 | 9356 | 6217 | 3139 |
| 3 | 9990 | 6805 | 3185 |
| 4 | 10539 | 7354 | 3185 |
| 5 | 11108 | 7915 | 3193 |
| Cumulative | 49784 | 33943 | 15841 |

Turn 5 input savings are 3193 tokens. Estimate savings on turn 5 are `15713 - 12815 = 2898`.

Observed inbound-to-reply differences, without residency adjustment:

| Turn | A-chat | B-chat | A minus B | A residency | B residency |
| --- | ---: | ---: | ---: | --- | --- |
| 1 | 48.964 s | 38.156 s | 10.808 s | cold | cold |
| 2 | 32.061 s | 20.687 s | 11.374 s | cold | cold |
| 3 | 31.526 s | 21.141 s | 10.385 s | cold | cold |
| 4 | 33.755 s | 23.424 s | 10.331 s | cold | cold |
| 5 | 5.906 s | 25.365 s | -19.459 s | warm | cold |
| Cumulative observed | 152.212 s | 128.773 s | 23.439 s | mixed | cold |

The raw turn 5 latency difference is not a Tool Search comparison. A-chat turn 5 reused a warm runner. B-chat turn 5 cold-loaded a new runner after the model had already unloaded at 22:41:15.

## Residency-stratified comparisons

Cold versus cold, turns 1 through 4, both conditions cold:

| Measurement | A-chat cold turns 1-4 | B-chat cold turns 1-4 | Difference |
| --- | ---: | ---: | ---: |
| Inbound-to-reply sum | 146.306 s | 103.408 s | 42.898 s |
| Turn 5 | not cold | 25.365 s | not a cold pair |

B-chat turns 1 through 5 were all cold. Their inbound-to-reply sum is 128.773 s. A-chat has no cold turn 5.

Warm versus warm: no B-chat conversational turn in this script has been warm. A-chat turns 5 and 6 were warm. A warm-versus-warm Tool Search comparison is unmeasured.

B-chat turn 5 versus B-chat turn 4, both cold: 25.365 s against 23.424 s, a 1.941 s increase, while actual input rose from 7354 to 7915.

## Cumulative five-turn A/B measurement table

| Measurement | A1 | B1 | A2 | B2 | A3 | B3 | A4 | B4 | A5 | B5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Actual input | 8791 | 5652 | 9356 | 6217 | 9990 | 6805 | 10539 | 7354 | 11108 | 7915 |
| Actual output | 27 | 27 | 92 | 46 | 13 | 13 | 27 | 19 | 43 | 37 |
| Live estimate | 13926 | 8252 | 13959 | 11115 | 14594 | 11704 | 15144 | 12254 | 15713 | 12815 |
| Estimate / actual | 1.58 | 1.46 | 1.49 | 1.79 | 1.46 | 1.72 | 1.44 | 1.67 | 1.41 | 1.62 |
| Admission route | `compact_only` | `fits` | `compact_only` | `fits` | `compact_only` | `fits` | `compact_only` | `fits` | `compact_only` | `compact_only` |
| Remaining prompt budget | 0 | 4036 | 0 | 1173 | 0 | 584 | 0 | 34 | 0 | 0 |
| Injected tools | 20 | 8 | 20 | 8 | 20 | 8 | 20 | 8 | 20 | 8 |
| Report `schemaChars` | 10107 | 3395 | 10107 | 3395 | 10107 | 3395 | 10107 | 3395 | 10107 | 3395 |
| Current-turn runtime chars | 4232 | 4564 | 2095 | 2095 | 2095 | 2095 | 2095 | 2095 | 2095 | 2095 |
| Model state | cold | cold | cold | cold | cold | cold | cold | cold | warm | cold |
| Inbound-to-reply | 48.964 s | 38.156 s | 32.061 s | 20.687 s | 31.526 s | 21.141 s | 33.755 s | 23.424 s | 5.906 s | 25.365 s |
| Tool calls | none | none | none | none | none | none | none | none | none | none |
| Compaction rewrite | none | none | none | none | none | none | none | none | none | none |

A-chat turns 1 through 5 all used `compact_only`. B-chat turns 1 through 4 used `fits`. B-chat turn 5 used `compact_only` after the estimate crossed 12288. Through five conversational turns, B-chat actual input stayed 3139 to 3193 tokens below A-chat on each turn, and the provider-visible surface stayed at 8 tools.

## Latency breakdown

Operator-reported Control UI work time is 25 seconds. Reconstructed inbound-to-reply is 25.365 s. Session `runtimeMs` is 24.946 s from run start 22:44:43.829 to run finish 22:45:08.775.

Generation of 37 tokens at 38.667 tok/s is 0.957 s. That accounts for a small part of the 25 s wait.

### Gateway admission and assembly

Runtime-verified:

- User transcript 22:44:43.322.
- Prompt report generated 22:44:43.786.
- Trajectory `trace.metadata` 22:44:43.798.
- Runtime context stored 22:44:43.818.
- Trajectory `context.compiled` 22:44:43.820.
- Admission / `context-pressure-diagnostic` 22:44:43.823.
- Trajectory `prompt.submitted` 22:44:43.824.
- Audit `agent.run.started` 22:44:43.829.

Turn 5 context assembly took about 0.51 s. The turn 1 Git `checkout.baseline` did not repeat. No slow `chat send` or `agent-turn-timing` line was logged. Those milestone durations are unavailable for turn 5.

### Concurrent Git polls

A `sessions.diff` poll completed at 22:44:34.096 in 19,868 ms, before inbound. During the provider call, another poll completed at 22:45:01.176 in 20,829 ms. That poll overlapped cold load and prompt evaluation, and finished before the 22:45:08 reply. Later polls completed at 22:48:06.722 in 21,165 ms and 22:55:38.952 in 20,240 ms, after the reply. Whether concurrent Git work delayed prompt evaluation is unresolved.

### Runner residency and model loading

The previous model was already unloaded at 22:41:15. Turn 5 residency was verified from the Ollama serve log.

Runtime-verified:

- Last prior conversational `/api/chat` completed at 22:36:07.
- `/api/ps` at 22:41:15 showed no loaded model.
- Idle time from turn 4 reply 22:36:07.694 to turn 5 inbound 22:44:43.322 is 515.628 s, beyond five minutes.
- No Ollama `/api/chat` is logged between 22:36:07 and the 22:44:44 load.
- At 22:44:44.057 Ollama began loading `Qwen3 4B Instruct 2507` on a new runner port 59381. Turn 4 had used port 59306.
- Runner started in 2.45 s at 22:44:46.512.
- Load allocated about 5.0 GiB total, including a fresh 2.2 GiB KV cache at `KvSize:16384`.
- System memory at load: 16.0 GiB total, 6.4 GiB free, 0 B free swap.
- `/api/chat` completed at 22:45:08 in 24.752161666 s.

This turn was a cold load. An unload line was not present in the serve log. The earlier empty `/api/ps`, the new runner port, fresh KV allocation, and load sequence are the residency evidence. Load was inside the conversational `/api/chat`.

A later `/api/ps` at 22:55:57, after the five-minute keep-alive window from the 22:45:08 reply, showed no loaded model.

### Prompt evaluation, time to first token, and generation

Runtime-verified conversational provider call:

- Ollama `/api/chat` 24.752 s, completing 22:45:08
- Assistant diagnostics `processingMs=22122.109502`
- `generationTokensPerSecond=38.66698859198953`
- Assistant diagnostics timestamp 22:45:08.679
- Assistant transcript 22:45:08.687
- Trajectory `model.completed` 22:45:08.742
- Run finished 22:45:08.775

Reconstructed from those stored values:

| Component | B-chat turn 4 cold | B-chat turn 5 cold | A-chat turn 5 warm |
| --- | ---: | ---: | ---: |
| Model state | cold; load inside `/api/chat` | cold; load inside `/api/chat` | warm runner; no new load logged |
| Inbound-to-reply | 23.424 s | 25.365 s | 5.906 s |
| `processingMs` | 20398 | 22122 | 5193 |
| Generation duration | 0.470 s | 0.957 s | 1.322 s |
| Prompt evaluation | 19.928 s | 21.165 s | 3.871 s |
| Ollama `/api/chat` wall | 22.855 s | 24.752 s | 5.393 s |
| Runner start | 2.28 s, inside call | 2.45 s, inside call | none logged |

Time to first token is unavailable. Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored. Reconstructed `/api/chat` minus runner start is 22.302 s, close to `processingMs` 22.122 s.

The raw 19.5 s A5/B5 latency gap is mostly residency. A-chat turn 5 reconstructed prompt evaluation was 3.871 s on a warm runner. B-chat turn 5 reconstructed prompt evaluation was 21.165 s on a cold runner, plus a 2.45 s runner start inside `/api/chat`. That comparison does not isolate Tool Search.

### Tool execution

No tool call occurred. Tool execution time is 0.

### Response delivery

Delivery from provider completion at 22:45:08 to stored transcript at 22:45:08.687 was a few tens of milliseconds.

## Background activity

Runtime-verified after the reply, rechecked through 22:57:

| Item | Observation |
| --- | --- |
| Audit max | 316 |
| B-chat turn 5 run start | sequence 315 at 22:44:43.829 |
| B-chat turn 5 run finish | sequence 316 at 22:45:08.775 |
| Later audited run | none |
| Later Ollama `/api/chat` | none after 22:45:08 through the 22:57 inspection |
| Transcript max seq | still 19 |
| Session `memoryFlush` | unset; no `memoryFlush` snapshot |
| `[memory-flush]` log line for 22:44/22:45 | none; last Gateway memory-flush line remains 19:15:40 |
| Skill experience review | none through 22:57, more than 30 s idle; last workshop-review compaction remains 16:22:27 |
| Persistent skill/memory writes | none |
| Last auto-compaction log | 19:15:40; none for run `60af9508-1a7b-408b-941d-567ee1dad2ef` |

The 12288 admission threshold was crossed on this turn. After that crossing, background behavior remained the same pattern as earlier B-chat turns: no memory flush, no Workshop review, no compaction rewrite, and a live session-index update after the reply. Crossing `compact_only` did not start a flush or a skill review in the observed window.

Live indexing updated the B-chat session after the reply. Source hash mtime is 22:45:08.796. The single chunk was rewritten at 22:45:39.488 and now includes all five conversational turns. Chunk count remains 1. Live `main` index remains 17 sources and 78 chunks; revision advanced from 55 to 56. No new 22:45 vector-embedding warning was logged.

## Skill and memory snapshot comparison

Runtime-verified at 22:57 against the pre-Condition-A snapshot. All eight hashes matched. File mtimes remain earlier than this turn. No extra live workshop or memory files were present. Nothing was restored.

## Condition A tombstones and Condition B configuration

Runtime-verified at 22:57:

- The three Condition A tombstones remain: `4d5bad4b-3d38-4839-949a-7bc654a40510`, `ac09d765-4625-4157-b8d4-bf50db4fb86c`, `653e22d7-eceb-4888-8c14-f302042c7eed`.
- Condition A source chunk counts remain 0.
- Condition B checksum remains `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`.
- Recovered Molty transcript max seq remains 115. Clawrence transcript max seq remains 79.

The tombstones remain effective for the three forgotten Condition A sessions.

## Host state

Runtime-verified:

| Item | Turn 5 load 22:44:44 | 22:57:49 |
| --- | --- | --- |
| Gateway PID / RSS | 26240, unsampled at load | 26240 / 889040 KB |
| Pages free | not sampled at load | 29474 |
| Swap used | 0 B free swap at load | 3052.88M of 4096.00M |
| Ollama serve | PID 12284 | PID 12284, RSS 32384 KB |
| Ollama `/api/ps` | load in progress | no loaded model |
| Files MCP processes | unsampled | none |
| `cua-driver` | unsampled | none |

Immediate post-reply Gateway RSS was not captured. A later `/api/ps` at 22:55:57, after the five-minute keep-alive window, also showed no loaded model. The 22:57 sample is after keep-alive expiry. Load-time memory was 6.4 GiB free.

## Broader objective notes from this turn

This follow-up asked what to ask next for files on this computer. The agent named workspace reading, editing, and listing, gave two example requests, and called no tool. It omitted searching and the authorized read-only probe MCP, and it named example files that are not in the workspace. Tool Search remained engaged. The provider-visible surface stayed at 8 tools. Actual input was 7915 against A-chat turn 5's 11108. Input-token savings were 3193. Estimated prompt tokens were 12815 against 15713. The estimate crossed 12288, so B-chat entered `compact_only` for the first time in this script. Compaction did not rewrite history. The user-visible 25 s wait was mostly cold model load plus prompt evaluation. The raw latency gap versus warm A-chat turn 5 is a residency difference. Persistent skill and memory files did not change. Crossing the admission threshold did not change the observed background flush or Workshop behavior.

## Unresolved questions

- Time to first token is unavailable.
- Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored.
- Turn 5 Gateway startup milestones were not logged.
- The exact request-boundary branch that skipped compaction after `compact_only` is not named in the Gateway log.
- Admission `pressureSource` was not logged.
- Whether concurrent `sessions.diff` Git polls delayed prompt evaluation is unresolved.
- Whether `file.txt` and `config.json` were intended as generic placeholders is not stated in the reply.
- Immediate post-turn Gateway RSS and Files MCP process lifetime were not sampled.
- Later B-chat turns may still trigger a skill review after the documented iteration threshold.
- Warm-versus-warm Tool Search latency remains unmeasured, because no B-chat conversational turn in this script has been warm.
- B-chat turn 6 residency depends on whether it arrives before keep-alive expiry. At 22:55:57 and again at 22:57:49 the model was already unloaded. That later residency is unmeasured for turn 6.

## Next step

B-chat turn 5 is recorded. B-chat turn 6 is recorded in `docs/research/openclaw-condition-b-chat-turn-6.md`. The six-turn A/B conversational comparison is recorded in `docs/research/openclaw-condition-ab-chat-consolidated-report.md`. B-files remains unissued. Do not start B-files, B-teach, or B-recall, and do not change Tool Search, prompts, model, context, keep-alive, permissions, or desktop tools without later approval.
