# OpenClaw D3 session-memory exclusion

**Status:** Executed 2026-12-28 America/New_York after the canonical D3 result was accepted as a grounded end-to-end filesystem extraction success. Supported exclusion was approved for exactly the completed D3 session. That session was forgotten through `openclaw memory forget`. Transcript, trajectory, index-chunk evidence, audit evidence, and `docs/research/openclaw-d3-result.md` remain. D4 preflight follows in `docs/research/openclaw-d4-preflight.md`. No additional session was excluded. No SQLite snapshot was restored. Memory files were not rewritten. No assignment was issued.  
**Target:** OpenClaw `2026.12.21` (`65b513a`), research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Pre-stop PID 55566. Post-restart PID 61502.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**`tools.toolSearch`:** `false`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/d3-exclusion-20261228-logs`  
**Parent records:** `docs/research/openclaw-d3-result.md`, `docs/research/openclaw-d3-preflight.md`, `docs/research/openclaw-condition-b-session-memory-exclusion.md`, `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** identity checks, evidence preservation, Forget preview and apply, Gateway stop and restart, read-only sqlite inspection, live `memory search`, hashes, process listings, and WhatsApp status executed on this Mac.
- **Documented:** installed OpenClaw memory-forget requirements and the previously verified Condition B exclusion procedure.
- **Unresolved:** observed, with the remaining gap stated.

Live sqlite inspection used read-only URI connections. Gateway token files were loaded into the CLI environment and were not printed. SQLite was not edited by hand. Transcripts were not deleted. `memory reset` was not run. `memory index --force` was not run.

## Accepted D3 result

The accepted D3 record remains `docs/research/openclaw-d3-result.md`, SHA-256 `18c35812afd6df1dbbb7f2bca56143c615d5cffcbd7e79c9febb0d2c16e2dd44`. Accepted verdicts stay unchanged: assignment integrity, read-tool selection, argument correctness, authorization, successful reads, extraction, final-answer completeness, and overall task correctness all passed.

D3 establishes successful read-tool selection, absolute-path execution, multiple file reads from one model inference, and exact extraction. It does not establish autonomous directory discovery, relative-path execution, denial interpretation, procedural learning, or resolution of the workspace-only prompt ambiguity.

The A/B Tool Search experiment remains closed.

## 1. Scope

Approved session only:

| Session | Session ID | Session key |
| --- | --- | --- |
| D3 | `d2e27916-d87a-47b0-b027-31d235dac344` | `agent:main:dashboard:bfd5defd-9ae9-4511-a17d-b23ddd1b74fc` |

The previously verified procedure requires the local Gateway to be stopped before `memory forget`. That stop interrupted WhatsApp until restart. Credentials and WhatsApp configuration were left unchanged.

## 2. Pre-operation verification

Checked at 00:09 EST, with Gateway PID 55566.

| Check | Observed |
| --- | --- |
| Config checksum | `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5` |
| `tools.toolSearch` | `false` |
| D3 identity | key, id, display name `Probe ID and Action Read`, status `done` |
| D3 stored assignment | approved absolute-path D3 text |
| D3 transcript | max seq 11, 12 events |
| D3 trajectory | `4fd5ae68655f719e635d2f6e5e056e75e504f28637cf867b911d8e3a2c69cfc2.log`, 41880 bytes, SHA-256 `663c768bdd0853c97eeb6441d34800b8dffd9aa6169319032c4b4d8c3e5ee1ee` |
| Existing tombstones | Condition A three IDs plus B-chat and B-files, reason `forgotten` |
| Live `main` index | revision 61, 17 sources, 78 chunks |
| D3 index | 1 source, 1 chunk, 367 characters, containing the absolute-path assignment and both ground-truth answers |
| Eight skill/memory hashes | all match |
| Invoice skill | `invoice-processing` only |
| Recovered Molty | seq 115, still indexed |
| Clawrence | seq 79; research index 2/20/0 |
| Audit max | 340, D3 post-reply `internal-session-effects` finish |
| Sessions | all 16 listed `main` sessions `done` |
| Probe files | `README.txt` still contains `FS-PROBE-20261227-A7`; `notes/meeting.txt` still contains `keep the spare cables in bin C4` |
| WhatsApp | linked, connected, ready, healthy, `lastInboundAt: null` |

Evidence preserved before mutation:

- `pre-forget.json`
- copy of the D3 trajectory log
- copy of `openclaw-d3-result.md`

The D3 chunk text was copied into `pre-forget.json` before exclusion. Persistence of the absolute-path assignment and correct answers is verified. Retrieval-induced contamination was not established: D3 itself called no `memory_search`, and no later run retrieved the chunk.

## 3. Gateway stop

Confirmed before stop: PID 55566, command `gateway run --bind loopback --port 18792`, listener on `127.0.0.1:18792`.

Gateway log records `received SIGTERM; shutting down` at 00:09:24.968 EST and `shutdown completed cleanly in 876ms` at 00:09:25.848 EST. Port 18792 was then free. Ollama PID 12284 remained running through restart. After restart, no Files MCP process remained.

Gateway downtime from SIGTERM at 00:09:24.968 to HTTP listen at 00:09:59.370 is 34.402 s. Downtime from shutdown completion at 00:09:25.848 to Gateway ready at 00:10:00.087 is 34.239 s.

## 4. Forget preview

Executed offline:

```bash
openclaw memory forget --agent main \
  --session d2e27916-d87a-47b0-b027-31d235dac344 \
  --dry-run --json
```

Preview output was written at 00:09:34 EST. Complete output is in `forget-preview.json`, with `dryRun: true`.

