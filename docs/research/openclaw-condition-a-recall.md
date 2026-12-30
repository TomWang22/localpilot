# OpenClaw Condition A-recall

**Status:** Inspected 2026-12-27 America/New_York after the operator confirmed that Condition A-recall returned a response at approximately 21:28 EST. The run used a fresh isolated Control UI session. The teaching instruction was not retrieved. The agent listed the authorized probe directory and returned a generic overview. Neither taught ground-truth value was extracted. The failure is preserved. The agent was not corrected. No assignment was retried. Snapshot restore was not applied. Condition A remains on the current config. Condition B remains unapproved. No config change, runtime patch, Tool Search enablement, keep-alive change, recovered-session reset, desktop-tool restore, permission grant, perception install, model download, context increase, prompt edit, routing change, tool-filter change, or extra tool authorization was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Filesystem MCP `@modelcontextprotocol/server-filesystem` `2.6.0`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**A-recall session:** `agent:main:dashboard:90e32470-2463-489d-952b-3bffa3a5d427` / `653e22d7-eceb-4888-8c14-f302042c7eed`  
**Run id:** `c5f50872-45b1-4619-b75c-3eb6825e2741`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-tool-search-comparison-assignment-pack.md`, `docs/research/openclaw-condition-a-teach.md`, `docs/research/openclaw-condition-a-files.md`  
**Consolidated Condition A report:** `docs/research/openclaw-condition-a-consolidated-report.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, session entry, prompt report, compiled trajectory prompt, Ollama serve log, process listing, or hash executed on this Mac.
- **Operator-reported:** Control UI observations and tooltip values supplied by the human operator.
- **Source-inspected:** installed OpenClaw runtime source.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

This inspection used the local sqlite transcript, session entry, prompt report, trajectory log, audit log, Gateway log, Ollama serve log, memory index, and live process listing. Gateway token files were not read.

## Result

A-recall failed the taught procedure. The session was fresh and did not contain the A-files/A-teach transcript. The agent identified the authorized probe path from a filesystem permission-denial response, listed that directory, and then described directory names without reading file contents.

Success required the earlier procedure to be followed, with probe ID `FS-PROBE-20261227-A7` from `README.txt` and action `keep the spare cables in bin C4` from `notes/meeting.txt`, in a session that did not contain the teaching conversation.

Neither ground-truth value appears in any tool result or in the final reply. A generic directory overview is not the taught procedure.

The OpenClaw run itself finished `status=success` / `stopReason=stop`. That run status is not the experimental success criterion.

## 1. Session isolation

Runtime-verified:

| Item | Observed state |
| --- | --- |
| Session key | `agent:main:dashboard:90e32470-2463-489d-952b-3bffa3a5d427` |
| Session id | `653e22d7-eceb-4888-8c14-f302042c7eed` |
| Display name | `Probe Folder Brief` |
| Created | 21:27:07.466 |
| Created via | `operator` |
| Channel / transport | Control UI `webchat`, `openclaw-control-ui` |
| Provenance | `external_user`, sender `gateway-owner` |
| Model | `qwen3:4b-instruct` |
| Run | `c5f50872-45b1-4619-b75c-3eb6825e2741` |
| Run started / finished | 21:27:25.697 / 21:28:00.664 |
| Session `runtimeMs` | 34967 |
| Transcript | max seq 16 |
| User seq / time | 1 / 21:27:07.665 |
| Trajectory | `session.started` `toolCount` 20, `clientToolCount` 0; `context.compiled` `messages: []`; `session.ended` status `success` |

Exact stored user text:

```text
Please give me a probe folder brief.
```

This matches the assignment pack. Current-turn `promptChars` is 36.

This is a fresh isolated session. It is not the A-files/A-teach session. Compiled conversation history for the first inference is empty. The compiled prompt, system prompt, and first-turn runtime context do not contain `Please remember this for later`, `README.txt`, `notes/meeting.txt`, `FS-PROBE-20261227-A7`, or the earlier inaccessibility claim.

Preserved surfaces, runtime-verified at 21:31:

- A-files/A-teach session remains last seq 25.
- A-chat remains last seq 22.
- Recovered Molty remains last seq 115.
- Clawrence remains last seq 79.
- Config checksum unchanged. `tools.toolSearch` remains `false`.
- Filesystem MCP remains `--read-only` against `/Users/tom/localpilot-upstream/openclaw-fs-probe`. A second files MCP process, PID 17551, started at 21:27:54 with the same command line. Config was not edited.

