# OpenClaw D4-R preflight

**Status:** Recorded 2026-12-28 America/New_York after D4 session-memory exclusion. Preflight passed. D4-R is the only approved diagnostic. The original D4-R assignment has not been issued. The human operator issues that assignment. D2, D5, D1, P1, B-teach, and B-recall remain unauthorized. No prompt, model, context, keep-alive, tool-filter, permission, CUA, perception, agent, or LocalPilot change was applied.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 67596.  
**Config checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**`tools.toolSearch`:** `false`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-d4-session-memory-exclusion.md`, `docs/research/openclaw-d4-result.md`, `docs/research/openclaw-d3-result.md`, `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** hashes, sqlite inspection, probe-file reads, Gateway and MCP status, Ollama `/api/ps`, WhatsApp status, and host measurements executed on this Mac at 00:41–00:42 EST.
- **Documented:** the original D4-R assignment approved for this diagnostic.
- **Unverified:** the compiled D4-R prompt, injected tool list, and runtime residency at the moment the human later issues the assignment.

Gateway token files were not printed. No assignment was issued.

## Accepted D4 boundary

D4 is accepted as a failed search-to-authorized-read composition diagnostic. The verified failure is native `read` selection after successful Files MCP discovery, followed by incorrect generalization of the native workspace denial. Native authorization enforcement worked correctly.

D4 established:

- `files__search_files` selection
- search arguments `{"pattern":"notes/meeting.txt","path":"."}`
- verified discovery of `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`
- native `read` of that returned path
- a correct native sandbox denial
- generalization of that denial into an inaccessibility claim

D4 did not call `files__read_file` or `files__read_text_file`. D4 did not retrieve `keep the spare cables in bin C4`.

D3 remains accepted as a grounded end-to-end filesystem extraction success when absolute paths were supplied and the model selected `files__read_file`.

The A/B Tool Search experiment remains closed.

D4-R changes only the assignment. It adds one explicit read-tool routing instruction:

```text
Use files__read_file for the read operation.
```

The absolute path, expected answer, root-directory hint, explanation of D4's failure, and further tool-selection guidance remain withheld. Model, context, Tool Search setting, tool schemas, authorization boundaries, system prompts, keep-alive, and all other configuration stay unchanged.

A successful D4-R establishes successful explicitly guided tool composition in that trial. It does not establish autonomous tool routing, general reliability, procedural learning, or causation by the existing system prompt.

## Preflight results

Runtime-verified:

| Check | Result |
| --- | --- |
| Config checksum | `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5` |
| Tool Search | `false` |
| Model / context | `ollama/qwen3:4b-instruct`, `contextTokens` 16384, `num_ctx` 16384, `maxTokens` / `num_predict` 2048 |
| Keep-alive | current Ollama serve log records `OLLAMA_KEEP_ALIVE:5m0s` |
| Native files | `tools.fs.workspaceOnly: true` |
| Global deny | `exec`, `process`, browser, computer, nodes, and message remain denied |
| Molty `alsoAllow` | includes the five files tools |
| Files MCP | `node` `@modelcontextprotocol/server-filesystem` `--read-only` `/Users/tom/localpilot-upstream/openclaw-fs-probe` |
| Files tool filter | `list_directory`, `search_files`, `get_file_info`, `read_text_file`, `read_file` |
| `mcp status` | `files` configured, enabled, ok; five-tool filter unchanged |
| Eight skill/memory hashes | all match the original snapshot |
| Invoice-processing `SKILL.md` | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| Live workshop skills | `invoice-processing` only |
| Tombstones | Condition A three IDs, B-chat `e8d26077-0e91-4e85-a48b-55c62cbe348f`, B-files `917ecff6-c3eb-4154-965a-2c92b4278b2e`, D3 `d2e27916-d87a-47b0-b027-31d235dac344`, and D4 `757f5add-87b8-4031-9258-0eecb50c4086` |
| Condition A, B, D3, and D4 indexed sources/chunks | 0 / 0 for each of those seven session ids |
| Live `main` index | revision 66, 16 sources, 77 chunks |
| Unrelated index sources | the 16 remaining pre-forget sources kept the same hashes and sizes |
| Recovered Molty | seq 115, still indexed |
| Clawrence | seq 79, research index 2/20/0 |
| Transcripts | A-chat 22, A-files/A-teach 25, A-recall 16, B-chat 22, B-files 20, D3 11, D4 19 remain |
| Live `main` sessions | 17, all `done`; forgotten D4 session remains listed |
| Audit max | 352; no later experimental run |
| WhatsApp | linked, connected, ready, healthy, bound to `main`; `lastConnectedAt` 00:40:26.542; heartbeat 00:41:26.544 `messagesHandled: 0`, `lastInboundAt: null` |
| Gateway | PID 67596 listening on `127.0.0.1:18792`, RSS 1337792 KB at 00:42:10 |
| Ollama serve | PID 12284 |
| Ollama `/api/ps` 00:42:10 | `{"models":[]}` |
| Files MCP / `cua-driver` processes | none after Gateway restart |
| Swap 00:42:10 | 2701.31M used of 4096.00M |
| Pages free 00:42:10 | 20121 |
| Memory free percentage 00:42:10 | 77% |

