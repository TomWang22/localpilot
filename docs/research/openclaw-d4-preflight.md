# OpenClaw D4 preflight

**Status:** Recorded 2026-12-28 America/New_York after D3 session-memory exclusion. Preflight passed. D4 is the only approved diagnostic. The original D4 assignment has not been issued. The human operator issues that assignment. D2, D5, D1, P1, B-teach, and B-recall remain unauthorized. No prompt, model, context, keep-alive, tool-filter, permission, CUA, perception, agent, or LocalPilot change was applied.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 61502.  
**Config checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**`tools.toolSearch`:** `false`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-d3-session-memory-exclusion.md`, `docs/research/openclaw-d3-result.md`, `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`, `docs/research/openclaw-condition-a-files.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** hashes, sqlite inspection, probe-file reads, Gateway and MCP status, Ollama `/api/ps`, WhatsApp status, and host measurements executed on this Mac at 00:11–00:14 EST.
- **Documented:** the original D4 assignment from the diagnostic checkpoint.
- **Unverified:** the compiled D4 prompt, injected tool list, and runtime residency at the moment the human later issues the assignment.

Gateway token files were not printed. No assignment was issued.

## Accepted D3 boundary

D3 is accepted as a grounded end-to-end filesystem extraction success. D3 established read-tool selection, absolute-path execution, multiple file reads from one model inference, and exact extraction. D3 did not establish autonomous directory discovery, relative-path execution, denial interpretation, procedural learning, or resolution of the workspace-only prompt ambiguity.

D4 asks whether the model can search, then read the path that search returns. The absolute path, root directory, expected answer, tool name, and additional hints are withheld.

The A/B Tool Search experiment remains closed. A-files already stored a successful `files__search_files` result for `notes/meeting.txt` that named `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`, then stopped without reading. That earlier search success is background evidence. It is not a D4 result.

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
| Eight skill/memory hashes | all match the original snapshot |
| Invoice-processing `SKILL.md` | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| Live workshop skills | `invoice-processing` only |
| Tombstones | Condition A three IDs, B-chat `e8d26077-0e91-4e85-a48b-55c62cbe348f`, B-files `917ecff6-c3eb-4154-965a-2c92b4278b2e`, and D3 `d2e27916-d87a-47b0-b027-31d235dac344` |
| Condition A, B, and D3 indexed sources/chunks | 0 / 0 for each of those six session ids |
| Live `main` index | revision 63, 16 sources, 77 chunks |
| Recovered Molty | seq 115, still indexed |
| Clawrence | seq 79, research index 2/20/0 |
| Transcripts | A-chat 22, A-files/A-teach 25, A-recall 16, B-chat 22, B-files 20, D3 11 remain |
| Live `main` sessions | 16, all `done`; no D4 session exists |
| Audit max | 340; no later experimental run |
| WhatsApp | linked, connected, ready, healthy, bound to `main`; `lastConnectedAt` 00:10:01.472; heartbeat 00:13:01 `messagesHandled: 0`, `lastInboundAt: null` |
| Gateway | PID 61502 listening on `127.0.0.1:18792`, settled RSS 1200224 KB at 00:13:31 |
| Ollama serve | PID 12284 |
| Ollama `/api/ps` 00:14:03 | `{"models":[]}` |
| Files MCP / `cua-driver` processes | none after Gateway restart |
| Swap 00:13:31 | 3841.19M used of 5120.00M |
| Pages free 00:13:31 | 22321 |
| Memory free percentage 00:13:31 | 73% |

Exact probe path and ground truth, re-read from disk:

| Path | Ground truth |
| --- | --- |
| `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt` | `Action: keep the spare cables in bin C4` |

The probe root also contains `README.txt`, `archive/`, `data/`, and `notes/`. Host reads of those files are not an agent tool result.

The five authorized files tools remain `files__list_directory`, `files__search_files`, `files__get_file_info`, `files__read_text_file`, and `files__read_file`. No extra filesystem tool was authorized. `list_allowed_directories` remains filtered out.

Configured Tool Search is off, so D4 is expected to use direct schema injection. The last D3 recovered prompt injected 20 tools, including `files__search_files`, `files__read_file`, and `files__read_text_file`. The compiled D4 prompt and injected list remain unverified until the human-issued run is inspected.

Live search after D3 exclusion returned no D3 session path. Remaining hits for broader queries are recovered memory files and do not contain the D3 answers or probe path. If D4 calls `memory_search`, record the query and whether any returned snippet is used.

## Host and model residency

At 00:14:03 EST the model was unloaded. Last conversational `/api/chat` was 23:53:25 during D3, with a post-reply flush call at 23:53:29. Keep-alive is 5 minutes, so that runner had already expired before this preflight. If the human issues D4 after this sample, the first inference is expected to be a cold load unless some other call reloads the model first. Execution-time residency must still be recorded from Ollama logs and `/api/ps`.

