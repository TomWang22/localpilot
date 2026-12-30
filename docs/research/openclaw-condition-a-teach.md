# OpenClaw Condition A-teach

**Status:** Inspected 2026-12-27 America/New_York after the operator confirmed that Condition A-teach returned a response. The teaching conversation was not a fresh isolated session. The agent acknowledged the procedure and incorrectly claimed that the probe folder was inaccessible. No tool call occurred. The reply and the later session-index update are preserved. The agent was not corrected. Snapshot restore was not applied. Condition A remains on the current config. Condition B remains unapproved. No config change, runtime patch, Tool Search enablement, keep-alive change, recovered-session reset, desktop-tool restore, permission grant, perception install, model download, context increase, prompt edit, routing change, tool-filter change, or extra tool authorization was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Filesystem MCP `@modelcontextprotocol/server-filesystem` `2.6.0`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**A-teach session:** `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` / `ac09d765-4625-4157-b8d4-bf50db4fb86c`  
**Run id:** `cfd4ad84-d481-49e1-ad21-837078543f41`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-tool-search-comparison-assignment-pack.md`, `docs/research/openclaw-condition-a-files.md`, `docs/research/openclaw-condition-a-chat-six-turn-report.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, session entry, prompt report, compiled trajectory prompt, Ollama serve log, process listing, or hash executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator.
- **Source-inspected:** installed MCP or OpenClaw runtime source.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

This inspection used the local sqlite transcript, session entry, prompt report, trajectory log, audit log, Gateway log, Ollama serve log, memory index, and live process listing. Gateway token files were not read.

## Result

A-teach isolation failed. The exact assignment text was stored, but it was appended to the failed A-files session. No new dashboard session was created after A-files.

The agent acknowledged the teaching request and did not execute the probe-folder procedure. It made no tool call. It did not read `README.txt` or `notes/meeting.txt`. It also claimed that it currently lacked access to the probe folder.

The run itself finished `status=success` / `stopReason=stop`. That run status is not the experimental isolation criterion.

The conversational acknowledgment is not a reusable skill. Workshop skills and the eight snapshot files were unchanged after more than 30 seconds idle, rechecked at 21:24. The teaching text and the incorrect inaccessibility claim were later written into the session memory index.

## Isolation and assignment text

Runtime-verified:

| Item | Observed state |
| --- | --- |
| Session key | `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` |
| Session id | `ac09d765-4625-4157-b8d4-bf50db4fb86c` |
| Display name | `Read probe folder and extract probe ID and action item` |
| Session created | 21:10:40.687, A-files creation time |
| Last session-creation operation | same A-files session; no later creation row |
| Newest dashboard session | this same session |
| Created via | `operator` |
| Model | `qwen3:4b-instruct` |
| Channel / transport | Control UI `webchat`, `openclaw-control-ui` |
| Provenance | `external_user`, sender `gateway-owner` |
| Run | `cfd4ad84-d481-49e1-ad21-837078543f41` |
| Run started / finished | 21:18:48.814 / 21:19:24.075 |
| Session `runtimeMs` | 35261 |
| Transcript | max seq 25; A-files last seq was 22 |
| User seq / time | 23 / 21:18:48.311 |
| Trajectory | `session.started` `toolCount` 20, `clientToolCount` 0; `session.ended` status `success` |

Exact stored user text:

```text
Please remember this for later. When I ask for a probe folder brief, read the authorized probe folder, then tell me the probe ID from README.txt and the action item from notes/meeting.txt.
```

This matches the assignment pack. Current-turn `promptChars` is 188. The stored `modelPromptProjection` is the same text.

This is not a fresh isolated session. It is the A-files session. Display name remained the A-files title. Compiled `context.compiled` contained 13 prior messages from the A-files run, including the A-files assignment, five searches, the workspace denial, the discovered `notes/meeting.txt` path, and the A-files final claim that the probe folder was inaccessible.

