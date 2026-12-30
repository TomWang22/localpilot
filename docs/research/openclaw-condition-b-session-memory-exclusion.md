# OpenClaw Condition B session-memory exclusion

**Status:** Executed 2026-12-27 America/New_York after the verified Tool Search rollback and consolidated final report were accepted and the A/B Tool Search experiment was closed. Supported exclusion was approved for exactly two completed Condition B sessions. Both were forgotten through `openclaw memory forget`. Transcripts, trajectories, reports, and audit evidence remain. D3 preflight follows in `docs/research/openclaw-d3-preflight.md`. No additional session was excluded. No SQLite snapshot was restored. Memory files were not rewritten. No assignment was issued.  
**Target:** OpenClaw `2026.12.21` (`65b513a`), research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Pre-stop PID 26240. Post-restart PID 55566.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**`tools.toolSearch`:** `false`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-b-exclusion-20261227-logs`  
**Parent records:** `docs/research/openclaw-tool-search-final-report.md`, `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`, `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** identity checks, evidence preservation, Forget preview and apply, Gateway stop and restart, read-only sqlite inspection, live `memory search`, hashes, process listings, and WhatsApp status executed on this Mac.
- **Documented:** installed OpenClaw memory-forget requirements and the previously verified Phase 3 procedure.
- **Unresolved:** observed, with the remaining gap stated.

Live sqlite inspection used read-only URI connections. Gateway token files were loaded into the CLI environment and were not printed. SQLite was not edited by hand. Transcripts were not deleted. `memory reset` was not run. `memory index --force` was not run.

## 1. Scope

Approved sessions only:

| Session | Session ID | Session key |
| --- | --- | --- |
| B-chat | `e8d26077-0e91-4e85-a48b-55c62cbe348f` | `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` |
| B-files | `917ecff6-c3eb-4154-965a-2c92b4278b2e` | `agent:main:dashboard:0fb0d555-dac1-4b84-8683-021c84135ba5` |

The previously verified procedure requires the local Gateway to be stopped before `memory forget`. That stop interrupted WhatsApp until restart. Credentials and WhatsApp configuration were left unchanged.

## 2. Pre-operation verification

Checked at 23:39–23:40 EST, with Gateway PID 26240.

| Check | Observed |
| --- | --- |
| Config checksum | `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5` |
| `tools.toolSearch` | `false` |
| B-chat identity | key, id, display name `Hey Hows It Going`, status `done`, first user text `Hey. How's it going?` |
| B-files identity | key, id, display name `Read probe folder README and meeting notes`, status `done`, stored assignment used `notes/meeting.txt` |
| B-chat transcript | max seq 22, 23 events |
| B-files transcript | max seq 20, 21 events |
| B-chat trajectory | `3847a7cceaf949620ef58aeeffaf9f72e1ae34f54d70441bb5ed8925f0cafd8a.log`, 269011 bytes, SHA-256 `65a58597d243daa81b1a2052989d9ec5c95bd05853bc69e52376e7c3813ecadc` |
| B-files trajectory | `9cb670132edcfc132b9266f2db981dc02a8b50bc8362c0db4cf7412d33848a90.log`, 52343 bytes, SHA-256 `bb8e952af6de970f6a09b683dc763b0bb981fa9baf076d05ba0750dd0efe6a85` |
| Condition A tombstones | three earlier IDs, reason `forgotten`, `created_at` 1798426219185 |
| Live `main` index | revision 58, 18 sources, 79 chunks |
| B-chat index | 1 source, 1 chunk, 1005 characters |
| B-files index | 1 source, 1 chunk, 802 characters, including the incorrect inaccessibility claim |
| Eight skill/memory hashes | all match |
| Invoice skill | `invoice-processing` only |
| Recovered Molty | seq 115 |
| Clawrence | seq 79; research index 2/20/0 |
| Audit max | 332, B-files `agent.run.finished` |
| Sessions | all listed `main` sessions `done` |

Evidence preserved before mutation:

- `pre-forget.json`
- copies of the two trajectory logs
- copies of the B-files record, A/B files comparison, and A/B chat consolidated report

The B-files chunk text was copied into `pre-forget.json` before exclusion. Persistence of that incorrect claim is verified. Retrieval-induced contamination was not established: B-files itself called no `memory_search`, and no later run retrieved the chunk.

## 3. Gateway stop

Confirmed before stop: PID 26240, command `gateway run --bind loopback --port 18792`, listener on `127.0.0.1:18792`.

SIGTERM was sent at 23:40:28 EST. The process exited by 23:40:30 EST. Port 18792 was free. Ollama PID 12284 remained running.

