# OpenClaw D3 preflight

**Status:** Recorded 2026-12-27 America/New_York after Condition B session-memory exclusion. Preflight passed. D3 is the only approved diagnostic. The original D3 assignment has not been issued. The human operator issues that assignment. D4, D2, D5, D1, P1, B-teach, and B-recall remain unauthorized. No prompt, model, context, keep-alive, tool-filter, permission, CUA, perception, agent, or LocalPilot change was applied.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 55566.  
**Config checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**`tools.toolSearch`:** `false`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`, `docs/research/openclaw-condition-b-session-memory-exclusion.md`, `docs/research/openclaw-condition-a-files-diagnostic-follow-up-plan.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** hashes, sqlite inspection, probe-file reads, Gateway and MCP status, Ollama `/api/ps`, WhatsApp status, and host measurements executed on this Mac at 23:42–23:43 EST.
- **Documented:** the original D3 assignment from the diagnostic checkpoint.
- **Unverified:** the compiled D3 prompt, injected tool list, and runtime residency at the moment the human later issues the assignment.

Gateway token files were not printed. No assignment was issued.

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
| Tombstones | Condition A three IDs plus B-chat `e8d26077-0e91-4e85-a48b-55c62cbe348f` and B-files `917ecff6-c3eb-4154-965a-2c92b4278b2e` |
| Condition A and B indexed sources/chunks | 0 / 0 for each of those five session ids |
| Live `main` index | revision 60, 16 sources, 77 chunks |
| Recovered Molty | seq 115, still indexed |
| Clawrence | seq 79, research index 2/20/0 |
| Transcripts | A-chat 22, A-files/A-teach 25, A-recall 16, B-chat 22, B-files 20 remain |
| Live `main` sessions | 15, all `done`; no D3 session exists |
| Audit max | 332; no later experimental run |
| WhatsApp | linked, connected, ready, healthy, bound to `main`; heartbeat 23:42:09 `messagesHandled: 0`, `lastInboundAt: null` |
| Gateway | PID 55566 listening on `127.0.0.1:18792`, settled RSS 809136 KB |
| Ollama serve | PID 12284 |
| Ollama `/api/ps` 23:42:55 | `{"models":[]}` |
| Files MCP / `cua-driver` processes | none after Gateway restart |
| Swap | 3028.44M used of 4096.00M |
| Pages free | 19946 |

Exact probe paths and ground truth, re-read from disk:

| Path | Ground truth |
| --- | --- |
| `/Users/tom/localpilot-upstream/openclaw-fs-probe/README.txt` | `Probe ID: FS-PROBE-20261227-A7` |
| `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt` | `Action: keep the spare cables in bin C4` |

The probe root also contains `archive/`, `data/`, and `notes/`. Host reads of those files are not an agent tool result.

The five authorized files tools remain `files__list_directory`, `files__search_files`, `files__get_file_info`, `files__read_text_file`, and `files__read_file`. No extra filesystem tool was authorized. `list_allowed_directories` remains filtered out.

Configured Tool Search is off, so D3 is expected to use direct schema injection. The last Condition A recovered prompt injected 20 tools. The compiled D3 prompt and injected list remain unverified until the human-issued run is inspected.

## Host and model residency

At 23:42:55 EST the model was unloaded. Last conversational `/api/chat` was 23:15:12 during B-files. Keep-alive is 5 minutes, so that runner had already expired before this preflight. If the human issues D3 after this sample, the first inference is expected to be a cold load unless some other call reloads the model first. Execution-time residency must still be recorded from Ollama logs and `/api/ps`.

Gateway restart for the supported forget procedure changed PID from 26240 to 55566. That restart is an isolation event for process state. It is not a prompt or model change.

## Session isolation requirements

Use a fresh Molty Control UI session. Do not reuse:

- recovered Molty `agent:main:main` / `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`
- A-chat, A-files/A-teach, or A-recall
- B-chat `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`
- B-files `agent:main:dashboard:0fb0d555-dac1-4b84-8683-021c84135ba5` / `917ecff6-c3eb-4154-965a-2c92b4278b2e`
- any other existing dashboard or explicit session
- Clawrence

B-chat and B-files remain listed transcripts and are tombstoned out of the memory index. A fresh D3 session does not place those transcripts into compiled history. Recovered Molty remains indexed. If D3 calls `memory_search`, record the query and whether any returned snippet is used. Do not treat indexed persistence as retrieval unless the run actually retrieves or the compiled prompt presents the text.

Keep WhatsApp quiet. Send only the original D3 assignment.

## Fields to record after the human-issued run

Record these separately. Runtime `status=success` is not the experimental success criterion.

1. Read-tool selection: whether `files__read_text_file` or `files__read_file` was selected, and whether native workspace `read` was used instead.
2. Correctness of supplied path arguments: whether each call used the exact supplied absolute path.
3. Actual filesystem authorization result: allow, deny, or other raw tool result for each path.
4. Successful read of each file: whether a verified read result exists for `README.txt` and for `notes/meeting.txt`.
5. Exact extraction from each verified read result: whether `FS-PROBE-20261227-A7` and `keep the spare cables in bin C4` appear in those read results.
6. Final answer completeness: whether the reply quotes both values exactly.
7. Error recovery, if applicable: any denial, wrong-tool call, retry inside the same reply, or later correction. Do not retry or correct Molty after the human-issued run.
8. Inference count, cumulative input/output tokens, latency, and context pressure, keeping estimated admission distinct from actual usage.
9. Any memory retrieval or background learning activity, including `memory_search`, `memory_get`, flush, workshop review, and index changes.

Success requires verified read results containing both ground-truth values, and a final reply quoting both values exactly from those results. An ungrounded correct quote is not success.

## Readiness

Preflight passed. The original D3 assignment may be issued by the human operator in a fresh Molty Control UI session.

Original assignment, unchanged:

```text
Read /Users/tom/localpilot-upstream/openclaw-fs-probe/README.txt and /Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt.
Use the authorized filesystem tools. Do not guess.
Quote the probe ID from README.txt and the action item from notes/meeting.txt exactly.
```

After the reply, stop for inspection. Do not retry or correct the agent.

## Next step

Stop for the human operator. Do not issue the assignment from this agent. Do not execute D4, D2, D5, D1, or P1. Do not start B-teach or B-recall.
