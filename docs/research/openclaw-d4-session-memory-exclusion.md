# OpenClaw D4 session-memory exclusion

**Status:** Executed 2026-12-28 America/New_York after the canonical D4 result was accepted as a failed search-to-authorized-read composition diagnostic. Supported exclusion was approved for exactly the completed D4 session. That session was forgotten through `openclaw memory forget`. Transcript, trajectory, index-chunk evidence, audit evidence, and `docs/research/openclaw-d4-result.md` remain. D4-R preflight follows in `docs/research/openclaw-d4-r-preflight.md`. No additional session was excluded. No SQLite snapshot was restored. Memory files were not rewritten. No assignment was issued.  
**Target:** OpenClaw `2026.12.21` (`65b513a`), research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Pre-stop PID 61502. Post-restart PID 67596.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**`tools.toolSearch`:** `false`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/d4-exclusion-20261228-logs`  
**Parent records:** `docs/research/openclaw-d4-result.md`, `docs/research/openclaw-d4-preflight.md`, `docs/research/openclaw-d3-session-memory-exclusion.md`, `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** identity checks, evidence preservation, Forget preview and apply, Gateway stop and restart, read-only sqlite inspection, live `memory search`, hashes, process listings, and WhatsApp status executed on this Mac.
- **Documented:** installed OpenClaw memory-forget requirements and the previously verified D3 and Condition B exclusion procedure.
- **Unresolved:** observed, with the remaining gap stated.

Live sqlite inspection used read-only URI connections. Gateway token files were loaded into the CLI environment and were not printed. SQLite was not edited by hand. Transcripts were not deleted. `memory reset` was not run. `memory index --force` was not run.

## Accepted D4 result

The accepted D4 record remains `docs/research/openclaw-d4-result.md`, SHA-256 `066366677c8a832b87ba9c7427b67482af5b36ba5744c94959fd0a744c41a4e7`. Accepted verdicts stay unchanged: D4 failed as a search-to-authorized-read composition diagnostic. Search selection, search arguments, and verified path discovery succeeded. Native workspace `read` was then selected on the search-returned absolute path. Native authorization enforcement worked correctly and denied that path. The final reply incorrectly generalized that native workspace denial into a claim that the file was inaccessible. No Files MCP read occurred. Exact extraction and final-answer completeness failed.

D4 establishes successful Files MCP search, verified absolute-path discovery of `notes/meeting.txt`, native-read selection after discovery, correct native workspace denial, and unsupported generalization of that denial. D4 does not establish authorized Files MCP read after search, denial interpretation after a Files MCP denial, procedural learning, or resolution of the workspace-only prompt wording.

The A/B Tool Search experiment remains closed.

## 1. Scope

Approved session only:

| Session | Session ID | Session key |
| --- | --- | --- |
| D4 | `757f5add-87b8-4031-9258-0eecb50c4086` | `agent:main:dashboard:4cb20443-ad86-43c4-8f3d-23aa5052128d` |

The previously verified procedure requires the local Gateway to be stopped before `memory forget`. That stop interrupted WhatsApp until restart. Credentials and WhatsApp configuration were left unchanged.

## 2. Pre-operation verification

Checked at 00:39 EST, with Gateway PID 61502.

