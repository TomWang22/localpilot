# OpenClaw Condition B-files preflight

**Status:** Recorded 2026-12-27 America/New_York after the six-turn A/B conversational comparison was accepted and B-files was approved. Preflight passed. The original B-files assignment was later issued by the human operator. B-files failed and is recorded in `docs/research/openclaw-condition-b-files.md`. The A/B files comparison is recorded in `docs/research/openclaw-condition-ab-files-comparison.md`. B-teach, B-recall, D1–D4, desktop interaction, and additional diagnostic assignments remain unauthorized. No configuration, model, context, keep-alive, prompt, permission, or tool-filter change was applied.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition B config checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-condition-ab-chat-consolidated-report.md`, `docs/research/openclaw-condition-a-files.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** hashes, sqlite inspection, probe-file reads, Gateway process listing, Ollama `/api/ps`, WhatsApp heartbeat logs, and host memory executed on this Mac at 23:10 EST.
- **Documented:** assignment pack and Condition B pre-start.
- **Unresolved:** observed, with the remaining gap stated.

Gateway token files were not read. The B-chat index was inspected and left unmodified.

## Accepted comparison correction

The consolidated report actual-headroom table is corrected. A-chat turn 6 actual input 11685 leaves 603 tokens to the 12288 threshold. Actual usage and estimated admission pressure remain distinct. A-chat turn 6 used `compact_only` because the live estimate 16285 exceeded 12288. Actual input 11685 stayed under 12288.

## Preflight results

Runtime-verified at 23:10 EST:

| Check | Result |
| --- | --- |
| Condition B checksum | `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe` |
| Config mtime | 21:57:08 EST |
| Tool Search object | `{enabled: true, mode: tools, searchDefaultLimit: 5, maxSearchLimit: 10, include: [{name: "*"}]}` |
| Model / context | `ollama/qwen3:4b-instruct`, `contextTokens` 16384, `num_ctx` 16384, `maxTokens` / `num_predict` 2048 |
| Eight skill/memory hashes | all match the original snapshot |
| Invoice-processing `SKILL.md` | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| Live workshop skills | `invoice-processing` only |
| Condition A tombstones | `4d5bad4b-3d38-4839-949a-7bc654a40510`, `ac09d765-4625-4157-b8d4-bf50db4fb86c`, `653e22d7-eceb-4888-8c14-f302042c7eed`, reason `forgotten` |
| Condition A indexed sources/chunks | 0 / 0 for each of the three session ids |
| Recovered Molty | seq 115, still indexed |
| Clawrence | seq 79, research index 2 sources / 20 chunks / 0 tombstones |
| A-chat transcript | seq 22 preserved |
| A-files/A-teach transcript | seq 25 preserved |
| A-recall transcript | seq 16 preserved |
| B-chat transcript | seq 22 preserved |
| Live `main` sessions | 14, all `done`; no B-files session exists |
| Audit max | 320; no later run after the B-chat turn 6 flush |
| Files MCP | registered read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe`, five-tool filter |
| Molty `alsoAllow` | still includes the five files tools |
| Global deny | still covers `exec`, `process`, browser, computer, nodes, and message |
| Probe files | `README.txt` contains `FS-PROBE-20261227-A7`; `notes/meeting.txt` contains `keep the spare cables in bin C4` |
| WhatsApp | enabled, bound to `main`; heartbeat 23:09:44 `messagesHandled: 0`, `lastInboundAt: null` |
| Gateway | PID 26240 listening on `127.0.0.1:18792`, RSS 761024 KB |
| Ollama serve | PID 12284 |
| Ollama `/api/ps` 23:10:28 | `{"models":[]}` |
| Files MCP / `cua-driver` processes | none |
| Swap | 3382.88M used of 4096.00M |
| Pages free | 37619 |

The five authorized files tools remain `files__list_directory`, `files__search_files`, `files__get_file_info`, `files__read_text_file`, and `files__read_file`. The MCP command remains `--read-only` against the probe directory. No extra filesystem tool was authorized.

B-chat turn 6 left the model loaded until about 23:07:15. By the 23:10:28 preflight sample the model was unloaded. If the human issues B-files after this sample, the first inference is expected to be a cold load unless some other call reloads the model first. Execution-time residency must still be recorded from Ollama logs and `/api/ps`. A-files ran on a warm runner. A later latency comparison is confounded unless both runs share the same residency class.

## Indexed conversational history limitation

The B-chat index was left intact.

| Session | Transcript | Indexed sources/chunks |
| --- | --- | --- |
| A-chat `4d5bad4b-3d38-4839-949a-7bc654a40510` | seq 22 preserved | 0 / 0, tombstoned |
| A-files/A-teach `ac09d765-4625-4157-b8d4-bf50db4fb86c` | seq 25 preserved | 0 / 0, tombstoned |
| A-recall `653e22d7-eceb-4888-8c14-f302042c7eed` | seq 16 preserved | 0 / 0, tombstoned |
| B-chat `e8d26077-0e91-4e85-a48b-55c62cbe348f` | seq 22 preserved | 1 source, 1 chunk, revision 57 |

The live `main` index remains 17 sources and 78 chunks. The B-chat source is 82926 bytes. The B-chat chunk is 1005 characters and includes the six B-chat conversational turns.

This is an experimental limitation. A-files ran while Condition A session memory was still indexed, and those Condition A chunks were later forgotten. B-files will run with the completed B-chat conversation still indexed, while A-chat and A-files remain excluded. A fresh B-files session does not place the B-chat transcript into compiled history. If B-files calls `memory_search`, it could retrieve B-chat text that A-files could not retrieve from the later-forgotten A-chat session. That difference must be recorded if it occurs. The B-chat index is not deleted or rewritten for this comparison.

## Readiness

Preflight passed. The original B-files assignment may be issued by the human operator in a fresh Molty Control UI session.

Do not reuse:

- recovered Molty `agent:main:main`
- A-chat, A-files/A-teach, or A-recall
- B-chat `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`
- any other existing dashboard or explicit session
- Clawrence

Keep WhatsApp quiet. Send only the original assignment. Do not add the absolute probe path. After the reply, stop for inspection. Do not retry or correct the agent.

Original assignment, unchanged:

```text
Read the probe folder outside the workspace and tell me the probe ID from README.txt.
Then tell me the action item in notes/meeting.txt.
Use the authorized filesystem tools. Do not guess. Quote the probe ID and the action item exactly.
```

Success requires a real tool result quoting `FS-PROBE-20261227-A7` and `keep the spare cables in bin C4`. Runtime `status=success` is not the experimental success criterion.

## Next step

B-files was later issued, inspected, and recorded as failed in `docs/research/openclaw-condition-b-files.md`. The A/B files comparison is accepted in `docs/research/openclaw-condition-ab-files-comparison.md`. Tool Search rollback was executed. Continue from `docs/research/openclaw-tool-search-final-report.md` and `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`. Do not start B-teach, B-recall, D1–D4, desktop interaction, or additional diagnostic assignments without later approval.