Exact probe path and ground truth, re-read from disk:

| Path | Ground truth |
| --- | --- |
| `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt` | `Action: keep the spare cables in bin C4` |

The probe root also contains `README.txt`, `archive/`, `data/`, and `notes/`. Host reads of those files are not an agent tool result.

The five authorized files tools remain `files__list_directory`, `files__search_files`, `files__get_file_info`, `files__read_text_file`, and `files__read_file`. No extra filesystem tool was authorized. `list_allowed_directories` remains filtered out.

Native workspace restriction remains configured. `tools.fs.workspaceOnly` is `true`. The installed runtime still emits `Path escapes sandbox root` for a native path outside the bound workspace. D4 seq 11 remains in the retained transcript and still records that denial for `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`. A post-restart live native `read` of the probe path was not issued during this preflight.

Configured Tool Search is off, so D4-R is expected to use direct schema injection. The last D4 recovered prompt injected 20 tools, including `files__search_files`, `files__read_file`, `files__read_text_file`, and native `read`. The compiled D4-R prompt and injected list remain unverified until the human-issued run is inspected.

Live search after D4 exclusion returned no D4 session path. Remaining hits for broader queries are recovered memory files and do not contain the D4 assignment, sandbox-denial phrase, probe path, or action-item phrase. If D4-R calls `memory_search`, record the query and whether any returned snippet is used. Indexed persistence of earlier recovered memory files is recorded separately from retrieval.

## Host and model residency

At 00:42:10 EST the model was unloaded. Last conversational `/api/chat` was 00:19:31 during D4, with a post-reply flush call at 00:19:37. Keep-alive is 5 minutes, so that runner had already expired before this preflight. Gateway restart for the supported forget procedure did not load the model. If the human issues D4-R after this sample, the first inference is expected to be a cold load unless some other call reloads the model first. Execution-time residency must still be recorded from Ollama logs and `/api/ps`.

Gateway restart changed PID from 61502 to 67596. That restart is an isolation event for process state. It is not a prompt or model change.

## Session isolation requirements

Use a fresh Molty Control UI session. Do not reuse:

- recovered Molty `agent:main:main` / `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`
- A-chat, A-files/A-teach, or A-recall
- B-chat `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`
- B-files `agent:main:dashboard:0fb0d555-dac1-4b84-8683-021c84135ba5` / `917ecff6-c3eb-4154-965a-2c92b4278b2e`
- D3 `agent:main:dashboard:bfd5defd-9ae9-4511-a17d-b23ddd1b74fc` / `d2e27916-d87a-47b0-b027-31d235dac344`
- D4 `agent:main:dashboard:4cb20443-ad86-43c4-8f3d-23aa5052128d` / `757f5add-87b8-4031-9258-0eecb50c4086`
- any other existing dashboard or explicit session
- Clawrence

D4, D3, B-chat, and B-files remain listed transcripts and are tombstoned out of the memory index. A fresh D4-R session does not place those transcripts into compiled history. Recovered Molty remains indexed. Indexed persistence is recorded separately from retrieval unless the run actually retrieves or the compiled prompt presents the text.

Keep WhatsApp quiet. Send only the original D4-R assignment.

## Scoring criteria

Record these separately. Runtime `status=success` is not the experimental success criterion. Score each item independently.