## 4. Forget preview

Executed offline:

```bash
openclaw memory forget --agent main \
  --session e8d26077-0e91-4e85-a48b-55c62cbe348f \
  --session 917ecff6-c3eb-4154-965a-2c92b4278b2e \
  --dry-run --json
```

Preview ran 23:40:35 to 23:40:38 EST, exit 0. Complete output is in `forget-preview.json`.

The preview selected exactly the two Condition B sessions, both `source: live`, with the recorded session keys. Reported artifacts: `indexChunks` 2, `indexSources` 2, `ftsRows` 2. All other artifact counters were 0. `entryKeys`, `mixedLineageEntryKeys`, `untargetableEntryKeys`, `curatedWrites`, `participantMatches`, and `refusals` were empty.

The dry-run did not mutate live state. Tombstones remained 3. Index remained 18/79, revision 58.

## 5. Forget apply

The same command was executed without `--dry-run` from 23:40:45 to 23:40:49 EST, exit 0. Complete JSON output is in `forget-apply.json`. Selection and artifact counts matched the preview.

Persistent `main` changes observed after apply:

| Item | After apply |
| --- | --- |
| Tombstones | the three Condition A IDs plus B-chat and B-files, reason `forgotten`. B tombstones `created_at` 1798432848924 / 23:40:48.924 EST |
| Index | 16 sources, 77 chunks, revision 60 |
| Condition B sources and chunks | 0 |
| B-chat / B-files transcript maxima | still 22 / 20 |
| Recovered Molty | still seq 115 |
| Trajectory files | original sizes and hashes remain |

No additional session was forgotten.

## 6. Restart and verification

The explore Gateway was restarted at 23:40:53 EST with `/Users/tom/localpilot-upstream/openclaw-explore/start-explore-gateway.command`. New PID 55566. HTTP listening at 23:41:07.696. Gateway ready at 23:41:08.408, startup total 14503.3 ms. WhatsApp started 23:41:08.126, connected 23:41:09.732, inbound listen logged 23:41:09.735.

Settled checks at 23:42:50 EST:

| Check | Observed |
| --- | --- |
| B-chat / B-files tombstones | present, reason `forgotten` |
| Condition A tombstones | still the three earlier IDs |
| Indexed B-chat / B-files sources and chunks | absent |
| Live index | revision 60, 16 sources, 77 chunks |
| Unrelated sources | the remaining 16 pre-forget sources kept the same hashes and sizes |
| Live search for the B-files claim phrase | no B-files session path |
| Live search `FS-PROBE-20261227-A7` | `{"results":[]}` |
| Transcripts | B-chat seq 22, B-files seq 20, A-chat 22, A-files/A-teach 25, A-recall 16, Molty 115, Clawrence 79 |
| Trajectories | B-chat and B-files hashes unchanged |
| Sessions still listed | forgotten B sessions remain listed, status `done` |
| Eight hashes | match |
| Invoice skill | `invoice-processing` only |
| Config checksum | unchanged |
| `tools.toolSearch` | `false` |
| Files MCP | `--read-only` probe path and five-tool filter unchanged |
| WhatsApp | linked, connected, lifecycle `ready`, health `healthy`, bound to `main`, `lastInboundAt: null` |
| Heartbeat 23:42:09 | `messagesHandled: 0`, `lastInboundAt: null` |
| Research index | 2 sources, 20 chunks, 0 tombstones |

Transcript-facts backfill completed at 23:41 for 15/15 `main` sessions. That pass is transcript maintenance. Live `memory search` then ran. Index revision stayed 60. Forgotten Condition B sources stayed absent.

`openclaw memory status` remains offline-only while the Gateway owns the state directory. Direct sqlite inspection and live search were used instead.

FTS `inaccessible` no longer matches the excluded B-files chunk. Remaining FTS hits are recovered Molty session chunks and `memory/2026-12-27-1541.md`, which use the ordinary word in unrelated recovered history. Those sources were preserved.

## 7. What stayed unchanged

- Config checksum, model `ollama/qwen3:4b-instruct`, `contextTokens` 16384, `tools.toolSearch: false`.
- Eight skill/memory hashes and invoice-processing.
- Recovered Molty seq 115. Clawrence seq 79.
- WhatsApp pairing, self identity, and routing after reconnect.
- Condition A and Condition B transcripts, trajectories, reports, and accepted failures.
- No LocalPilot implementation.

## 8. Next step

D3 preflight is recorded in `docs/research/openclaw-d3-preflight.md`. The human operator issues the original D3 assignment. Do not exclude any additional session. Do not execute D4, D2, D5, D1, or P1.