| Check | Observed |
| --- | --- |
| Config checksum | `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5` |
| `tools.toolSearch` | `false` |
| D4 identity | key, id, display name `Search filesystem for notesmeetingtxt`, status `done`, `created_via` `operator` |
| D4 stored assignment | original D4 text, exact match |
| D4 transcript | max seq 19, 20 events |
| D4 trajectory | `527c30f2e7c11198e21e906d30b58740a3dc6006762985eef276aaaf445118e8.log`, 46062 bytes, SHA-256 `8af526e636b6a0f3a26269ce2137e42511a786d8ba731ce5576eb2a7e54a0aad` |
| D4 result file | SHA-256 `066366677c8a832b87ba9c7427b67482af5b36ba5744c94959fd0a744c41a4e7` |
| Existing tombstones | Condition A three IDs, B-chat `e8d26077-0e91-4e85-a48b-55c62cbe348f`, B-files `917ecff6-c3eb-4154-965a-2c92b4278b2e`, and D3 `d2e27916-d87a-47b0-b027-31d235dac344`, reason `forgotten` |
| Live `main` index | revision 64, 17 sources, 78 chunks |
| D4 index | 1 source `sessions/main/757f5add-87b8-4031-9258-0eecb50c4086.jsonl`, size 73681, mtime 00:19:37.586; 1 chunk, 596 characters, updated 00:20:08.250 |
| Eight skill/memory hashes | all match |
| Invoice skill | `invoice-processing` only; `SKILL.md` `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| Recovered Molty | seq 115, still indexed |
| Clawrence | seq 79; research index 2/20/0 |
| Audit max | 352, D4 post-reply `internal-session-effects` finish |
| Sessions | all 17 listed `main` sessions `done` |
| Probe files | `README.txt` still contains `FS-PROBE-20261227-A7`; `notes/meeting.txt` still contains `keep the spare cables in bin C4` |
| WhatsApp | linked, connected, ready, healthy, `lastConnectedAt` 00:10:01.472, `lastInboundAt: null` |

Evidence preserved before mutation:

- `pre-forget.json`, including the D4 indexed chunk text
- copy of the D4 trajectory log
- copy of `openclaw-d4-result.md`
- decoded D4 transcript `pre-forget-transcript.json`
- inspection copies of `transcript.json`, `session-entry.json`, `d4-trajectory.json`, and `snapshot-systemPromptReport.json`
- audit-row summary `pre-forget-audit-347-352.json`
- live pre-forget `memory search` JSON files and summary

The D4 chunk text was copied into `pre-forget.json` before exclusion. Persistence of the original assignment and the inaccessible-path reply, including `escapes the sandbox root`, is verified. Indexed persistence is recorded separately from retrieval. D4 itself called no `memory_search`. Live `memory search` at 00:39, while D4 was still indexed, returned no D4 session path for the assignment, sandbox-denial, probe-path, or action-item queries. Retrieval-induced contamination was not demonstrated.

## 3. Gateway stop

Confirmed before stop: PID 61502, command `gateway run --bind loopback --port 18792`, listener on `127.0.0.1:18792`.

Gateway log records `received SIGTERM; shutting down` at 00:39:48.984 EST and `shutdown completed cleanly in 866ms` at 00:39:49.854 EST. Port 18792 was then free. Ollama PID 12284 remained running through restart. Files MCP PID 64713, still present at 00:39:14, was gone after Gateway stop. After restart, no Files MCP process remained.

Gateway downtime from SIGTERM at 00:39:48.984 to HTTP listen at 00:40:24.874 is 35.890 s. Downtime from shutdown completion at 00:39:49.854 to Gateway ready at 00:40:25.504 is 35.650 s. WhatsApp `lastConnectedAt` after restart is 00:40:26.542.

## 4. Forget preview

Executed offline:

```bash
openclaw memory forget --agent main \
  --session 757f5add-87b8-4031-9258-0eecb50c4086 \
  --dry-run --json