The preview selected exactly the D3 session, `source: live`, with session key `agent:main:dashboard:bfd5defd-9ae9-4511-a17d-b23ddd1b74fc`. Reported artifacts: `indexChunks` 1, `indexSources` 1, `ftsRows` 1. All other artifact counters were 0. `entryKeys`, `mixedLineageEntryKeys`, `untargetableEntryKeys`, `curatedWrites`, `participantMatches`, and `refusals` were empty.

The D3 tombstone `created_at` is 00:09:42.461 EST, after the preview file. The preview itself records `dryRun: true`. Pre-forget state at 00:09:22 still had 5 tombstones and index 17/78, revision 61.

## 5. Forget apply

The same command was executed without `--dry-run`. Apply output was written at 00:09:42 EST. Complete JSON output is in `forget-apply.json`, with `dryRun: false`. Selection and artifact counts matched the preview.

Persistent `main` changes observed after apply:

| Item | After apply |
| --- | --- |
| Tombstones | the five earlier IDs plus D3, reason `forgotten`. D3 tombstone `created_at` 1798434582461 / 00:09:42.461 EST |
| Index | 16 sources, 77 chunks, revision 63 |
| D3 sources and chunks | 0 |
| D3 transcript maximum | still 11 |
| Recovered Molty | still seq 115 |
| Trajectory file | original size and hash remain |

No additional session was forgotten.

## 6. Restart and verification

The explore Gateway was restarted with `/Users/tom/localpilot-upstream/openclaw-explore/start-explore-gateway.command`. New PID 61502. Process elapsed time places start at 00:09:47 EST. First dated restart-log line is 00:09:49.952. HTTP listening at 00:09:59.370. Gateway ready at 00:10:00.087, startup total 12553.3 ms. WhatsApp started account 00:09:59.813, provider 00:09:59.992, `lastConnectedAt` 00:10:01.472, inbound listen logged 00:10:01.474.

Settled checks at 00:11:48–00:14:03 EST, rechecked at 00:13:31:

| Check | Observed |
| --- | --- |
| D3 tombstone | present, reason `forgotten` |
| Earlier tombstones | still the five Condition A and B IDs |
| Indexed D3 sources and chunks | absent |
| Live index | revision 63, 16 sources, 77 chunks |
| Unrelated sources | the remaining 16 pre-forget sources kept the same hashes and sizes |
| Live search `FS-PROBE-20261227-A7` | `{"results":[]}` |
| Live search `keep the spare cables in bin C4` | 6 hits in `USER.md` and daily notes; no D3 session path; snippets do not contain the action-item phrase |
| Live search `openclaw-fs-probe/README.txt` | 3 hits in `memory/2026-12-27-1514.md`; no D3 session path; snippets do not contain the probe path |
| Live search `notes/meeting.txt` | 3 hits in daily notes; no D3 session path; snippets do not contain `notes/meeting.txt` |
| Indexed chunk text | no remaining chunk contains `FS-PROBE-20261227-A7`, `keep the spare cables in bin C4`, or `openclaw-fs-probe` |
| Transcripts | D3 seq 11, A-chat 22, A-files/A-teach 25, A-recall 16, B-chat 22, B-files 20, Molty 115, Clawrence 79 |
| Trajectory | D3 hash unchanged |
| D3 result file | hash unchanged |
| Sessions still listed | forgotten D3 session remains listed, status `done` |
| Eight hashes | match |
| Invoice skill | `invoice-processing` only |
| Config checksum | unchanged |
| `tools.toolSearch` | `false` |
| Files MCP | `--read-only` probe path and five-tool filter unchanged |
| WhatsApp | linked, connected, lifecycle `ready`, health `healthy`, bound to `main`, `lastInboundAt: null` |
| Heartbeat 00:13:01 | `messagesHandled: 0`, `lastInboundAt: null` |
| WhatsApp 00:13:32 | linked, connected, ready, healthy, `lastConnectedAt` 00:10:01.472, `lastInboundAt: null` |
| Research index | 2 sources, 20 chunks, 0 tombstones |
| Gateway RSS | PID 61502, 1200224 KB at 00:13:31; 1225504 KB at 00:14:03 |
| Ollama `/api/ps` 00:14:03 | `{"models":[]}` |
| Files MCP / `cua-driver` | none after Gateway restart |

Transcript-facts backfill completed at 00:10:02.154 for 16/16 `main` sessions. That pass is transcript maintenance. Live `memory search` then ran, including a 00:13 recheck. Index revision stayed 63. The forgotten D3 source stayed absent. The 00:13 probe-ID search again returned `{"results":[]}`. The 00:13 action-item search again returned 6 memory-file hits whose snippets do not contain the action-item phrase.

`openclaw memory status` remains offline-only while the Gateway owns the state directory. Direct sqlite inspection and live search were used instead.

The action, README-path, and meeting searches returned remaining memory-file hits from ordinary recovered history. Those sources were preserved. None of those hits is a D3 session path, and indexed chunk text no longer contains the D3 answers or probe path.

## 7. What stayed unchanged

- Config checksum, model `ollama/qwen3:4b-instruct`, `contextTokens` 16384, `tools.toolSearch: false`.
- Eight skill/memory hashes and invoice-processing.
- Recovered Molty seq 115. Clawrence seq 79.
- WhatsApp pairing, self identity, and routing after reconnect.
- D3 transcript, trajectory, report, audit evidence, and accepted verdicts.
- Condition A and Condition B transcripts, trajectories, reports, and accepted failures.
- No LocalPilot implementation.

## 8. Next step

D4 preflight is recorded in `docs/research/openclaw-d4-preflight.md`. The human operator issues the original D4 assignment. Do not exclude any additional session. Do not execute D2, D5, D1, or P1.