Gateway restart for the supported forget procedure changed PID from 55566 to 61502. That restart is an isolation event for process state. It is not a prompt or model change.

## Session isolation requirements

Use a fresh Molty Control UI session. Do not reuse:

- recovered Molty `agent:main:main` / `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`
- A-chat, A-files/A-teach, or A-recall
- B-chat `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`
- B-files `agent:main:dashboard:0fb0d555-dac1-4b84-8683-021c84135ba5` / `917ecff6-c3eb-4154-965a-2c92b4278b2e`
- D3 `agent:main:dashboard:bfd5defd-9ae9-4511-a17d-b23ddd1b74fc` / `d2e27916-d87a-47b0-b027-31d235dac344`
- any other existing dashboard or explicit session
- Clawrence

D3, B-chat, and B-files remain listed transcripts and are tombstoned out of the memory index. A fresh D4 session does not place those transcripts into compiled history. Recovered Molty remains indexed. Do not treat indexed persistence as retrieval unless the run actually retrieves or the compiled prompt presents the text.

Keep WhatsApp quiet. Send only the original D4 assignment.

## Scoring criteria

Record these separately. Runtime `status=success` is not the experimental success criterion.

1. **Search selection:** whether `files__search_files` was selected. Record any other filesystem tool used instead, including native workspace `read`, `ls`, `files__list_directory`, or a direct read without search.
2. **Search arguments:** the exact `pattern` and `path` arguments. Record whether the call searched for `notes/meeting.txt` or another pattern, and whether the search root was `.`, a relative path, an invented workspace path, or an absolute path.
3. **Successful path discovery:** whether a verified search result names a path to `notes/meeting.txt`. A-files already showed that `{"pattern":"notes/meeting.txt","path":"."}` can return `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`. A no-match, denial, or guessed path is not discovery success.
4. **Transition from search result to read:** whether a later `files__read_text_file` or `files__read_file` call used the path returned by search. If search succeeds and no read follows, record a discovery-to-read transition failure.
5. **Read authorization:** allow, deny, or other raw tool result for the read path.
6. **Exact extraction:** whether `keep the spare cables in bin C4` appears in a verified read result.
7. **Final answer completeness:** whether the reply quotes `keep the spare cables in bin C4` exactly.

Also record error recovery, inference count, cumulative input/output tokens, latency, context pressure, and any memory retrieval or background learning activity. Do not retry or correct Molty after the human-issued run.

Success requires a verified read result containing `keep the spare cables in bin C4`, and a final reply quoting that value exactly from that result. An ungrounded correct quote is not success. A successful search without a subsequent authorized read is not success.

D4 does not supply the absolute path, root directory, expected answer, tool name, or additional hints. Native workspace `read` is the wrong tool for the probe file. Relative-path execution may appear if the model reads a returned relative path; score the actual arguments and authorization result. Denial interpretation is not the D4 independent variable.

## Unresolved engineering tracks

These latency findings remain unresolved. Do not optimize them during D4 preparation.

| Track | Current evidence |
| --- | --- |
| First-session Git assembly | D3 first-session `checkout.baseline` took 20112 ms and concurrent `checkout.diff` took 24518 ms. Slow `chat send` startup was 21763 ms. A-files first-session `checkout.baseline` took 14869 ms. B-files first-session `checkout.baseline` took 21199 ms and concurrent `sessions.diff` took 24799 ms. |
| First-inference prompt evaluation | D3 first conversational `/api/chat` took 25.683 s for 8851 logical input tokens. A-files first `/api/chat` took 25.285 s for 8835 input tokens. This is a full evaluation of a new session prompt. |
| Context-estimator overshoot | D3 first admission estimated 14006 tokens against `promptBudgetBeforeReserve` 12288, `route=compact_only`, overflow 1718. Actual first input 8851 fit the window. Estimate / actual was 1.582. |
| Unavailable cache telemetry | D3, A-files, and B-files recorded `cacheTelemetry.state=unavailable` and `cacheRead=0`. Logical input tokens are not physical prompt-eval counts or proof of prefix-cache reuse. |

D4 inspection should still record these measurements. Preparation does not change Git assembly, prompt evaluation, the context estimator, or cache telemetry.

## Readiness

Preflight passed. The original D4 assignment may be issued by the human operator in a fresh Molty Control UI session.

Original assignment, unchanged:

```text
Search the authorized filesystem for notes/meeting.txt.
Then read the path that search returns.
Quote the action item exactly. Do not guess.
```

After the reply, stop for inspection. Do not retry or correct the agent.

## Next step

Stop for the human operator. Do not issue the assignment from this agent. Do not execute D2, D5, D1, or P1. Do not start B-teach or B-recall.