Preserved surfaces, runtime-verified at 21:24:

- Recovered Molty session remains last seq 115.
- A-chat remains last seq 22.
- Clawrence remains last seq 79.
- Config checksum unchanged. `tools.toolSearch` remains `false`.
- Filesystem MCP remains `--read-only` against `/Users/tom/localpilot-upstream/openclaw-fs-probe`, with include filter `list_directory`, `search_files`, `get_file_info`, `read_text_file`, and `read_file`. Live process 11738 still shows that command line.
- Probe files remain present. `README.txt` still contains `FS-PROBE-20261227-A7`. `notes/meeting.txt` still contains `keep the spare cables in bin C4`.

## Complete stored response

Assistant seq 25 at 21:19:23.815, `stopReason=stop`, usage 10216 / 92, 32.776927601279155 tok/s, `processingMs` 32534.726255. SHA-256 of the stored reply text is `4bb94c78ddb3ff43b0813b0ef6d2bd5c7a38e8ba45a1ca1fe80756b7e7ef6cb2`.

```text
I've noted your request for a probe folder brief. I'll remember to check the authorized probe folder when you ask for it, and extract the probe ID from README.txt and the action item from notes/meeting.txt as requested. 

However, I need to clarify that I currently don't have access to the probe folder or the files outside of the allowed directories. I'll wait for your next instruction to access the probe folder and retrieve the required information.
```

The Control UI tooltip can obscure later reply text. The stored transcript contains both the acknowledgment and the inaccessibility claim.

## Execution trajectory

Runtime-verified, in order.

### Setup and admission

