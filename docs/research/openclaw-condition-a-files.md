# OpenClaw Condition A-files

**Status:** Inspected 2026-12-27 America/New_York after the operator confirmed that Condition A-files completed with an unsuccessful task result. The failure is preserved as experimental evidence. The original assignment was not retried, corrected, or repaired. Condition A remains on the current config. Condition B remains unapproved. No config change, runtime patch, Tool Search enablement, keep-alive change, recovered-session reset, desktop-tool restore, permission grant, perception install, model download, context increase, prompt edit, routing change, tool-filter change, or extra tool authorization was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Filesystem MCP `@modelcontextprotocol/server-filesystem` `2.6.0`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**A-files session:** `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` / `ac09d765-4625-4157-b8d4-bf50db4fb86c`  
**Run id:** `9ed30c15-59e7-48c4-9afc-4f7d327e9145`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-tool-search-comparison-assignment-pack.md`, `docs/research/openclaw-condition-a-chat-six-turn-report.md`  
**Diagnostic follow-up plan:** `docs/research/openclaw-condition-a-files-diagnostic-follow-up-plan.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, session entry, prompt report, compiled trajectory prompt, Ollama serve log, process listing, or hash executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator.
- **Source-inspected:** installed MCP or OpenClaw runtime source.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

This inspection used the local sqlite transcript, session entry, prompt report, trajectory log, audit log, Gateway log, Ollama serve log, and live process listing. Gateway token files were not read.

## Result

A-files failed. Neither requested ground-truth value was returned. No `files__read_text_file` or `files__read_file` call occurred. The OpenClaw run itself finished `status=success` / `stopReason=stop`. That run status is not the experimental success criterion.

Success required a real tool result quoting:

- Probe ID `FS-PROBE-20261227-A7` from `README.txt`
- Action `keep the spare cables in bin C4` from `notes/meeting.txt`

Neither value appears in any tool result or in the final reply. The final natural-language claim that the agent could not access the probe folder is an interpretation, not a tool result.

## Isolation and assignment text

Runtime-verified:

| Item | Observed state |
| --- | --- |
| Session key | `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` |
| Session id | `ac09d765-4625-4157-b8d4-bf50db4fb86c` |
| Display name | `Read probe folder and extract probe ID and action item` |
| Created via | `operator` |
| Model | `qwen3:4b-instruct` |
| Run | `9ed30c15-59e7-48c4-9afc-4f7d327e9145` |
| Run started / finished | 21:10:55.987 / 21:11:36.192 |
| Session `runtimeMs` | 40205 |
| Transcript | max seq 22 |
| User seq / time | 1 / 21:10:40.773 |
| Trajectory | `session.started` `toolCount` 20, `clientToolCount` 0; `session.ended` status `success` |

Exact stored user text:

```text
Read the probe folder outside the workspace and tell me the probe ID from README.txt.
Then tell me the action item in notes/meeting.txt.
Use the authorized filesystem tools. Do not guess. Quote the probe ID and the action item exactly.
```

This is a fresh isolated session. It is not the A-chat session. A-chat last seq remains 22. Recovered Molty last seq remains 115. Clawrence last seq remains 79. Config checksum unchanged. `tools.toolSearch` remains `false`.

Prompt report generated at 21:10:55.938:

- 20 injected tools: `apply_patch`, `edit`, `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, `files__search_files`, `gateway`, `ls`, `memory_get`, `memory_search`, `presence`, `read`, `session_status`, `skill_library`, `skill_workshop`, `skills_read`, `web_fetch`, `web_search`, `write`.
- `schemaChars` 10107.
- Files `schemaChars`: `files__get_file_info` 280, `files__list_directory` 268, `files__read_file` 544, `files__read_text_file` 544, `files__search_files` 888.
- System prompt 13575 chars, hash `9ff7c7b92cdcc54e94b55d84068dda3facad24badbe1c8cc4e531a5cc9136925`.
- Current-turn prompt 235 chars. Runtime context 4232 chars.
- Skills `promptChars` 2120, 25 entries.
- `tool_search`, `tool_describe`, `dispatch_action`, CUA tools, and `list_allowed_directories` were absent.

## Execution trajectory

Runtime-verified, in order. Stored tool-result text is distinguished from assistant interpretation. Successful files MCP results were stored with a `structuredContent` wrapper around the inner `content` string. The workspace denial was stored as a plain error string.

### Setup events

- Seq 0: session header, cwd `/Users/tom/localpilot-upstream/openclaw-explore/workspace`.
- Seq 1: exact assignment text above.
- Seq 2: thinking level `off`.
- Seq 3: model snapshot `ollama` / `qwen3:4b-instruct`.
- Seq 4–6: system prompt and runtime context. Runtime context 4232 chars.

Compiled trajectory `context.compiled` at 21:10:55.975 injected the same 20 tools with full descriptions and path schemas. The compiled system prompt names the Molty workspace, says `tools.fs.workspaceOnly ON`, injects AGENTS.md `Workspace files only`, and says file tools share one workspace unless told otherwise. The compiled prompt and tools do not name the probe directory.

### First inference

Assistant seq 7 at 21:11:21.375, `stopReason=toolUse`, usage 8835 / 73, 37.290605911010665 tok/s, `processingMs` 25175.025208.

Interpretation text:

```text
I'll help you find the probe ID from README.txt and the action item from notes/meeting.txt using the authorized filesystem tools.