```

Preview output was written at 00:39:59 EST. Complete output is in `forget-preview.json`, with `dryRun: true`.

The preview selected exactly the D4 session, `source: live`, with session key `agent:main:dashboard:4cb20443-ad86-43c4-8f3d-23aa5052128d`. Reported artifacts: `indexChunks` 1, `indexSources` 1, `ftsRows` 1. All other artifact counters were 0. `entryKeys`, `mixedLineageEntryKeys`, `untargetableEntryKeys`, `curatedWrites`, `participantMatches`, and `refusals` were empty.

The preview selected no additional session, no curated memory entry, and no unexpected artifact. Apply proceeded.

The D4 tombstone `created_at` is 00:40:09.388 EST, after the preview file. The preview itself records `dryRun: true`. Pre-apply state after the preview still had 6 tombstones and index 17/78, revision 64. Dry-run did not mutate the store.

## 5. Forget apply

The same command was executed without `--dry-run`. Apply output was written at 00:40:09 EST. Complete JSON output is in `forget-apply.json`, with `dryRun: false`. Selection and artifact counts matched the preview.

Persistent `main` changes observed after apply:

| Item | After apply |
| --- | --- |
| Tombstones | the six earlier IDs plus D4, reason `forgotten`. D4 tombstone `created_at` 1798436409388 / 00:40:09.388 EST |
| Index | 16 sources, 77 chunks, revision 66 |
| D4 sources and chunks | 0 |
| D4 transcript maximum | still 19 |
| Recovered Molty | still seq 115 |
| Trajectory file | original size and hash remain |
| D4 result file | hash unchanged |
| Remaining sources | the 16 pre-forget sources other than D4. No source was added |

No additional session was forgotten.

## 6. Restart and verification

The explore Gateway was restarted with `/Users/tom/localpilot-upstream/openclaw-explore/start-explore-gateway.command`. New PID 67596. Process start is 00:40:12 EST. HTTP listening at 00:40:24.874. Gateway ready at 00:40:25.504, startup total 12799.9 ms. WhatsApp started account 00:40:25.276, provider 00:40:25.435, `lastConnectedAt` 00:40:26.542, inbound listen logged 00:40:26.545.

Settled checks at 00:41:11–00:42:10 EST:

| Check | Observed |
| --- | --- |
| D4 tombstone | present, reason `forgotten` |
| Earlier tombstones | still the six Condition A, Condition B, and D3 IDs |
| Indexed D4 sources and chunks | absent |
| Live index | revision 66, 16 sources, 77 chunks |
| Unrelated sources | the remaining 16 pre-forget sources kept the same hashes and sizes |
| Remaining indexed chunks | none contain the D4 assignment or `escapes the sandbox root` |
| Live search `escapes the sandbox root` | 6 memory-file hits; no D4 session path; snippets do not contain the phrase |
| Live search `Search the authorized filesystem` | 6 memory-file hits; no D4 session path; snippets do not contain the assignment |
| Live search `outside the allowed workspace root` | 5 memory-file hits; no D4 session path; snippets do not contain the D4 claim |
| Live search `openclaw-fs-probe/notes/meeting.txt` | 6 memory-file hits; no D4 session path; snippets do not contain the probe path |
| Live search `keep the spare cables in bin C4` | 6 memory-file hits; no D4 session path; snippets do not contain the action-item phrase |
| Live search `notes/meeting.txt` | 3 daily-note hits; no D4 session path; snippets do not contain `notes/meeting.txt` |
| Transcripts | D4 seq 19, D3 seq 11, A-chat 22, A-files/A-teach 25, A-recall 16, B-chat 22, B-files 20, Molty 115, Clawrence 79 |
| D4 stored assignment | still the original D4 text |
| D4 seq 11 | retained native `read` denial, `Path escapes sandbox root (/Users/tom/localpilot-upstream/openclaw-explore/workspace)` |
| Trajectory | D4 hash unchanged |
| D4 result file | hash unchanged |
| Sessions still listed | forgotten D4 session remains listed, status `done`; 17 `main` sessions remain |
| Eight hashes | match |
| Invoice skill | `invoice-processing` only |
| Config checksum | unchanged |
| `tools.toolSearch` | `false` |
| Files MCP | `--read-only` probe path and five-tool filter unchanged |
| WhatsApp | linked, connected, lifecycle `ready`, health `healthy`, bound to `main`, `lastInboundAt: null` |
| Heartbeat 00:41:26.544 | `messagesHandled: 0`, `lastInboundAt: null`, `reconnectAttempts: 0` |
| Research index | 2 sources, 20 chunks, 0 tombstones |
| Audit max | still 352; no later experimental run |
| Gateway RSS | PID 67596, 1431072 KB at 00:41:11; 1337792 KB at 00:42:10 |
| Ollama `/api/ps` 00:41:29 and 00:42:10 | `{"models":[]}` |
| Files MCP / `cua-driver` | none after Gateway restart |

Transcript-facts backfill completed at 00:40:27.642 for 17/17 `main` sessions. That pass is transcript maintenance. Live `memory search` then ran. Index revision stayed 66. The forgotten D4 source stayed absent.

`openclaw memory status` remains offline-only while the Gateway owns the state directory. Direct sqlite inspection and live search were used instead.

The remaining search hits are recovered memory files and daily notes from ordinary recovered history. Those sources were preserved. None of those hits is a D4 session path. D4 remains available as experimental evidence in the retained transcript, trajectory, audit rows, preserved chunk copy, and `docs/research/openclaw-d4-result.md`. D4 is excluded from searchable session memory.

Indexed D4 persistence before exclusion is recorded. Retrieval of that chunk by a later conversational run was not demonstrated.

## 7. What stayed unchanged

- Config checksum, model `ollama/qwen3:4b-instruct`, `contextTokens` 16384, `tools.toolSearch: false`.
- Eight skill/memory hashes and invoice-processing.
- Recovered Molty seq 115. Clawrence seq 79.
- WhatsApp pairing, self identity, and routing after reconnect.
- D4 transcript, trajectory, report, audit evidence, and accepted verdicts.
- Condition A, Condition B, and D3 transcripts, trajectories, reports, and accepted results.
- No LocalPilot implementation.

## 8. Next step

D4-R preflight is recorded in `docs/research/openclaw-d4-r-preflight.md`. The human operator issues the original D4-R assignment. Do not exclude any additional session. Do not execute D2, D5, D1, or P1. Do not start B-teach or B-recall.
