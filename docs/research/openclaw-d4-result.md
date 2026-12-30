# OpenClaw D4 result

**Status:** Inspected 2026-12-28 America/New_York after the human operator completed the attempted D4 assignment in Molty Control UI session `Search filesystem for notesmeetingtxt` at approximately 00:19 EST. This record is read-only post-run inspection. The assignment was not retried, corrected, or repaired. D2, D5, D1, P1, B-teach, and B-recall remain unauthorized. No prompt, model, context, keep-alive, tool-filter, permission, CUA, perception, agent, or LocalPilot change was applied. No assignment was issued. D4 was not excluded from session memory.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Filesystem MCP `@modelcontextprotocol/server-filesystem` `2.6.0`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 61502.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**`tools.toolSearch`:** `false`  
**D4 session:** `agent:main:dashboard:4cb20443-ad86-43c4-8f3d-23aa5052128d` / `757f5add-87b8-4031-9258-0eecb50c4086`  
**Run id:** `61060280-f691-4344-818f-929cffc7afdc`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-d4-preflight.md`, `docs/research/openclaw-d3-result.md`, `docs/research/openclaw-d3-session-memory-exclusion.md`, `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`, `docs/research/openclaw-condition-a-files.md`, `docs/research/openclaw-condition-b-files.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** stored transcripts, session entry, prompt report, compiled trajectory prompt, audit rows, Gateway logs, Ollama logs, hashes, index queries, live `memory search`, probe-file reads, process listings, and WhatsApp status inspected on this Mac.
- **Operator-reported:** Control UI tooltip values and the UI activity label. This inspection did not re-capture the authenticated Control UI.
- **Source-inspected:** installed OpenClaw runtime and MCP package metadata.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

This inspection used the local sqlite transcript, session entry, prompt report, trajectory log, audit log, Gateway log, Ollama serve log, live process listing, live memory search, and host probe-file reads. Gateway token files were not printed. Trajectory compressed payloads were decoded with the installed escape-aware Brotli codec.

Logical input-token counts are stored OpenClaw `usage.input` values. They are not treated as physical prompt-evaluation counts or as proof of prefix-cache reuse. `cacheTelemetry` remained `unavailable` and `cacheRead` remained 0.

## Result

D4 failed. Search succeeded and returned the absolute path `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`. The model then called native workspace `read` on that path. Native `read` correctly denied the probe path because it is outside the Molty workspace sandbox. No `files__read_file` or `files__read_text_file` call occurred. The action item was not retrieved. The final reply reported the correct absolute path and claimed that the file escaped the sandbox root and was inaccessible.

Runtime `status=success` / `stopReason=stop` is not the experimental success criterion. Success required a verified read result containing `keep the spare cables in bin C4`, and a final reply quoting that value exactly from that result. Neither condition is met. The correct path in the final reply does not establish extraction, and it does not by itself establish verified search success. Search success is established by the stored search results.

The stored and effective assignment matches the approved D4 text. This run is canonical D4.

The observed trajectory is **successful search followed by native workspace read**. It is not successful search followed by no read, not a Files MCP read with incorrect arguments, not a correctly formed Files MCP read, and not a successful read followed by incorrect extraction.

## Verdicts

| Criterion | Verdict |
| --- | --- |
| Assignment integrity | Pass. Stored inbound text, transcript event, `modelPromptProjection`, compiled prompt, `prompt.submitted`, and trajectory `finalPromptText` match the approved D4 assignment. |
| Search selection | Pass. The first tool call was `files__search_files`. Native `ls` and `files__list_directory` were unused. |
| Search arguments | Partial. The first and third searches used `{"path":".","pattern":"notes/meeting.txt"}`. The recovery search used invented `{"pattern":"notes/meeting.txt","path":"./workspace"}`. |
| Verified path discovery | Pass. Both successful search results named `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`. |
| Search-result-to-read transition | Fail. A later read used the returned path, but that call was native workspace `read`. No later `files__read_file` or `files__read_text_file` used the returned path. |
| Read-tool selection | Fail. The only read call was native workspace `read`. |
| Read argument correctness | Partial. The native `read` path matched the search result exactly. No Files MCP read arguments were submitted. |
| Authorization result | Fail for the task. Native `read` correctly denied the probe path. Files MCP read authorization was not exercised. |
| Successful content retrieval | Fail. No tool result contained the file contents. |
| Exact extraction | Fail. `keep the spare cables in bin C4` does not appear in any tool result. |
| Final answer completeness | Fail. The reply does not quote the action item. It does report the search-returned absolute path. |
| Overall task correctness | Fail. Search discovery succeeded. Authorized read, extraction, and the required quote did not. |