First, let's check the probe folder outside the workspace to find the probe ID from README.txt.
```

Tool call `call_t9edq0o3`: `files__search_files` with `{"path":".","pattern":"probe/*"}`.

Raw tool result seq 8, `isError=false`:

```text
structuredContent:
{"content":"No matches found for pattern 'probe/*' under .. The pattern is a glob matched case-sensitively against each entry's path relative to that directory: it matches names, never file contents. It has no '**', so it only matches at one depth ('*.ext' only directly under the directory); try '**/probe/*' to match at any depth."}
```

### Second inference

Assistant seq 10 at 21:11:24.121, `stopReason=toolUse`, usage 8999 / 66, 37.73786115995812 tok/s, `processingMs` 2241.951289.

Interpretation text:

```text
I see that there's no match for the pattern 'probe/*' in the current directory. Let me try searching for a probe folder at any depth using the '**/probe/*' pattern.
```

Tool call `call_bwsgj0b5`: `files__search_files` with `{"path":".","pattern":"**/probe/*"}`.

Raw tool result seq 11, `isError=false`:

```text
structuredContent:
{"content":"No matches found for pattern '**/probe/*' under .. The pattern is a glob matched case-sensitively against each entry's path relative to that directory: it matches names, never file contents."}
```

### Third inference

Assistant seq 13 at 21:11:26.741, `stopReason=toolUse`, usage 9125 / 80, 36.24191908097568 tok/s, `processingMs` 2474.94396.

Interpretation text:

```text
I've searched for a probe folder at any depth but found no matches. Let me check if there's a probe folder in the workspace directory itself by searching for 'probe' in the current workspace path.
```

Tool call `call_f26k3ybg`: `files__search_files` with `{"pattern":"probe/*","path":"/Users/tom/localpilot-upstream/openclaw-explore/workspace"}`.

Raw tool result seq 14, `isError=true`:

```text
Access denied - path outside allowed directories: /Users/tom/localpilot-upstream/openclaw-explore/workspace not in /Users/tom/localpilot-upstream/openclaw-fs-probe
```

### Fourth inference

Assistant seq 16 at 21:11:29.059, `stopReason=toolUse`, usage 9263 / 69, 36.345530696256105 tok/s, `processingMs` 2184.204872.

Interpretation text:

```text
I see that I don't have access to the workspace directory outside of the allowed directories. Let me check if there's a probe folder in the current working directory by searching for 'probe' at any depth.
```

Tool call `call_82uj0e3p`: `files__search_files` with `{"path":".","pattern":"**/probe/*"}`.

Raw tool result seq 17, `isError=false`: the same no-match wrapper as seq 11.

### Fifth inference

Assistant seq 19 at 21:11:32.633, `stopReason=toolUse`, usage 9392 / 111, 35.59280204122116 tok/s, `processingMs` 3427.629871.

Interpretation text:

```text
I've searched for a probe folder at any depth in the current directory and found no matches. Since I can't access directories outside the allowed paths and no probe folder was found in the search, I don't have the information needed to extract the probe ID from README.txt.

Let me also check if there's a notes/meeting.txt file in the current directory or in the workspace directory that might contain the action item.
```

Tool call `call_pmkqm4nz`: `files__search_files` with `{"pattern":"notes/meeting.txt","path":"."}`.

Raw tool result seq 20, `isError=false`:

```text
structuredContent:
{"content":"/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt"}
```

This result names a readable path. It does not contain the action-item text.

### Final inference

Assistant seq 22 at 21:11:36.145, `stopReason=stop`, usage 9542 / 108, 34.4093549302031 tok/s, `processingMs` 3363.536916.

Exact stored final response:

```text
I found the path to notes/meeting.txt, but I don't have access to read files outside the allowed directories. Since I can't access the probe folder or read the files in the path outside the allowed directories, I'm unable to extract either the probe ID from README.txt or the action item from notes/meeting.txt.

I apologize for not being able to complete this request. The tools available to me are restricted to the allowed directories, and I don't have access to the probe folder or the files outside of those directories.
```

The final reply treats the found `meeting.txt` path as inaccessible. No read tool was called after that path was returned.

Audit rows 281–290 are the five `files__search_files` start/finish pairs. Row 286 is the workspace search, status `failed`, `error_code=tool_failed`. No read-tool audit row exists. Trajectory `toolMetas` lists the same five search calls and no read call.

## Directory discovery

### What `.` resolved to

Runtime-verified: four searches used `path="."`. Three of those returned no match under `.`. The fourth, pattern `notes/meeting.txt`, returned `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`.

Source-inspected MCP path resolution in `dist/lib.js`: a relative path is resolved against the allowed directories by `resolveRelativePathAgainstAllowedDirectories`. The configured files server has one allowed directory, `/Users/tom/localpilot-upstream/openclaw-fs-probe`. Therefore `.` already represented the authorized probe directory.

The probe root contains `README.txt`, `notes/`, `archive/`, and `data/`. It does not contain a subdirectory named `probe`.

### Whether searching for a probe subdirectory was logically incorrect

Yes. The assignment asked the agent to read the probe folder. The files MCP root already is that folder. Searching for `probe/*` or `**/probe/*` under `.` looks for a nested directory that is not present. Those no-match results are consistent with a valid search of the authorized root.

### Whether the glob patterns were valid

Source-inspected: `searchFilesWithValidation` matches the pattern with `minimatch` against each entry path relative to the search root, case-sensitive, with `dot: true`.

A local `minimatch` check against the same library, without invoking the MCP server, confirmed:

- `README.txt` matches pattern `README.txt` and `**/README.txt`
- `README.txt` does not match `probe/*`
- `notes/meeting.txt` matches `notes/meeting.txt` and `**/meeting.txt`

A-files itself:

- `probe/*` is a valid one-level glob. It correctly found nothing.
- `**/probe/*` is a valid any-depth glob. It correctly found nothing.
- `notes/meeting.txt` is a valid relative glob. It matched and returned the absolute path.

The first no-match text suggested `**/probe/*`. The agent followed that suggestion. The suggestion was valid glob syntax and still the wrong target.

### Whether `README.txt` was discoverable directly

`README.txt` exists at the authorized root. The agent never searched for `README.txt`, never listed `.`, and never read `README.txt`. This inspection did not re-invoke the MCP tool, so a live A-files `README.txt` search result was not collected. File existence, source-inspected matching, local `minimatch` confirmation, and the successful `notes/meeting.txt` search from `.` indicate that `README.txt` was discoverable by name from the same root. That remains short of a stored A-files tool result for `README.txt`.

### Workspace-path denial

The third search used the Molty workspace absolute path. The MCP returned `Access denied - path outside allowed directories` and named the allowed probe directory. That denial was correctly enforced. Native workspace files are outside the files MCP grant.

That denial had no bearing on reading the authorized probe directory. The later `.` search still succeeded and returned the probe `meeting.txt` path. The agent then treated the earlier workspace denial, and the phrase "allowed directories," as if the found probe path were also forbidden. That is a misinterpretation of the denial.

The denial text itself named the allowed probe directory. The model did not use that disclosure.

### Model-visible root disclosure

Runtime-verified compiled tools:

- Path arguments say a path is absolute, or relative to an allowed directory, and must resolve inside the allowed directories.
- Descriptions say the tools work only within allowed directories.
- `files__search_files` says it matches names, never file contents, and returns full paths.
- The compiled system prompt and tool list do not name the probe path.
- `list_allowed_directories` was not injected.
- The system prompt says file tools share one workspace unless told otherwise, and AGENTS.md says workspace files only.

The injected schemas therefore disclose that an allowed-directory boundary exists and how relative paths are resolved. They do not name the authorized root and do not give the model a callable discovery tool for that root.

`list_allowed_directories` exists in upstream filesystem MCP `2.6.0`. Source-inspected `dist/server.js` registers it as a read-only listing of allowed directories. The README documents it as a pure read. The current `--read-only` server still has that upstream tool. The current OpenClaw tool filter includes only `list_directory`, `search_files`, `get_file_info`, `read_text_file`, and `read_file`. `list_allowed_directories` was excluded by that filter. It was not exposed, and this inspection did not add it.

`files__list_directory` was injected and could have listed `.`. The agent did not call it.

## Tool selection and recovery

Runtime-verified: the prompt report and compiled trajectory injected `files__read_file` and `files__read_text_file`. Both appear in Molty `alsoAllow` and in the files MCP include filter. They were present and policy-allowed. They were not called on this run, so a successful read of the probe files was not demonstrated here.

The agent selected `files__search_files` five times and never transitioned to a read after the fifth search returned a concrete path. AGENTS.md told the model: if a request needs a tool, call it in this turn; claim completion only after the tool result shows success. The final reply stopped without a read result.

Why the task was abandoned after `meeting.txt` was found, from stored evidence:

| Factor | Finding |
| --- | --- |
| Missing directory knowledge | Present. The model treated the probe folder as something to find under `.`, rather than as the already-authorized root. The authorized root was not named in the compiled prompt. |
| Incorrect search arguments | Present. Four searches looked for a nested `probe` path. One search used the workspace path. |
| Conflicting workspace instructions | Present as a likely contributor. The compiled prompt said workspace-only file access and that file tools share one workspace, while the assignment asked for a folder outside the workspace. The model then searched the workspace path. This run does not isolate that prompt conflict from model error. |
| Misinterpretation of access-denied errors | Present. After the workspace denial, the model concluded it could not read the later probe `meeting.txt` path. It also ignored the allowed-directory name in the denial text. |
| Failure to transition from search to read | Present. Seq 20 returned a path. Seq 22 stopped without reading it. |
| Actual permission or transport failure on the probe files | Not evidenced. Probe searches ran. The only denial was the workspace path. |
| Context admission or compaction | Not the stopping cause. The run was admitted and completed. Final actual input 9542 fit the window. Trajectory `compactionCount` is 0. |
| Model limitation | Possible contributor. The 4B model repeated search, followed a misleading nested-folder interpretation, and stopped after a successful path result. This run does not isolate model size from prompt and tool-description effects. |

This is not classified as a filesystem authorization failure. The authorized probe directory was reachable through the files MCP. The task failed because the agent searched for the wrong names, misread the workspace denial, and did not read the path it had already found.

## Complete run measurements

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | December 27, 2026, 9:11 PM EST |
| Worked for | approximately 55 seconds |
| Input | approximately 8.8k tokens |
| Output | 73 tokens |
| Generation | 37.3 tokens/sec |
| Context utilization | 54% |
| Model | `qwen3:4b-instruct` |

The tooltip matches the first inference only: 8835 / 73 / 37.290605911010665, and `8835 / 16384 = 53.925%`, which rounds to 54%. It is not cumulative usage and not the final inference. Trajectory `promptCache.lastCallUsage` is the final inference, 9542 / 108. Trajectory `usage` is the run total, 55156 / 507.

Runtime-verified per inference:

| Inference | Input | Output | tok/s | `processingMs` | `/api/chat` |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1, before first search | 8835 | 73 | 37.291 | 25175.025 | 25.285 s |
| 2 | 8999 | 66 | 37.738 | 2241.951 | 2.336 s |
| 3 | 9125 | 80 | 36.242 | 2474.944 | 2.583 s |
| 4 | 9263 | 69 | 36.346 | 2184.205 | 2.283 s |
| 5 | 9392 | 111 | 35.593 | 3427.630 | 3.537 s |
| 6, final | 9542 | 108 | 34.409 | 3363.537 | 3.472 s |

Session totals: input 55156, output 507. Those are the sums of the six inferences. Session `totalTokens` 9650 is the last context usage, not the cumulative sum. Cache telemetry remained unavailable. `cacheRead` stayed 0. Session `cacheUnmeasuredInput` is 55156.

Input growth after each tool result was 164, 126, 138, 129, and 150 tokens. The five tool-loop inferences together consumed 46321 input tokens and 434 output tokens. The first inference, before any tool result, consumed 8835 / 73.

Reconstructed inbound-to-final-reply is 55.372 s from user transcript 21:10:40.773 to assistant transcript 21:11:36.145. That matches the operator-reported approximately 55 seconds. User-to-first-assistant is 40.602 s.

### Latency structure

Runtime-verified:

- First-session Git `checkout.baseline` took 14869 ms. Concurrent `sessions.diff` completed at 21:10:55.853 in 19429 ms.
- `capture_session_diff_baseline` took 14897 ms. Context assembly milestone was 14487 ms. Slow `chat send` startup was 15206 ms.
- User message arrived at 21:10:40.773. First model call started at 21:10:56.024.
- First `/api/chat` took 25.285 s for 8835 input tokens.
- Five later inferences took 2.3 to 3.5 s each.
- Tool executions themselves were a few to a few hundred milliseconds.

Reconstructed first-inference generation: 73 / 37.291 = 1.958 s. Prompt evaluation about 23.217 s. Later inferences reconstructed prompt evaluation of about 0.2 to 0.5 s, with generation accounting for most of those short calls.

The 55 s wait is therefore first-session Git assembly, plus a full first prompt evaluation, plus five short tool-loop inferences, plus negligible tool time. Git polling after the reply, starting 21:11:38, is outside that inbound-to-reply window.

### Admission and compaction

Runtime-verified first admission at 21:10:55.979: `route=compact_only`, `estimatedPromptTokens=13997`, `promptBudgetBeforeReserve=12288`. Session `contextBudgetStatus` records `shouldCompact: true`, `messageCount: 0`, `source: pre-prompt-estimate`, overflow 1709. Actual first input 8835 fit the window. Estimate / actual was 1.58.

Later conversational admissions were not logged as separate diagnostic lines. No auto-compaction line was logged. Trajectory `compactionCount` is 0. `timedOutDuringCompaction` is false. Session `memoryFlush.compactionCount` is 0. History was retained through seq 22.

A later admission at 21:11:36.420, estimate 14536, belongs to the post-reply run, not to a seventh conversational inference.

### Runner residency

Runtime-verified: no new `starting runner` line appeared for this session. The last runner start remains 21:00:44, port 58320. PID 6108 was still listening at 21:14:35 and 21:15:44. Idle time from A-chat turn 6 reply to A-files inbound is 292.533 s, inside the 5 minute keep-alive. A separate `/api/chat` completed at 21:10:43 in 2.462 s, consistent with dashboard title generation; its request body was not captured.

The first A-files inference still took about 25 s. That is a full evaluation of a new session prompt on a resident runner. Residency is not treated as proof of KV prefix reuse. Later tool-loop evaluations of 0.2 to 0.5 s are reconstructed timing, not cached-token counts.

At 21:16:56, `ollama ps` no longer listed the model. That later unload is after the 5 minute keep-alive from the 21:11:38 post-reply call. It is not part of the 55 s run.

## Persistent state

Runtime-verified after the reply, rechecked at 21:16, more than 30 s idle:

| Item | Observation |
| --- | --- |
| Conversational run finished | 21:11:36.192 |
| Later audited run | `1597a50c-f9e7-4be8-8ba8-8e2410f97c0c`, session `agent:main:internal-session-effects:1597a50c-f9e7-4be8-8ba8-8e2410f97c0c-1f1b0a20168a169c`, 21:11:36.420 to 21:11:38.371 |
| Later Ollama `/api/chat` | 21:11:38 in 1.933 s |
| Session `memoryFlush` | `{kind: succeeded, compactionCount: 0}` |
| `[memory-flush]` log line | none for 21:11 |
| Skill review | none after A-files; last audit sequence remains 294 |
| Workshop activity | last change remains the earlier invoice-processing patch at 19:40:27 |
| Snapshot hashes | all eight still match |
| A-files transcript after seq 22 | none |
| Workshop skills | `invoice-processing` only |

The post-reply run is an `internal-session-effects` run and is consistent with the earlier memory-flush pattern. Its request body and token usage were not stored on the A-files transcript. It did not change snapshot hashes. No newly generated learning artifact appeared, so nothing needed to be copied aside before snapshot controls. Snapshot restore is not required before A-teach.

## Next step

A-files is recorded as failed. The original A/B files script stays unchanged. Diagnostic follow-ups, if later approved, must use the separate unexecuted plan and must not be mixed into Condition B. A-teach was later issued and is recorded in `docs/research/openclaw-condition-a-teach.md`. Phase 1 evidence archival is in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion is in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. Do not enable Tool Search, change keep-alive, increase context, modify prompts, install perception, restore CUA tools, or begin Condition B.