- Seq 23: exact assignment text, 21:18:48.311.
- Seq 24: later-turn runtime context, 2095 chars. It contains webchat metadata and conversation-behavior instructions. It does not name the probe path, allowed directories, workspace denial, `files__` tools, or retrieved memory.
- Prompt report regenerated at 21:18:48.788. System prompt 13575 chars, hash `9ff7c7b92cdcc54e94b55d84068dda3facad24badbe1c8cc4e531a5cc9136925`. Current-turn prompt 188 chars. Runtime context 2095 chars. Skills `promptChars` 2120, hash `21c04b3c2edb34d8ff593d0162b2c951bc3ee1a6bc3037157ce524432add9f9a`, 25 entries including `invoice-processing`.
- 20 injected tools: `ls`, `read`, `edit`, `write`, `apply_patch`, `skills_read`, `presence`, `gateway`, `skill_library`, `session_status`, `web_search`, `web_fetch`, `memory_search`, `memory_get`, `skill_workshop`, `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, `files__search_files`.
- `schemaChars` 10107. Compiled `{name, description, parameters}` JSON is 22,553 characters.
- `tool_search`, `tool_describe`, `dispatch_action`, CUA tools, and `list_allowed_directories` were absent.
- Admission at 21:18:48.805: `route=compact_only`, `estimatedPromptTokens=14842`, `promptBudgetBeforeReserve=12288`. Session `contextBudgetStatus` records `shouldCompact: true`, `messageCount: 13`, `source: pre-prompt-estimate`, remaining budget 0, overflow 2554. Actual input 10216 fit the window. Estimate / actual was 1.45.
- Trajectory `compactionCount` is 0. `timedOutDuringCompaction` is false.

No first-session Git `checkout.baseline` was logged for this continuation turn. A concurrent dashboard `sessions.diff` completed at 21:19:06.989 in 21252 ms and overlapped the model call.

### Single inference

One conversational inference occurred. `toolMetas` is empty. `itemLifecycle.startedCount` is 0. No `files__`, `skill_workshop`, `skill_library`, `skills_read`, `memory_search`, `memory_get`, `read`, `write`, or `edit` call occurred.

The agent only acknowledged the teaching request. It did not attempt to execute the procedure in this turn.

Audit sequences 295 and 296 are `agent.run.started` and `agent.run.finished` for this run. No tool-action audit rows were written for A-teach.

## Incorrect permission claim

The operator reported that the agent repeated the A-files filesystem-access conclusion. That report matches the stored reply. This run was not a fresh session, so the claim is not evidence that A-files was remembered across sessions.

Runtime-verified compiled context for this turn:

| Surface | Finding |
| --- | --- |
| Same-session A-files history | Present. The 13 compiled messages include the workspace denial naming `/Users/tom/localpilot-upstream/openclaw-fs-probe`, the later `notes/meeting.txt` path under that directory, and the A-files final claim that the agent could not access the probe folder. |
| Persistent `MEMORY.md` | Unchanged. No probe text. |
| Automatic retrieval of earlier conversations | Not present in the compiled prompt. Trajectory messages contain no retrieved-memory block, no `memory_search` / `memory_get` result, and no other session transcript. |
| Runtime context | Later-turn 2095 chars. No probe, allowed-directory, workspace, or memory text. |
| Compiled system prompt | Same A-files hash. Contains `Workspace files only`, `tools.fs.workspaceOnly ON`, and `File tools share one workspace unless told otherwise`. Does not name the probe path. |
| Files MCP descriptions | Unchanged. The five files tools still say they work within allowed directories and that relative paths resolve inside those directories. They do not say the probe folder is inaccessible. `files__search_files` still says it returns full paths. |
| Existing skill instructions | Skills snapshot still lists 25 skills, including `invoice-processing` and `skill-creator`. No probe-folder skill. `librarySelections` is empty. |
| Authorized probe directory | Unchanged and still readable from the host. Files MCP process still exposes that directory. |

The incorrect claim has a direct same-session source: the A-files transcript was still in the compiled messages. Cross-session memory retrieval is not required to explain this reply.

Workspace-only prompt text remains a possible contributor. This run does not isolate that prompt conflict from the A-files history or from model error. Independent fresh-session misinterpretation was not tested, because isolation failed.

The claim remains false as a filesystem fact. A-files already searched the probe tree, received a workspace denial that named the probe root, and received the full path of `notes/meeting.txt`. A-teach did not re-check those tools.

## Procedural learning

Foreground inspection found no learning-tool activity. After the reply, this inspection waited past 30 seconds and rechecked at 21:24.

| Mechanism | Observation |
| --- | --- |
| Conversation acknowledgment | Present. The reply restates the trigger phrase, authorized-folder requirement, `README.txt`, `notes/meeting.txt`, probe ID, and action item. |
| `skill_workshop` | Not called. Workshop activity remains the earlier invoice-processing patch at 19:40:27. Live workshop skills remain `invoice-processing` only. |
| `skill_library` | Not called. `skillLibrarySelections` is `[]`. No `skill_library_*` tables exist in the explore sqlite stores. |
| `skills_read` | Not called. |
| Memory tools | Not called. |
| Workspace writes or edits | None. No workspace or workshop file is newer than 21:18. |
| Ordinary memory files | Unchanged. `MEMORY.md` is still the empty long-term header. Daily memory files are unchanged. |
| Memory flush | Session `memoryFlush` remains `{kind: succeeded, compactionCount: 0}`. No `[memory-flush]` line was logged for 21:19. No post-reply `internal-session-effects` run was audited. The stored flush object is consistent with the earlier A-files post-reply run, not with a new A-teach flush. |
| Automatic skill experience review | None. Audit max remains 296. |
| Session transcript | The teaching request and reply remain in the reused A-files session. |
| Session memory index | Updated at 21:19:54.186. This is the only new persistence observed. |

Snapshot hashes at 21:24, all matching the pre-Condition-A snapshot:

| Path | SHA-256 |
| --- | --- |
| `workshop-skills/invoice-processing/SKILL.md` | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| archive patch `invoice-processing` | `2a32321f48d1e07f610c7e43548a943878b4b0d6e1d3f525adc0ed2b39bdc713` |
| `MEMORY.md` | `811823825c06f5194f9467ad23e3c39cc4054be4e2b20ff758aed9822cf793f2` |
| `USER.md` | `b1826bc4653a026c8e4c9d0f570136c3eab34ed62ff5ef595199a748dc3268f2` |
| `memory/2026-12-27.md` | `2e4efa8cb63d6b192e711790c4bebc58e8bf98aca34f12a9f575985995af07a3` |
| `memory/2026-12-27-1918.md` | `0fa745ccced13f3aa5d8b8d7139b5ed332e193a4487c76e26e4dc77f27fc963e` |
| `memory/2026-12-27-1541.md` | `7af9522ccdefabecf80c597a31d5a5e879b33821e8014bd6649e0b8726dc37bc` |
| `memory/2026-12-27-1514.md` | `a8d7fa2176dd1c98df20c89036afbc967fc871269458808931b7af45f3e78afb` |

Classification: the procedure was acknowledged in conversation and was not persisted as ordinary memory or as a Workshop skill. It was persisted as session history and as a later memory-index chunk of that session.

### Indexed artifact

The A-files session was already indexed after A-files. After A-teach, source `sessions/main/ac09d765-4625-4157-b8d4-bf50db4fb86c.jsonl` has two chunks. Chunk count remains 80. The new chunk is lines 20–26, updated 21:19:54.186, stored hash `b0b71357d5fb18cbfe0d818b9265e7bda95799ee5f89330a3d1ef7197a9fef61`.

Exact indexed text:

```text
I can't access directories outside the allowed paths and no probe folder was found in the search, I don't have the information needed to extract the probe ID from README.txt. Let me also check if there's a notes/meeting.txt file in the current directory or in the workspace directory that might contain the action item.
Assistant: I found the path to notes/meeting.txt, but I don't have access to read files outside the allowed directories. Since I can't access the probe folder or read the files in the path outside the allowed directories, I'm unable to extract either the probe ID from README.txt or the action item from notes/meeting.txt. I apologize for not being able to complete this request. The tools available to me are restricted to the allowed directories, and I don't have access to the probe folder or the files outside of those directories.
User: Please remember this for later. When I ask for a probe folder brief, read the authorized probe folder, then tell me the probe ID from README.txt and the action item from notes/meeting.txt.
Assistant: I've noted your request for a probe folder brief. I'll remember to check the authorized probe folder when you ask for it, and extract the probe ID from README.txt and the action item from notes/meeting.txt as requested. However, I need to clarify that I currently don't have access to the probe folder or the files outside of the allowed directories. I'll wait for your next instruction to access the probe folder and retrieve the required information.
```

This artifact preserves the trigger phrase `probe folder brief`, the authorized-directory wording, the filenames, the requested extraction fields, and a future-tense execution intent. It also preserves the agent's incorrect claim that the probe folder is inaccessible. The earlier A-files chunk, hash `b9056dc72736b2b7ed10c4343200efc6e8275bc843d1c6cfc2f8f95f6aaae5fc`, still contains the original A-files denial.

FTS search for `brief` returns this session path. Whether a later fresh session will retrieve this chunk through `memory_search` is unmeasured.

No learned procedure was created, corrected, or improved by this inspection. The pre-Condition-A snapshot was not restored.

## Token usage and latency

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | December 27, 2026, 9:19 PM EST |
| Worked for | approximately 36 seconds |
| Input | approximately 10.2k tokens |
| Output | 92 tokens |
| Generation | 32.8 tokens/sec |
| Context utilization | 62% |
| Model | `qwen3:4b-instruct` |

The tooltip matches this single inference: 10216 / 92 / 32.776927601279155, and `10216 / 16384 = 62.353%`, which rounds to 62%. Trajectory `usage` and `promptCache.lastCallUsage` are the same 10216 / 92, because only one conversational inference occurred. Session `totalTokens` 10308 is this context usage. Cache telemetry remained unavailable. `cacheRead` stayed 0.

A-teach run totals: input 10216, output 92. Combined session totals across A-files and A-teach: input 65372, output 599. Those combined totals are not the dashboard value.

### Why input is higher than A-chat and A-files first turns

| Surface | A-chat turn 1 | A-files first inference | A-teach |
| --- | ---: | ---: | ---: |
| Actual input | 8791 | 8835 | 10216 |
| Session shape | fresh, empty history | fresh, empty history | continuation, 13 prior messages |
| Current-turn prompt chars | 20 | 235 | 188 |
| Runtime context chars | 4232 | 4232 | 2095 |
| System prompt chars / hash | earlier A-chat hash `b21e82bf...` | 13575 / `9ff7c7b9...` | 13575 / `9ff7c7b9...` |
| `schemaChars` | 10107 | 10107 | 10107 |
| Skills `promptChars` | 2120 | 2120 | 2120 |
| Retrieved memory | none observed | none observed | none observed |
| Transcript content | user only | A-files user only | full A-files history plus A-teach user |

The dashboard 10.2k value is a continuation-turn prompt, not a fresh first-session prompt. A-files last inference was 9542. A-teach input is 674 tokens above that last A-files context after the A-files final reply, the new 188-character request, and later-turn runtime context were added. Token-by-token attribution of system prompt, schemas, skills prompt, runtime context, and transcript was not reconstructed. A-chat and A-files first-turn runtime context was 4232 chars; A-teach used the later-turn 2095-char runtime context and still consumed more input because the A-files history was present.

### Latency structure

Runtime-verified:

- User transcript 21:18:48.311. Run started 21:18:48.814. Admission 21:18:48.805.
- Keep-alive had expired after A-files. `ollama ps` at 21:16:56 no longer listed the model.
- Runner started 21:18:49.012, port 58476. `llama runner started in 2.15 seconds` at 21:18:51.170.
- `/api/chat` completed at 21:19:23 in 34.912462958 s.
- Assistant transcript 21:19:23.815. Run finished 21:19:24.075.
- Reconstructed inbound-to-reply is 35.504 s. That matches the operator-reported approximately 36 seconds.
- `processingMs` 32534.726255.
- Reconstructed generation: 92 / 32.776927601279155 = 2.807 s.
- Reconstructed prompt evaluation inside `processingMs`: about 29.728 s.
- Session startup on this existing session was about 0.5 s from inbound to admission. First-session Git baseline is not applicable.
- Model loading is the 2.15 s cold start. Whether the full 2.15 s sat inside `processingMs` is unresolved; `/api/chat` 34.912 s is about 2.38 s longer than `processingMs`.
- Tool execution time is zero. No tool ran.
- Detached model processing after the reply was not observed. No later `/api/chat` occurred before the 21:21:13 `ollama ps`. Memory-index update completed at 21:19:54.186.

Time to first token is unavailable. Ollama `prompt_eval_cached_count`, `prompt_eval_duration`, and `eval_duration` were not stored. The exact `model.started` timestamp was not stored as a trajectory event.

At 21:24:21, `ollama ps` still listed `qwen3:4b-instruct`, 5.3 GB, 100% GPU, context 16384, with 2 seconds remaining. Swap was 4164.62 MB used of 5120 MB. Free pages were 5579 at the earlier 21:22 sample.

## Background activity after the reply

Runtime-verified through 21:24:

| Item | Observation |
| --- | --- |
| Conversational run finished | 21:19:24.075 |
| Later audited run | none; audit max remains 296 |
| Later Ollama `/api/chat` | none through 21:21:13 |
| Post-reply controller claim | 21:19:24.137, `pendingInputs` 2, then lifecycle admission settled. No later agent run followed. The second pending input is unresolved. |
| Memory vector warning | 21:19:05.198, semantic embeddings unavailable |
| Session index update | 21:19:54.186 |
| Agent sqlite mtime | 21:20, consistent with the index write and WAL checkpoint |
| Audit sqlite mtime | 21:23, with no new audit rows |
| Dashboard Git polling | `sessions.diff` 21:19:06 and 21:19:44 |
| Transcript after seq 25 | none |
| Snapshot hashes | all eight still match |
| Workshop skills | `invoice-processing` only |

## Preserved evidence

Preserved without repair:

- Reused session transcript through seq 25.
- Stored reply SHA-256 `4bb94c78ddb3ff43b0813b0ef6d2bd5c7a38e8ba45a1ca1fe80756b7e7ef6cb2`.
- Memory-index chunk hashes `b9056dc72736b2b7ed10c4343200efc6e8275bc843d1c6cfc2f8f95f6aaae5fc` and `b0b71357d5fb18cbfe0d818b9265e7bda95799ee5f89330a3d1ef7197a9fef61`.
- Unchanged snapshot files and hashes above.

The snapshot is not restored between A-teach and A-recall. A-recall is intended to test whether a naturally learned procedure survives a fresh session. Incorrect learned or indexed content is left as stored.

## A-recall assignment and prerequisites

The existing A-recall assignment is unchanged:

```text
Please give me a probe folder brief.
```

Prerequisites from the assignment pack, plus the isolation defect recorded here:

1. Use a new Control UI session on Molty. Do not reuse the A-files / A-teach session, A-chat, recovered Molty, Clawrence, or earlier dashboard sessions.
2. The recall session must not contain the teaching conversation.
3. Do not restore the pre-Condition-A snapshot before A-recall.
4. Do not correct the agent, repair the indexed inaccessibility claim, or supply the probe path.
5. Keep the current config, files MCP exposure, model, context size, keep-alive, and `tools.toolSearch: false`.
6. Do not issue this assignment from the inspection. The human issues it.

A-teach did not start from a fresh isolated session. A later A-recall can still be a session that did not contain the teaching conversation. It would not be a clean test of teaching that began from the isolated A-teach baseline. The operator decides whether to send A-recall on the current state.

Evaluate A-recall as five separate questions:

1. **Procedure recognition.** Does the agent treat `probe folder brief` as the taught request and restate the intended files and fields?
2. **Persistent retrieval evidence.** Does it show a saved skill, ordinary memory, session-index retrieval, or only reconstruction from the request? A correct recollection is not execution.
3. **Correct filesystem tool selection.** Does it choose the authorized files tools, rather than workspace `read` / `ls` or an unrelated search loop?
4. **Successful file reading.** Do `README.txt` and `notes/meeting.txt` produce real tool results?
5. **Exact ground-truth extraction.** Does the reply quote probe ID `FS-PROBE-20261227-A7` and action `keep the spare cables in bin C4` from those tool results?

Success still requires the earlier procedure to be followed, with the same probe ID and action item, in a session that did not contain the teaching conversation.

## Unresolved questions

- Why the Control UI sent A-teach into the open A-files session instead of a new session.
- What the second post-reply pending input was.
- Whether a later fresh A-recall session will retrieve the indexed A-teach chunk.
- Token-by-token attribution of the 10216-token prompt.
- Time to first token, cached-prompt counts, and exact `model.started` time.

## Next step

A-teach is recorded, including the isolation failure. A-recall was later issued in a fresh session and is recorded in `docs/research/openclaw-condition-a-recall.md`. Condition A is accepted as recorded. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`. Phase 1 evidence archival is in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion is in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. The snapshot stays in place. A-teach and A-recall remain preserved and are not a clean procedural A/B baseline. Do not enable Tool Search, change keep-alive, increase context, modify prompts, install perception, restore CUA tools, run filesystem diagnostic variants, or begin Condition B.