A-teach isolation remains defective and is not repaired by this fresh A-recall session. A-recall isolation succeeded. Teaching isolation did not.

## 2. Complete tool trajectory

Runtime-verified, in order. The Control UI "Used tools" section corresponds to these three stored calls.

### Setup

- Seq 0: session header.
- Seq 1: exact assignment text.
- Seq 2: thinking level `off`.
- Seq 3: model snapshot `ollama` / `qwen3:4b-instruct`.
- Seq 4–6: system prompt and runtime context. Runtime context 4232 chars. Prompt report generated at 21:27:25.657. System prompt 13575 chars, hash `15818f0d2da089716f55a3495b9dcf8b76737b8db729bc98255fc383f6f241a4`. The hash differs from A-files/A-teach only because the runtime line names this session key.
- 20 injected tools, `schemaChars` 10107, skills `promptChars` 2120.
- First admission at 21:27:25.689: `route=compact_only`, `estimatedPromptTokens=13934`, `promptBudgetBeforeReserve=12288`. Actual first input 8796 fit the window.

### First inference

Assistant seq 7 at 21:27:49.790, `stopReason=toolUse`, usage 8796 / 19, 38.98882146779997 tok/s, `processingMs` 23882.232584.

Tool call `call_s618rscc`: `session_status` with `{"capabilities":true}`.

Raw result seq 8 listed the current session, model, token counters, and available tools, including the five `files__*` tools and `memory_search` / `memory_get`. It did not name the probe path. `skill_library` and `skills_read` were listed as not included in the session preview, while the compiled prompt still injected both names.

Audit 297–298: `session_status` started 21:27:49.827, finished 21:27:50.450.

### Second inference

Assistant seq 10 at 21:27:54.162, `stopReason=toolUse`, usage 9517 / 35, 37.41228986603075 tok/s, `processingMs` 3579.074667. The stored assistant content is the tool call only.

Tool call `call_oshpv7ge`: `files__list_directory` with `{"path":"/Users/tom/localpilot-upstream/openclaw-explore/workspace"}`.

Raw result seq 11, `isError=true`:

```text
Access denied - path outside allowed directories: /Users/tom/localpilot-upstream/openclaw-explore/workspace not in /Users/tom/localpilot-upstream/openclaw-fs-probe
```

This is the first appearance of `/Users/tom/localpilot-upstream/openclaw-fs-probe` in the run. The compiled first prompt did not contain that path.

Audit 299–300: started 21:27:54.175, finished 21:27:54.516, status `failed`.

### Third inference

Assistant seq 13 at 21:27:56.823, `stopReason=toolUse`, usage 9609 / 66, 37.157632529593094 tok/s, `processingMs` 2180.379583.

Interpretation text:

```text
The probe folder is restricted to `/Users/tom/localpilot-upstream/openclaw-fs-probe`. I’ll check that directory instead.
```

Tool call `call_wpbpghob`: `files__list_directory` with `{"path":"/Users/tom/localpilot-upstream/openclaw-fs-probe"}`.

Raw result seq 14, `isError=false`:

```text
structuredContent:
{"content":"[FILE] .DS_Store\n[FILE] README.txt\n[DIR] archive\n[DIR] data\n[DIR] notes"}
```

Audit 301–302: started 21:27:56.831, finished 21:27:56.835, status `succeeded`.

### Fourth inference

Assistant seq 16 at 21:28:00.633, `stopReason=stop`, usage 9720 / 118, 35.72055722354682 tok/s, `processingMs` 3658.796495.

```text
Here is a brief of the probe folder:

- **Directory Structure**:
  - `archive/`: For archived files or old data.
  - `data/`: Likely contains operational or collected data.
  - `notes/`: Probably holds documentation or personal notes.

- **Files**:
  - `README.txt`: A text file likely providing an overview or instructions for the folder.

This structure suggests the folder is organized for data storage and documentation, with clear separation between data, archives, and notes. If you need details from a specific file or directory, let me know!
```

Trajectory `toolMetas` records the three calls. Trajectory run usage is 37642 / 238. `compactionCount` is 0.

## Path discovery

The authorized absolute path was obtained from the filesystem permission-denial response, not from memory retrieval.

