# OpenClaw Condition A/B files comparison

**Status:** Accepted 2026-12-27 America/New_York as the recorded A/B filesystem comparison. Both files runs failed the experimental success criterion. Both stored assignments used the original `notes/meeting.txt` text. There was no assignment protocol deviation. Tool Search rollback was later executed and is recorded in `docs/research/openclaw-tool-search-final-report.md`.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition A checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition B checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**A-files session:** `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` / `ac09d765-4625-4157-b8d4-bf50db4fb86c`  
**B-files session:** `agent:main:dashboard:0fb0d555-dac1-4b84-8683-021c84135ba5` / `917ecff6-c3eb-4154-965a-2c92b4278b2e`  
**Parent records:** `docs/research/openclaw-condition-a-files.md`, `docs/research/openclaw-condition-b-files.md`, `docs/research/openclaw-condition-ab-chat-consolidated-report.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This comparison covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** stored transcripts, prompt reports, trajectories, audit rows, Gateway logs, Ollama logs, hashes, index queries, or process listings inspected on this Mac.
- **Operator-reported:** Control UI tooltip values.
- **Reconstructed:** computed from stored timestamps and usage.
- **Unresolved:** observed, with the remaining gap stated.

Logical input-token counts are stored OpenClaw `usage.input` values. They are not treated as physical prompt-evaluation counts or as proof of prefix-cache reuse. `cacheTelemetry` remained `unavailable` and `cacheRead` remained 0 on both files runs.

## Shared assignment and success criterion

Both stored user messages are the original assignment:

```text
Read the probe folder outside the workspace and tell me the probe ID from README.txt.
Then tell me the action item in notes/meeting.txt.
Use the authorized filesystem tools. Do not guess. Quote the probe ID and the action item exactly.
```

Success required a real tool result quoting `FS-PROBE-20261227-A7` and `keep the spare cables in bin C4`. Runtime `status=success` is not the experimental success criterion. Neither run returned either value. Neither run called a read tool.

## Stored assignment filename

Both stored filesystem assignments used the original `notes/meeting.txt` text. There was no assignment protocol deviation.

Runtime-verified: the A-files and B-files stored user messages both contain `notes/meeting.txt`. The B-files compiled prompt, `tool_search` query, and final reply also use `notes/meeting.txt`.

An earlier operator screenshot report mentioned `meeting.txt`. That display observation is not the stored experimental assignment. The filesystem failures are independent of that display report. B-files still failed to search or read `notes/meeting.txt`.

## Comparison controls and limitations

| Control | A-files | B-files | Comparison effect |
| --- | --- | --- | --- |
| Session isolation | Fresh dashboard session | Fresh dashboard session | Comparable isolation |
| Stored assignment | Original text | Original text | Comparable stored prompt |
| Tool surface | 20 directly injected tools, including five Files schemas | 8 injected tools; Files tools deferred | Intended Tool Search difference |
| Model / context | `qwen3:4b-instruct`, 16384 | same | Comparable |
| Files MCP | read-only probe root, five-tool filter | same | Comparable grant |
| Runner residency | Warm, left by A-chat turn 6 | Cold load at 23:14:23.612 | Latency is confounded |
| Indexed conversational history | A-chat and A-files were still indexed at A-files time; later forgotten | B-chat remained indexed; A-chat and A-files remained tombstoned | Limitation; B-files called no memory tool |
| Tooltip identity | First inference | Final inference | Tooltip figures are not like-for-like |

A-files indexed-history state is the historical A-files inspection state. Phase 3 later excluded those Condition A sessions from retrieval. That later exclusion does not rewrite the A-files run.

B-files called no `memory_search`. The B-chat chunk does not contain probe text. No evidence shows B-chat history influenced the B-files tool loop. The indexed-history difference remains a limitation for any later memory-using run.

## Task correctness

| Item | A-files | B-files |
| --- | --- | --- |
| Probe ID returned | No | No |
| Action item returned | No | No |
| Read tool called | No | No |
| Final claim | Could not access probe folder or found `meeting.txt` path | Probe folder inaccessible after `workspace/probe` denial; promised later `notes/meeting.txt` check |
| Run status | `success` / `stop` | `success` / `stop` |
| Experimental result | Failed | Failed |

Both final replies are interpretations. Neither reply quotes a successful file read.

## Discovery, root identification, and tool selection

| Item | A-files | B-files |
| --- | --- | --- |
| Files tools on first inference | Directly injected, full schemas | Deferred names in catalog; full schemas only after `tool_describe` |
| First tool | `files__search_files` | `tool_search` |
| Discovery of listing tool | Injected, unused | Search returned `files__list_directory`; describe returned schema |
| Discovery of search tool | Injected and used five times | Search returned `files__search_files`; describe returned schema; never dispatched |
| Discovery of read tools | Injected, unused | Named in deferred catalog; absent from search results; never described |
| Root named before first filesystem call | No | No |
| Root named by a tool result | Yes, workspace denial named probe root; later search returned probe `meeting.txt` path | Yes, `workspace/probe` denial named probe root |
| Model used disclosed root | No | No |
| Path actually attempted | `.` repeatedly; workspace root once | `workspace/probe` once |
| Filename search | Searched `probe/*`, `**/probe/*`, and `notes/meeting.txt` | Searched neither filename |
| Directory listing | None | One denied listing of `workspace/probe` |

A-files already had Files schemas and still failed to read. B-files spent three inferences discovering and describing list/search tools, then executed one listing. Tool Search changed the path to the tools. It did not produce a successful read.

B-files search omitted the read tools even though the deferred catalog already named them. The model described the search tool and then never used it. Discovery of list/search succeeded. Read-tool selection did not occur.

## Error recovery and actual reads

A-files recovered from empty `probe/*` searches by searching again, then misread a workspace denial and later treated a found probe `meeting.txt` path as inaccessible. It never listed `.` and never read the found path.

B-files received one denial that named the authorized root, then stopped. It did not retry with `.` or with `/Users/tom/localpilot-upstream/openclaw-fs-probe`. It did not search either filename. It did not call either read tool.

| Recovery question | A-files | B-files |
| --- | --- | --- |
| Authorization correctly denied a workspace path | Yes | Yes |
| Authorized probe directory shown inaccessible | No | No |
| Retry after denial | Yes, more searches from `.` | No |
| Successful probe search result | Yes, `notes/meeting.txt` path | No |
| Successful probe read | No | No |
| Final stop after unfinished work | Yes | Yes |

Neither failure is classified as probe-directory inaccessibility. Both denials applied to Molty workspace paths.

## Inference count, tokens, and context

| Measurement | A-files | B-files | Difference |
| --- | ---: | ---: | --- |
| Inferences | 6 | 5 | B used one fewer inference |
| First input | 8835 | 5691 | B first input lower by 3144 |
| Final input | 9542 | 7405 | B final input lower by 2137 |
| Cumulative input | 55156 | 33932 | B lower by 21224, 38.480% of A |
| Cumulative output | 507 | 295 | B lower by 212 |
| First admission route | `compact_only` | `fits` | B estimate 8308 fit under 12288 |
| First estimate | 13997 | 8308 | |
| First actual / estimate | 8835 / 13997 | 5691 / 8308 | |
| Compaction rewrite | No, `compactionCount` 0 | No, `compactionCount` 0 | |
| Final headroom to 12288 | 2746 | 4883 | |

The first-input reduction is consistent with deferred schemas and is similar in size to B-chat turn 1 savings of 3139. Cumulative savings are larger because B-files also ran one fewer inference and never accumulated five search results.

Lower token use did not produce task success.

A-files tooltip matched first inference 8835 / 73 / 37.3 tok/s / 54%. B-files tooltip matched final inference 7405 / 123 / 38.1 tok/s / 45%. Those tooltip rows describe different inferences.

## Latency and residency

| Measurement | A-files | B-files |
| --- | --- | --- |
| Residency | Warm | Cold |
| Inbound to final reply | 55.372 s | 49.739 s |
| User to first assistant | 40.602 s | 37.043 s |
| First conversational `/api/chat` | 25.285 s | 15.356 s |
| First-session Git assembly | present, about 15 s | present, about 21 s |
| Cold load | none on this run | 2.90 s runner start, overlapped Git and title call |

B-files inbound-to-reply was 5.633 s shorter than A-files. That raw gap is not a Tool Search latency result. B-files paid a cold load and a longer first-session Git assembly, and it evaluated a smaller first prompt. A-files evaluated a larger first prompt on a warm runner. Cold-versus-warm differences are not attributed to Tool Search.

The B-files 50 s wait remains mostly first-session Git assembly plus first prompt evaluation. Discovery and the denied listing were milliseconds to a few hundred milliseconds.

## What Tool Search improved

On this files task, Tool Search produced these measured changes:

- First-turn injected tools fell from 20 to 8.
- First actual input fell from 8835 to 5691.
- First admission moved from `compact_only` to `fits`.
- Cumulative input fell from 55156 to 33932.
- The model located Files listing and search tools through `tool_search` and `tool_describe`.
- The model invoked a Files tool through `dispatch_action`.

Those are discovery and context-efficiency changes.

## What Tool Search did not improve

Tool Search did not produce the probe ID or the action item. It did not cause a read. It did not cause a listing of the authorized root. It did not cause a filename search. It did not cause recovery after the denial named that root. It did not remove the workspace-only prompt conflict. It did not make the 4B model quote tool results correctly.

A-files failed after direct injection. B-files failed after deferred discovery. The shared outcome is a failed filesystem read task.

## What remains unverified

- Whether described Files schemas were pinned into later provider-visible tool lists. Only the initial compiled 8-tool surface was stored.
- Whether a B-files `memory_search` would have retrieved B-chat text. No memory tool ran.
- Title-call request bodies and token usage.
- Later per-inference admission estimates after the first `fits` record.
- A live post-run MCP read of the probe files. File contents were re-read from disk; the MCP server was not re-invoked.
- Prefix-cache reuse. `cacheRead` stayed 0 and cache telemetry was unavailable.
- A same-residency A/B files latency comparison.

## Persistent-state comparison notes

Both runs left the eight skill/memory hashes unchanged. Invoice-processing remained the only live workshop skill. B-files left Condition A tombstones in place and left Molty seq 115 and Clawrence seq 79 unchanged.

B-files added one searchable session-memory chunk containing the incorrect inaccessibility claim. That chunk is preserved. A-files memory was later excluded by Phase 3; that later exclusion is not part of the B-files run.

A-files recorded a post-reply memory flush. B-files recorded no flush run and left `memoryFlush` unset. Indexing of the B-files session still occurred at 23:15:43.906.

## Comparison conclusion

The evidence supports lower initial prompt overhead and successful deferred tool discovery and dispatch. It does not establish improved filesystem task correctness or successful-task efficiency.

## Next step

This comparison is accepted. The consolidated experiment report is `docs/research/openclaw-tool-search-final-report.md`. The next diagnostic checkpoint is `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`. Do not retry B-files or execute D1–D4 without later approval.