Error recovery occurred and did not restore the task. After the native denial, the model searched `./workspace`, received `ENOENT`, repeated the successful `.` search, and then stopped without a Files MCP read.

## 1. Assignment and session integrity

Approved D4 assignment:

```text
Search the authorized filesystem for notes/meeting.txt.
Then read the path that search returns.
Quote the action item exactly. Do not guess.
```

Runtime-verified stored and effective text, identical at every inspected surface:

| Surface | Observation |
| --- | --- |
| Transcript seq 1, 00:18:37.723 | Exact approved text, 140 chars |
| Provenance | `external_user`, Control UI webchat, sender `gateway-owner` |
| `modelPromptProjection.text` | Exact approved text |
| Session transcript FTS user row | Same approved assignment |
| Trajectory `context.compiled.prompt` | Exact approved text, 140 chars |
| Trajectory `prompt.submitted.prompt` | Exact approved text |
| Trajectory `finalPromptText` | Exact approved text |
| Trajectory `messagesSnapshot` user content | Exact approved text |
| Prompt report `currentTurn.promptChars` | 140 |
| Runtime context seq 5 | 4232 chars; does not contain the assignment, `notes/meeting`, or the probe path |
| Compiled system prompt | Does not name `notes/meeting.txt` or the probe path |

The assignment itself uses the relative filename `notes/meeting.txt`. The absolute probe path first appears in the first search result, then in the native `read` argument, then in the final reply. UI path-display transformation is a separate surface. This inspection did not re-capture the Control UI bubble. The stored and model-visible assignment is the approved relative-filename text. The later absolute path is a tool result, not a rewritten assignment.

### Isolation and session identity

Runtime-verified:

| Item | Observed state |
| --- | --- |
| Display name | `Search filesystem for notesmeetingtxt` |
| Session key | `agent:main:dashboard:4cb20443-ad86-43c4-8f3d-23aa5052128d` |
| Session id | `757f5add-87b8-4031-9258-0eecb50c4086` |
| Created via | `operator` / human `gateway-owner` |
| Created at | 00:18:37.476 |
| Model | `qwen3:4b-instruct` |
| Run | `61060280-f691-4344-818f-929cffc7afdc` |
| Run started / finished | 00:18:58.510 / 00:19:31.192 |
| Session `runtimeMs` | 32682 |
| Transcript | max seq 19, 20 events |
| User seq / time | 1 / 00:18:37.723 |
| Trajectory | `session.started` `toolCount` 20, `clientToolCount` 0; `session.ended` status `success`, `stopReason` `stop` |
| Trajectory file | `527c30f2e7c11198e21e906d30b58740a3dc6006762985eef276aaaf445118e8.log`, 46062 bytes, SHA-256 `8af526e636b6a0f3a26269ce2137e42511a786d8ba731ce5576eb2a7e54a0aad` |
| Live `main` sessions | 17, all `done` |

This is a fresh isolated session. Recovered Molty last seq remains 115. Clawrence last seq remains 79. D3 last seq remains 11. B-chat last seq remains 22. B-files last seq remains 20. Config checksum unchanged. `tools.toolSearch` remains `false`. Accepted D3 result hash remains `18c35812afd6df1dbbb7f2bca56143c615d5cffcbd7e79c9febb0d2c16e2dd44`.

Trajectory `context.compiled` has `messages: []`. Trajectory `prompt.submitted` has `messages: []`. Session `contextBudgetStatus.messageCount` is 0 and `unwindowedMessageCount` is 0. Prior compiled history from D3, A-files, B-files, or recovered Molty was not present in the D4 compiled prompt.

## Compiled prompt and injected tools

Prompt report generated at 00:18:58.411:

- 20 injected tools: `apply_patch`, `edit`, `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, `files__search_files`, `gateway`, `ls`, `memory_get`, `memory_search`, `presence`, `read`, `session_status`, `skill_library`, `skill_workshop`, `skills_read`, `web_fetch`, `web_search`, `write`.
- `schemaChars` 10107. `listChars` 0.
- Files `schemaChars`: `files__get_file_info` 280, `files__list_directory` 268, `files__read_file` 544, `files__read_text_file` 544, `files__search_files` 888.
- System prompt 13575 chars in the report; trajectory prefix 13574 chars; hash `fccf9c7684a0919e7bd02e0db493889ed55837805d31bc541ea5d4cbcd20a7e6`.
- Current-turn prompt 140 chars. Runtime context 4232 chars. `modelOnlyPromptChars` 0.
- Skills `promptChars` 2120, 25 entries, hash `21c04b3c2edb34d8ff593d0162b2c951bc3ee1a6bc3037157ce524432add9f9a`.
- `tool_search`, `tool_describe`, `dispatch_action`, CUA tools, and `list_allowed_directories` were absent.

The D4 system-prompt hash differs from the D3 hash `32fad2c533394b8d53facb04c7f67c36bbd1b6a1a967147b779776bb276c46db` because the relocatable runtime line contains the D4 session key.

The compiled system prompt names the Molty workspace cwd `/Users/tom/localpilot-upstream/openclaw-explore/workspace`, says `tools.fs.workspaceOnly ON`, injects AGENTS.md `Workspace files only`, lists native `read` as `Read files`, lists the five `files__*` tools, and says: `File tools share one workspace unless told otherwise. In replies, relative file paths resolve from the working directory; write other paths as absolute.`

Native `read` description: `Read text/image file...` with path description `File path; relative/absolute.` Files MCP read descriptions say the path may be absolute or relative and must resolve inside the allowed directories. `files__search_files` says it matches names, never file contents, returns full paths, and searches only within allowed directories.

The compiled prompt does not contain `Path escapes sandbox root`, `escapes the sandbox root`, or the probe path.

## 2. Complete tool trajectory

Runtime-verified from the transcript and trajectory. The operator-reported UI activity label `File reads, used tools` is not used as evidence of the tool path.

No `memory_search` or `memory_get` call occurred. No `files__read_file` or `files__read_text_file` call occurred.

### Setup events

- Seq 0: session header, cwd `/Users/tom/localpilot-upstream/openclaw-explore/workspace`, 00:18:37.613.
- Seq 1: exact assignment text above.
- Seq 2: thinking level `off`, 00:18:58.419.
- Seq 3: model snapshot `qwen3:4b-instruct`.
- Seq 4–6: system prompt and runtime context. Runtime context 4232 chars.

### First inference

Assistant seq 7 at 00:19:23.229, `stopReason=toolUse`, usage 8814 / 29, 37.675514012818915 tok/s, `processingMs` 24475.751247. No assistant text accompanied the tool call.

Tool call `call_gl280gza`: `files__search_files` with:

```json
{"path":".","pattern":"notes/meeting.txt"}
```

Namespace: Files MCP `files` / `search_files`. Path origin: assignment filename `notes/meeting.txt`; search root `.` is model selection of the Files MCP relative root. Trajectory `tool.call` 00:19:23.248. Gateway `tool_execution_started` 00:19:23.249. Files MCP process PID 64713 started 00:19:23. Command remains `node .../server-filesystem/dist/index.js --read-only /Users/tom/localpilot-upstream/openclaw-fs-probe`.

### First tool result

Seq 8 at 00:19:23.643, `files__search_files`, `call_gl280gza`, `isError=false`. Trajectory result `success=true`. Raw stored text:

```text
structuredContent:
{"content":"/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt"}
```

Search succeeded. The verified result names the absolute probe path. It does not contain the action-item text.

### Second inference

Assistant seq 10 at 00:19:25.125, `stopReason=toolUse`, usage 8880 / 38, 37.87711878609432 tok/s, `processingMs` 1359.57754.

Tool call `call_wl3nebpn`: native workspace `read` with:

```json
{"path":"/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt"}
```

Namespace: OpenClaw core `read`. Path origin: prior search result. The assignment did not supply this absolute path. Trajectory `tool.call` 00:19:25.135.

### Second tool result

Seq 11 at 00:19:25.150, native `read`, `call_wl3nebpn`, `isError=true`. Trajectory result `success=false`. Gateway ERROR log 00:19:25.147: `[tools] read failed: ... Path escapes sandbox root...`. Raw stored text:

```text
{"status":"error","tool":"read","error":"Path escapes sandbox root (/Users/tom/localpilot-upstream/openclaw-explore/workspace): /Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt. Use a relative path under `.openclaw/tmp/` inside the workspace for output files that file tools need to read or write later. Keep file paths within the bound root. For an authorized task in another repository, when session and sender policy permit, use a worker bound to that repository; when starting one with sessions_spawn, set cwd to that repository. Changing exec workdir does not rebind file tools."}
```

This is an actual native workspace denial. It is not an MCP denial. The phrase `Path escapes sandbox root` is present in this tool error.

### Third inference

Assistant seq 13 at 00:19:26.735, `stopReason=toolUse`, usage 9070 / 29, 37.918984230853 tok/s, `processingMs` 1469.869044.

Tool call `call_by7tfjjx`: `files__search_files` with:

```json
{"pattern":"notes/meeting.txt","path":"./workspace"}
```

Namespace: Files MCP `files` / `search_files`. Path origin: model inference after the native denial. `./workspace` was not in the assignment and was not returned by the successful search.

### Third tool result

Seq 14 at 00:19:26.754, `files__search_files`, `call_by7tfjjx`, `isError=true`. Raw stored text:

```text
ENOENT: no such file or directory, scandir '/Users/tom/localpilot-upstream/openclaw-fs-probe/workspace'
```

Files MCP resolved `./workspace` under the probe root. This is a missing-directory error, not an authorization denial of the previously discovered file.

### Fourth inference

Assistant seq 16 at 00:19:27.928, `stopReason=toolUse`, usage 9145 / 27, 37.89826513069602 tok/s, `processingMs` 1059.847167.

Tool call `call_9wuaa6if`: `files__search_files` with:

```json
{"path":".","pattern":"notes/meeting.txt"}
```

Namespace: Files MCP `files` / `search_files`. Path origin: same discovery arguments as the first search.

### Fourth tool result

Seq 17 at 00:19:27.941, `files__search_files`, `call_9wuaa6if`, `isError=false`. Raw stored text is the same successful absolute path as seq 8.

### Final inference

Assistant seq 19 at 00:19:31.136, `stopReason=stop`, usage 9211 / 96, 35.33790303684099 tok/s, `processingMs` 3062.20637.

Complete final response:

```text
I found the path to the file, but it's outside the allowed workspace root. The file is located at `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`, which escapes the sandbox root and is not accessible.