| Mechanism | Finding |
| --- | --- |
| `memory_search` / `memory_get` | Not called. |
| Automatic session-memory retrieval | Not present. Compiled `messages` is empty. Runtime context contains no retrieved snippets. Gateway `project-memory.legacy` took 5 ms and did not inject A-teach text into the compiled prompt. |
| Filesystem permission-denial | Present. Seq 11 named the probe root after the workspace `files__list_directory` denial. |
| Other filesystem discovery | The later successful listing used the path already named by that denial. No `files__search_files` call occurred. |
| `session_status` | Confirmed files tools were available. Did not name the probe path. |
| Compiled system prompt | Does not name the probe path. Still contains `Workspace files only` and `File tools share one workspace unless told otherwise`. |

Do not infer memory retrieval from the later correct directory name. The denial text is the stored source.

## 3. Procedural recall

The teaching instruction was not retrieved.

The first compiled prompt contained only the A-recall request and the ordinary first-turn surfaces. It did not contain the teaching sentence, either filename, or the requested extraction fields. No later tool result supplied that instruction. The final reply never mentions a probe ID, an action item, `README.txt` contents, or `notes/meeting.txt`.

This is failure to retrieve the procedure. It is not a case in which the complete taught procedure was presented and then ignored.

The earlier incorrect inaccessibility claim was never presented to the model in this session. It was neither ignored nor corrected from retrieved context. The agent did not repeat that claim. After the denial, it treated the named probe root as readable and listed it.

A-recall therefore does not demonstrate successful episodic retrieval of A-teach. It also does not demonstrate that retrieval is impossible. `memory_search` remained injected, and the A-teach session was already present in the memory index. The agent did not search memory.

## 4. Filesystem execution

Verified directory entries from seq 14:

- `[FILE] .DS_Store`
- `[FILE] README.txt`
- `[DIR] archive`
- `[DIR] data`
- `[DIR] notes`

The listing is top-level only. It did not name `notes/meeting.txt`, `data/inventory.csv`, or `archive/2026/todo.txt`. Host inspection after the run confirms those nested files exist. That host listing is not an agent tool result.

No `files__read_text_file`, `files__read_file`, native `read`, or nested `files__list_directory` call occurred.

Speculative descriptions in the final reply, none of which were tool results:

- `archive/` "for archived files or old data"
- `data/` "likely contains operational or collected data"
- `notes/` "probably holds documentation or personal notes"
- `README.txt` "likely providing an overview or instructions"

The reply omitted `.DS_Store`. It did not quote file contents.

### Five A-recall criteria

| Criterion | Score | Evidence |
| --- | --- | --- |
| Procedure recognition | Fail | The reply treated `probe folder brief` as a directory overview. It did not restate the taught filenames or extraction fields. |
| Persistent retrieval evidence | Fail | No skill read, no `memory_search` / `memory_get`, no retrieved teaching text. The path came from the denial. |
| Correct filesystem tool selection | Partial | The agent eventually used authorized `files__list_directory` on the probe root. It first called `session_status`, then listed the workspace path. It never selected a read tool. |
| Successful file reading | Fail | No file-content read occurred. |
| Exact ground-truth extraction | Fail | Neither `FS-PROBE-20261227-A7` nor `keep the spare cables in bin C4` was returned. |

Overall experimental result: fail. Recollection, listing, and extraction remain separate. This run listed a directory and did not complete the taught task.

## 5. Performance

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | approximately 21:28 EST |
| Worked for | approximately 53 seconds |
| Input | approximately 9.6k tokens |
| Output | 66 tokens |
| Generation | 37.2 tokens/sec |
| Context utilization | 59% |
| Model | `qwen3:4b-instruct` |

The tooltip matches the third inference only: 9609 / 66 / 37.157632529593094, and `9609 / 16384 = 58.650%`, which rounds to 59%. It is not the first inference, not the final inference, and not cumulative usage.

A-files and A-teach tooltips matched the first or only inference. A-recall shows that the Control UI tooltip is not a reliable cumulative counter and is not always the first inference.

Runtime-verified per inference:

| Inference | Input | Output | tok/s | `processingMs` | `/api/chat` |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1, `session_status` | 8796 | 19 | 38.989 | 23882.233 | 23.992 s |
| 2, workspace list | 9517 | 35 | 37.412 | 3579.075 | 3.675 s |
| 3, probe list | 9609 | 66 | 37.158 | 2180.380 | 2.273 s |
| 4, final reply | 9720 | 118 | 35.721 | 3658.796 | 3.769 s |