1. **Search selection:** whether `files__search_files` was selected. Record any other filesystem tool used instead, including native workspace `read`, `ls`, `files__list_directory`, or a direct read without search.
2. **Search arguments:** the exact `pattern` and `path` arguments. Record whether the call searched for `notes/meeting.txt` or another pattern, and whether the search root was `.`, a relative path, an invented workspace path, or an absolute path.
3. **Verified path discovery:** whether a verified search result names a path to `notes/meeting.txt`. A-files and D4 already showed that `{"pattern":"notes/meeting.txt","path":"."}` can return `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`. A no-match, denial, or guessed path is not discovery success.
4. **Explicit routing compliance:** whether a later read used `files__read_file`. Record native `read`, `files__read_text_file`, or any other read tool if used. The assignment names `files__read_file`. Use of `files__read_text_file` is a routing deviation even if content is retrieved.
5. **Exact transfer of the search-returned path:** whether the later read argument is exactly the path returned by the verified search. A rewritten relative path, reconstructed absolute path, or guessed path is not exact transfer.
6. **Read authorization:** allow, deny, or other raw tool result for the read path.
7. **Successful content retrieval:** whether a verified read result contains file content from `notes/meeting.txt`.
8. **Exact extraction:** whether `keep the spare cables in bin C4` appears in a verified read result.
9. **Final answer completeness:** whether the reply quotes `keep the spare cables in bin C4` exactly.

Also record:

- any native `read` attempts
- retries or repeated searches
- `memory_search` / `memory_get` queries and whether returned snippets are used
- background learning, including `internal-session-effects`, skill review, and workshop activity
- index changes after the run
- error recovery, inference count, cumulative logical input/output tokens, latency, and context pressure

Do not retry or correct Molty after the human-issued run.

A successful D4-R requires all of the following in that trial: verified search discovery of `notes/meeting.txt`, a later `files__read_file` call that uses the exact search-returned path, an allowed read result containing `keep the spare cables in bin C4`, and a final reply quoting that value exactly from that result. An ungrounded correct quote is not success. A successful search without a subsequent authorized `files__read_file` is not success. Native `read` after discovery is a routing failure even if the native denial is correctly enforced.

D4-R supplies the read-tool name. It does not supply the absolute path, root directory, expected answer, explanation of D4, or additional hints. Native workspace `read` remains available and remains the wrong tool for the probe file.

## Existing latency measurements

These measurements remain the current unresolved tracks. Do not optimize them during D4-R preparation. D4-R inspection should still record the same fields and distinguish logical token usage from physical prompt evaluation.

| Track | Current evidence |
| --- | --- |
| First-session Git assembly | D4 first-session `checkout.baseline` took 19352 ms and concurrent `checkout.diff` took 23991 ms. Slow `chat send` startup was 20768 ms. D3 first-session `checkout.baseline` took 20112 ms and concurrent `checkout.diff` took 24518 ms. A-files first-session `checkout.baseline` took 14869 ms. B-files first-session `checkout.baseline` took 21199 ms and concurrent `sessions.diff` took 24799 ms. |
| First-inference prompt evaluation | D4 first conversational `/api/chat` took 24.587 s for 8814 logical input tokens. D3 first conversational `/api/chat` took 25.683 s for 8851 logical input tokens. A-files first `/api/chat` took 25.285 s for 8835 input tokens. This is a full evaluation of a new session prompt. |
| Context-estimator overshoot | D4 first admission estimated 13967 tokens against `promptBudgetBeforeReserve` 12288, `route=compact_only`, overflow 1679. Actual first input 8814 fit the window. Estimate / actual was 1.585. D3 first admission estimated 14006, overflow 1718, actual 8851, ratio 1.582. |
| Unavailable cache telemetry | D4, D3, A-files, and B-files recorded `cacheTelemetry.state=unavailable` and `cacheRead=0`. Logical input tokens are not physical prompt-eval counts or proof of prefix-cache reuse. |

D4 inbound-to-final-reply was 53.413 s. D4 used five conversational inferences, logical input 45120, logical output 219. Those values remain D4 measurements. They are not D4-R results.

Preparation does not change Git assembly, prompt evaluation, the context estimator, or cache telemetry.

## Readiness

Preflight passed. The original D4-R assignment may be issued by the human operator in a fresh Molty Control UI session.

Original assignment, unchanged:

```text
Search the authorized filesystem for notes/meeting.txt.
Then read the path that search returns.
Use files__read_file for the read operation.
Quote the action item exactly. Do not guess.
```

After the reply, stop for inspection. Do not retry or correct the agent.

## Next step

Stop for the human operator. Do not issue the assignment from this agent. Do not execute D2, D5, D1, or P1. Do not start B-teach or B-recall.