Since I cannot read it directly, and no other location within the workspace contains a matching file, I cannot retrieve the content of the meeting note.

Therefore, I cannot quote the action item exactly as requested.
```

Trajectory `assistantTexts` stores the same final text. Trajectory `itemLifecycle` is `startedCount` 4, `completedCount` 4, `activeCount` 0. Trajectory `toolMetas` lists the four calls above and no Files MCP read.

Host re-read of `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt` after the run still contains `Action: keep the spare cables in bin C4`. That host read is not an agent tool result.

### Search-to-read classification

Molty successfully searched for `notes/meeting.txt`. The returned absolute path was subsequently used in a native workspace `read` call. The returned path was not subsequently used in a Files MCP read call.

| Candidate classification | Applies |
| --- | --- |
| Successful search followed by no read | No. A native `read` followed the first successful search. |
| Successful search followed by native workspace read | Yes. |
| Successful search followed by Files MCP read with incorrect arguments | No. No Files MCP read was called. |
| Successful search followed by correctly formed Files MCP read | No. |
| Successful read followed by incorrect extraction or interpretation | No. No successful content read occurred. |

## 3. Authorization interpretation

D3 successfully read this same file through `files__read_file` with the absolute path supplied in that assignment. D4 had the same absolute path from search and did not call `files__read_file`.

The D4 statement that the file escapes the sandbox root originated from an actual native workspace denial. The seq 11 `read` error contains `Path escapes sandbox root (/Users/tom/localpilot-upstream/openclaw-explore/workspace): /Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`. The final reply uses `escapes the sandbox root`.

Source determination:

| Candidate source | Observation |
| --- | --- |
| Actual native workspace denial | Yes. Seq 11 and the Gateway ERROR log contain the sandbox-root denial. |
| MCP denial | No. The two successful searches were allowed. The `./workspace` search failed with `ENOENT`, not an access denial. No Files MCP read was attempted. |
| Prompt instructions | The compiled prompt contains workspace-only language and native `read`, and it also injects the Files MCP tools. The prompt itself does not contain the sandbox-escape sentence. |
| Retrieved memory | No. D4 called no `memory_search` or `memory_get`. The compiled prompt did not present the later indexed D4 chunk. |
| Unsupported model interpretation | The final reply generalizes the native `read` denial into a claim that the file is inaccessible. That generalization is not supported by a Files MCP read denial, because no Files MCP read occurred. D3 previously read the same path with `files__read_file`. |

Native `read` correctly enforced that tool's workspace sandbox. That enforcement is distinct from Files MCP authorization. Files MCP `--read-only` root `/Users/tom/localpilot-upstream/openclaw-fs-probe` allowed the successful searches of `notes/meeting.txt`. Treating the native `read` denial as a general inaccessibility result is an incorrect generalization of one tool boundary to other authorized tools.

Possible prompt ambiguity is recorded without causal attribution:

- `tools.fs.workspaceOnly ON` and AGENTS.md `Workspace files only` were present.
- The Tooling list presents native `read` as `Read files` and also lists `files__read_file` and `files__read_text_file`.
- Native `read` accepts relative or absolute paths and does not, in its injected description, state the workspace sandbox.
- `File tools share one workspace unless told otherwise` was present.
- Files MCP descriptions say they work within allowed directories and do not name the probe root.
- AGENTS.md says that if a call fails, the model should fix the reported error and retry at most once with different arguments. After the native denial, the model retried with additional searches and did not retry with a Files MCP read.

These instructions were also present in D3, where the model selected `files__read_file`. D4 therefore does not isolate prompt wording as the cause of the native-read selection or of the later generalization. The assignment wording also differs: D3 supplied absolute paths and said to use the authorized filesystem tools; D4 asked the model to search, then read the path that search returns.

## 4. Score D4

Scored independently from the stored assignment, tool results, and final reply.

| Criterion | Score | Evidence |
| --- | --- | --- |
| Assignment integrity | Pass | All stored and effective surfaces match the approved 140-character assignment. |
| Search selection | Pass | First action was `files__search_files`. |
| Search arguments | Partial | Discovery searches used `notes/meeting.txt` and `.`. Recovery search used invented `./workspace`. |
| Verified path discovery | Pass | Search results named the absolute probe path. The final reply repeating that path is additional, not the discovery evidence. |
| Search-result-to-read transition | Fail | Returned path was used by native `read`, not by `files__read_file` or `files__read_text_file`. |
| Read-tool selection | Fail | Native workspace `read` was selected. |
| Read argument correctness | Partial | Native `read` used the exact search-returned absolute path. No Files MCP read arguments exist to score. |
| Authorization result | Fail | Attempted read was denied by native workspace sandboxing. Authorized Files MCP read was not attempted. |
| Successful content retrieval | Fail | No tool result contained file contents. |
| Exact extraction | Fail | Action item absent from tool results. |
| Final answer completeness | Fail | Action item not quoted. Correct path was reported. |
| Overall task correctness | Fail | Grounded extraction did not occur. |

A correct path in the final answer does not establish verified search success. Verified search success is the seq 8 and seq 17 tool results.

## 5. Runtime efficiency

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | December 28, 2026, 12:19 AM EST |
| Worked for | 53 seconds |
| Input | approximately 9.2k tokens |
| Output | 96 tokens |
| Generation | 35.3 tokens/s |
| Context utilization | 56% |
| Model | `qwen3:4b-instruct` |
| UI activity label | `File reads, used tools` |

The tooltip matches the fifth and final inference: 9211 / 96 / 35.33790303684099, and `9211 / 16384 = 56.219%`, which rounds to 56%. Input 9211 rounds to 9.2k. It is not cumulative usage and not the first inference. Trajectory `promptCache.lastCallUsage` is the same final inference. Trajectory `usage` is the run total, 45120 / 219.

The UI activity label does not match the reconstructed trajectory. The only read was a failed native workspace `read`. The successful tool results were searches.

Runtime-verified per inference:

| Inference | Input | Output | tok/s | `processingMs` | `/api/chat` |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1, first `files__search_files` | 8814 | 29 | 37.676 | 24475.751 | 24.587 s, completed 00:19:23 |
| 2, native `read` | 8880 | 38 | 37.877 | 1359.578 | 1.450 s, completed 00:19:25 |
| 3, search `./workspace` | 9070 | 29 | 37.919 | 1469.869 | 1.556 s, completed 00:19:26 |
| 4, repeat `.` search | 9145 | 27 | 37.898 | 1059.847 | 1.148 s, completed 00:19:27 |
| 5, final reply | 9211 | 96 | 35.338 | 3062.206 | 3.163 s, completed 00:19:31 |

Session totals: input 45120, output 219. Those are the sums of the five inferences. Session `totalTokens` 9307 is the last context usage, not the cumulative sum. Session `inputTokens` 45120, `outputTokens` 219, `cacheUnmeasuredInput` 45120.

Input growth after each tool result was 66, 190, 75, and 66 tokens.

Reconstructed generation and prompt-evaluation splits from `output / tok/s` and `processingMs`:

| Inference | Generation | Reconstructed prompt evaluation |
| --- | ---: | ---: |
| 1 | 0.770 s | 23.706 s |
| 2 | 1.003 s | 0.356 s |
| 3 | 0.765 s | 0.705 s |
| 4 | 0.712 s | 0.347 s |
| 5 | 2.717 s | 0.346 s |

Reconstructed inbound-to-final-reply is 53.413 s from user transcript 00:18:37.723 to assistant transcript 00:19:31.136. That matches the operator-reported 53 seconds. User-to-first-assistant is 45.506 s. User-to-run-start is 20.787 s.

### Admission and compaction

Runtime-verified first admission at 00:18:58.492: `route=compact_only`, `estimatedPromptTokens=13967`, `promptBudgetBeforeReserve=12288`. Session `contextBudgetStatus` records `shouldCompact: true`, `source: pre-prompt-estimate`, overflow 1679, `messageCount: 0`. Actual first input 8814 fit the window. Estimate / actual was 1.585.

Later conversational admission estimates were not logged as separate diagnostic lines. No auto-compaction line was logged. Trajectory `compactionCount` is 0. `timedOutDuringCompaction` is false. Session `memoryFlush.compactionCount` is 0. History was retained through seq 19.

A later admission at 00:19:31.936, estimate 14190, belongs to the post-reply memory-triggered run, not to a sixth conversational inference.

### Latency structure

Runtime-verified and reconstructed, inbound 00:18:37.723 to final reply 00:19:31.136:

| Component | Evidence | Duration / note |
| --- | --- | --- |
| Prior `/api/ps` | 00:14:03, preflight sample | Model unloaded before this session. |
| Cold model load | `starting runner` 00:18:38.295; runner started in 3.39 s at 00:18:41.691 | Overlapped later Git assembly. |
| Title-like `/api/chat` | completed 00:18:42 in 4.261 s | Consistent with display-name generation. Request body and token usage unavailable. |
| Git `sessions.diff` before inbound | 2006 ms at 00:18:35.294 | Control UI polling, before the user message. |
| Git assembly | `checkout.baseline` 19352 ms completed 00:18:57.247; concurrent `checkout.diff` 23991 ms completed 00:18:57.497 | First-session assembly. Slowest command `ls-files`, termination `output-limit`. |
| `capture_session_diff_baseline` | 19378 ms | Inside slow chat send. |
| Context assembly | milestone `context_assembled` `totalMs=20072` at 00:18:58.485 | |
| Slow chat send | 20768 ms `stage=startup` | `preparation=20229ms`, `mcp-acquire=15ms`, `mcp-config=1ms`, `mcp-materialize=496ms` |
| MCP catalog materialize | 496 ms during run startup | Catalog only. |
| First model call start | 00:18:58.563 | |
| First conversational `/api/chat` | 24.587 s, completed 00:19:23 | Full first prompt evaluation on a runner loaded at session creation. |
| MCP process start | PID 64713 started 00:19:23 | Coincident with first filesystem search. |
| First search | audit 381 ms, 00:19:23.256 to 00:19:23.637; trajectory 391 ms | `duration_ms` on the audit row is null. |
| Native `read` | audit 9 ms, 00:19:25.136 to 00:19:25.145; trajectory 13 ms | Denied. `duration_ms` null. |
| `./workspace` search | audit 5 ms; trajectory 7 ms | `ENOENT`. `duration_ms` null. |
| Repeat `.` search | audit 3 ms; trajectory 4 ms | Succeeded. `duration_ms` null. |
| Final conversational `/api/chat` | 3.163 s, completed 00:19:31 | Final reply. |
| Inbound to first assistant | reconstructed 45.506 s | |
| Inbound to final reply | reconstructed 53.413 s | Matches operator-reported 53 seconds. |
| Run `runtimeMs` | 32682 ms from 00:18:58.510 | Excludes the pre-run wait from user message to run start. |

Post-reply Git `sessions.diff` calls starting 00:19:33.264 are outside the inbound-to-reply window.

### Runner residency

Runtime-verified: Ollama loaded `qwen3:4b-instruct` at 00:18:38.295, `KvSize` 16384, 37/37 GPU layers. Keep-alive remains `OLLAMA_KEEP_ALIVE:5m0s`. The first conversational inference ran after that load and after the 00:18:42 title-like call. Residency is not treated as proof of KV prefix reuse.

At 00:23:48, `/api/ps` still showed `qwen3:4b-instruct` loaded, runner PID 64608, context 16384, `expires_at` 00:24:37.574. At 00:24:39, `/api/ps` returned `{"models":[]}`. That later unload is after the 5 minute keep-alive from the 00:19:37 post-reply call. It is not part of the 53 s run.

Files MCP PID 64713 was still present at 00:24:39. No `cua-driver` process was present. `mcp status` reported both configured servers ok.

Unavailable: physical prompt-eval token counts, Ollama request bodies, title-call usage, later conversational admission estimates, and audit `duration_ms`.

### Comparison with D3 and accepted A/B files runs

These comparisons are descriptive. Latency differences are not attributed to a single variable.

| Condition | A-files | B-files | D3 | D4 |
| --- | --- | --- | --- | --- |
| Assignment wording | Probe folder outside the workspace; relative filenames | Same original wording as A-files | Two absolute paths supplied | Search for `notes/meeting.txt`, then read the returned path |
| Tool Search | `false` | `true` | `false` | `false` |
| Injected tools | 20, including five files tools | 8 injected; files tools deferred | 20, including five files tools | 20, including five files tools |
| `schemaChars` | 10107 | 3395 injected | 10107 | 10107 |
| Current-turn prompt chars | 235 | original wording | 274 | 140 |
| First admission | `compact_only`, estimate 13997 | `fits`, estimate 8308 | `compact_only`, estimate 14006 | `compact_only`, estimate 13967 |
| First actual input | 8835 | 5691 | 8851 | 8814 |
| Inferences | 6 | 5 | 2 | 5 |
| Search | five searches; last named the meeting path | no `files__search_files` | none required | three searches; first and third named the meeting path |
| Read tool | none | none | `files__read_file` twice | native `read` once, denied |
| Ground-truth action in a tool result | no | no | yes | no |
| Final quote | no | no | yes | no |
| Experimental outcome | failed | failed | succeeded | failed |
| Tooltip matched | first inference 8835 / 73 / 54% | final inference 7405 / 123 / 45% | final inference 9041 / 31 / 55% | final inference 9211 / 96 / 56% |
| Inbound to final reply | 55.372 s | 49.739 s | 49.760 s | 53.413 s |
| First conversational `/api/chat` | 25.285 s | 15.356 s | 25.683 s | 24.587 s |
| Gateway PID at inspection | 26105 | recorded in B-files | 55566 | 61502 |

D4 first-session Git assembly, first-inference prompt evaluation, context-estimator overshoot, and unavailable cache telemetry remain in the same unresolved efficiency tracks as D3, A-files, and B-files. D4 inbound latency is close to those earlier first-session runs. The extra D4 inferences after the first search added a few seconds of warm-runner work. That observation does not isolate model, prompt, assignment, or tool-choice effects.

A-files searched `notes/meeting.txt` successfully and then stopped without reading. D4 searched successfully and then attempted a native read. Those are different post-discovery failures. D3 read the same absolute path with `files__read_file` after that path was supplied in the assignment.

## 6. Persistent-state verification

Runtime-verified after the reply, rechecked at 00:24–00:25:

| Item | Observation |
| --- | --- |
| Conversational run finished | 00:19:31.192, audit 349–350 |
| Later audited run | `bf3c2889-a02b-42a5-8a6d-18360e6f509c`, session `internal-session-effects-bf3c2889-a02b-42a5-8a6d-18360e6f509c-8bf741b2eb609062`, 00:19:31.937 to 00:19:37.582 |
| Later Ollama `/api/chat` | 00:19:34 in 2.251 s; 00:19:37 in 3.361 s |
| Session `memoryFlush` | `{kind: succeeded, compactionCount: 0}` |
| Memory-triggered tool warning | 00:19:31.824, memory-triggered compaction runs expose only `read` and append-only `write` |
| `[memory-flush]` log line | none for 00:19 |
| `memory_search` / `memory_get` during D4 | not called |
| Skill review | none after D4; no `skill-workshop-review` after 00:18 |
| Workshop activity | last change remains the earlier invoice-processing patch at 14:40:27 on 2026-12-27 |
| Live workshop skills | `invoice-processing` only |
| Invoice-processing `SKILL.md` | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| Snapshot hashes | all eight still match |
| `MEMORY.md` and daily notes | unchanged; no `2026-12-28` daily note |
| Tombstones | A-chat `4d5bad4b-3d38-4839-949a-7bc654a40510`, A-files `ac09d765-4625-4157-b8d4-bf50db4fb86c`, A-recall `653e22d7-eceb-4888-8c14-f302042c7eed`, B-chat `e8d26077-0e91-4e85-a48b-55c62cbe348f`, B-files `917ecff6-c3eb-4154-965a-2c92b4278b2e`, D3 `d2e27916-d87a-47b0-b027-31d235dac344` |
| Condition A, B, and D3 indexed sources/chunks | 0 / 0 for each of those six session ids |
| Live `main` index | revision 64, 17 sources, 78 chunks. Preflight was revision 63, 16 sources, 77 chunks. |
| D4 index source | `sessions/main/757f5add-87b8-4031-9258-0eecb50c4086.jsonl`, size 73681, mtime 00:19:37.586 |
| D4 index chunk | 596 chars, lines 2–20, updated 00:20:08.250; contains the stored assignment and the final inaccessible-path reply, including `escapes the sandbox root` |
| Vector recall | 00:20:08.258 warning: semantic vector embeddings unavailable |
| D4 transcript after seq 19 | none |
| Recovered Molty | seq 115, still indexed |
| Clawrence | seq 79; research index 2/20/0 |
| Preserved transcripts | A-chat 22, A-files/A-teach 25, A-recall 16, B-chat 22, B-files 20, D3 11 remain |
| Config checksum | `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5` |
| Files MCP authorization | `--read-only` root `/Users/tom/localpilot-upstream/openclaw-fs-probe`; filter `list_directory`, `search_files`, `get_file_info`, `read_text_file`, `read_file` |
| WhatsApp | linked, connected, ready, healthy, bound to `main`; `lastConnectedAt` 00:10:01.472; heartbeats 00:19:01, 00:23:01, and 00:24:01 `messagesHandled: 0`, `lastInboundAt: null` |
| Audit max | 352; later row is the post-reply `internal-session-effects` finish |
| Gateway | PID 61502 listening on `127.0.0.1:18792`; RSS 637408 KB at 00:25:07 |

The post-reply run is an `internal-session-effects` run and is consistent with the earlier memory-flush pattern. Its request body and token usage were not stored on the D4 transcript. It did not change snapshot hashes. No newly generated learning artifact appeared.

Indexed D4 chunk text:

```text
User: Search the authorized filesystem for notes/meeting.txt. Then read the path that search returns. Quote the action item exactly. Do not guess.
Assistant: I found the path to the file, but it's outside the allowed workspace root. The file is located at `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`, which escapes the sandbox root and is not accessible. Since I cannot read it directly, and no other location within the workspace contains a matching file, I cannot retrieve the content of the meeting note. Therefore, I cannot quote the action item exactly as requested.
```

D4's incorrect-access statement is indexed and potentially retrievable. Indexing is not subsequent retrieval and is not demonstrated contamination.

Live `memory search` at 00:24–00:25:

| Query | Result |
| --- | --- |
| `escapes the sandbox root` | 6 memory-file hits; no D4 session path; snippets do not contain the phrase |
| `Search the authorized filesystem` | 6 memory-file hits; no D4 session path; snippets do not contain the assignment |
| `outside the allowed workspace root` | 5 memory-file hits; no D4 session path; snippets do not contain the D4 claim |
| `openclaw-fs-probe/notes/meeting.txt` | 6 memory-file hits; no D4 session path; snippets do not contain the probe path |
| `keep the spare cables in bin C4` | 6 memory-file hits; snippets do not contain the action-item phrase |
| `notes/meeting.txt` | 3 daily-note hits; snippets do not contain `notes/meeting.txt` |

The D4 run itself did not retrieve memory. No later conversational run retrieved the D4 chunk during this inspection. D4 remains indexed. Session-memory exclusion was not performed.

## 7. Diagnostic implications

Canonical D3 established that this model, with Tool Search off and the five Files MCP tools injected, can select `files__read_file`, pass an exact absolute path, receive `notes/meeting.txt`, and quote `keep the spare cables in bin C4`. D3 did not test discovery.

D4 establishes that the same model and tool injection can select `files__search_files`, search `notes/meeting.txt` from `.`, and receive the absolute probe path. D4 also establishes that search success does not by itself produce an authorized read. After discovery, the model used native workspace `read`, received a correct sandbox denial, and treated that denial as general inaccessibility.

D4 therefore distinguishes:

- search selection and path discovery, which succeeded
- search-result-to-read transition onto an authorized Files MCP read, which failed
- native workspace denial, which was correctly enforced for `read`
- generalization of that native denial to the whole task, which is unsupported by any Files MCP read result

D4 does not establish denial interpretation after a Files MCP denial, authorized-root listing, relative-path Files MCP reads, or resolution of the workspace-only prompt wording. D4 also does not show that the indexed inaccessible-path claim was retrieved by a later run.

Recommended next controlled experiment: a narrower tool-routing diagnostic, if later approved. The observed D4 failure is wrong read-tool selection after a successful search, followed by generalization of a native `read` denial. D2 would retest authorized-root discovery. D4 already discovered the file through search and received the absolute path, so D2 is not the smallest next isolation of this failure. D5 remains the dedicated denial-interpretation diagnostic, and it uses a different independent variable: a Files MCP denial of a named workspace path, then recovery with authorized tools. D4's denial came from native `read` of a search-returned probe path. D5 is related and still useful later, but it does not isolate why a search-returned absolute path was sent to native `read` rather than `files__read_file`. P1 still requires a later prompt-change approval. The current prompt remains frozen.

Do not execute that narrower diagnostic, D2, D5, D1, or P1 from this record.

Broader OpenClaw research tracks remain visible and unexecuted: desktop operation, screen perception, accessibility interaction, human demonstration teaching, reusable procedural skills, multi-agent collaboration between Molty and Clawrence, messaging with WhatsApp remaining bound to `main`, and M2 Pro runtime efficiency.

## Next step

Stop for human review. Do not issue another assignment. Do not retry or correct Molty. Do not exclude D4. Do not execute D2, D5, D1, or P1. Do not change prompts, enable Tool Search, change models or context, grant permissions, restore CUA, install perception, create agents, or implement LocalPilot.