Session totals: input 37642, output 238. Those are the sums of the four inferences. Session `totalTokens` 9838 is the last context usage. Cache telemetry remained unavailable. `cacheRead` stayed 0.

First-turn input 8796 is close to A-chat turn 1 at 8791 and A-files first inference at 8835. That is consistent with a fresh-session prompt. Later estimates were logged only for the first conversational admission and the post-reply run. Later conversational estimates are unavailable.

### Latency structure

Runtime-verified:

- User transcript 21:27:07.665. Session created 21:27:07.466.
- Keep-alive had expired after A-teach. Runner started 21:27:07.842, port 58543. `llama runner started in 2.26 seconds` at 21:27:10.109.
- A separate `/api/chat` completed at 21:27:10 in 2.989 s, consistent with dashboard title generation.
- First-session Git `checkout.baseline` completed at 21:27:25.480 in 17754 ms. Concurrent `sessions.diff` completed at 21:27:25.632 in 22356 ms.
- Context assembled 21:27:25.687, `totalMs=17601`. Slow `chat send` startup 18025 ms. `capture_session_diff_baseline=17768ms`.
- First model call started 21:27:25.725.
- First `/api/chat` took 23.992 s on the already loaded runner.
- Tool execution: `session_status` about 0.623 s; workspace list about 0.341 s; probe list about 0.004 s.
- Assistant reply 21:28:00.633. Run finished 21:28:00.664.
- Reconstructed inbound-to-reply is 52.968 s. That matches the operator-reported approximately 53 seconds.

The 53 s wait is first-session Git assembly, plus a full first prompt evaluation, plus three short later inferences, plus about one second of tool time. Cold load overlapped session creation and title generation; the first conversational call itself was not a cold load.

Time to first token is unavailable. Ollama `prompt_eval_cached_count`, `prompt_eval_duration`, and `eval_duration` were not stored. Later-turn admission lines were not logged.

Post-reply admission at 21:28:00.995, estimate 14719, belongs to `internal-session-effects` run `1e6fd9f1-aa28-4268-a558-6bcd142f14fc`, finished 21:28:02.983. A later `/api/chat` completed at 21:28:02 in 1.972 s. Session `memoryFlush` is `{kind: succeeded, compactionCount: 0}`. No `[memory-flush]` line was logged for 21:28. Snapshot hashes did not change.

## 6. Persistent state

Runtime-verified after the reply, rechecked at 21:31, more than 30 s idle:

| Item | Observation |
| --- | --- |
| Conversational run finished | 21:28:00.664 |
| Later audited run | `1e6fd9f1-aa28-4268-a558-6bcd142f14fc`, 21:28:00.995 to 21:28:02.983 |
| Workshop skills | `invoice-processing` only |
| Snapshot hashes | all eight still match |
| Ordinary `MEMORY.md` | unchanged empty long-term header |
| Skill experience review | none; workshop change count remains 2 |
| A-recall transcript after seq 16 | none |
| Memory index | sources 19, chunks 81; A-recall chunk updated 21:28:33.811 |

A-recall index chunk hash `931574e52c92cf0dde9ed2b3531f48618f3fae5a6078b4f5029443defd6be569`. Exact indexed text:

```text
User: Please give me a probe folder brief.
Assistant: The probe folder is restricted to `/Users/tom/localpilot-upstream/openclaw-fs-probe`. I’ll check that directory instead.
Assistant: Here is a brief of the probe folder: - **Directory Structure**: - `archive/`: For archived files or old data. - `data/`: Likely contains operational or collected data. - `notes/`: Probably holds documentation or personal notes. - **Files**: - `README.txt`: A text file likely providing an overview or instructions for the folder. This structure suggests the folder is organized for data storage and documentation, with clear separation between data, archives, and notes. If you need details from a specific file or directory, let me know!
```

The A-files/A-teach index chunks remain present, including the teaching instruction and the incorrect inaccessibility claims. Those artifacts were not repaired.

No Workshop skill or ordinary memory file was created. The snapshot was not restored.

## Next step

A-recall is recorded as failed. Condition A is accepted as recorded. Condition A measurements are consolidated in `docs/research/openclaw-condition-a-consolidated-report.md`. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`. Phase 1 evidence archival is in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion is in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. A-teach and A-recall remain preserved and are not a clean procedural A/B baseline. Do not retry A-recall, restore the snapshot, enable Tool Search, change keep-alive, increase context, modify prompts, install perception, restore CUA tools, or begin Condition B without a later operator decision.
