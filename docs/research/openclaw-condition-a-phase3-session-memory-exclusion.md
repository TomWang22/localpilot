# OpenClaw Condition A Phase 3 session-memory exclusion

**Status:** Executed 2026-12-27 America/New_York after Phase 1 archival was accepted and Phase 3 supported session-memory exclusion was approved. Exactly three Condition A sessions were forgotten through `openclaw memory forget`. Transcripts and trajectory evidence remain. Condition B remains unapproved. Tool Search was not enabled. No assignment was issued.  
**Target:** OpenClaw `2026.12.21` (`65b513a`), research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Pre-stop PID 26105. Post-restart PID 26240.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**SQLite repository:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-accepted-20261227`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-phase3-20261227-logs`  
**Parent records:** `docs/research/openclaw-condition-a-evidence-archive.md`, `docs/research/openclaw-condition-b-baseline-investigation.md`  
**Condition B checkpoint:** `docs/research/openclaw-condition-b-tool-search-checkpoint.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** supported backup verify, Forget preview and apply, Gateway stop and restart, read-only sqlite inspection, live `memory search`, hashes, process listings, and WhatsApp status executed on this Mac.
- **Documented:** installed OpenClaw `2026.12.21` docs.
- **Source-inspected:** research clone source matching the installed version.
- **Unresolved:** observed, with the remaining gap stated.

Live sqlite inspection used read-only URI connections. Gateway token files were loaded into the CLI environment and were not printed. SQLite was not edited by hand. Transcripts were not deleted. Memory was not reset. `memory index --force` was not run.

## 1. Phase 1 acceptance

Phase 1 archival is accepted as complete for the intended Condition A/B investigation.

The unpublished `--agent openclaw` snapshot remains an explained exception. Runtime-verified `openclaw agents list` reports only `main` and `research`. The live `openclaw` agent database was left untouched. Read-only inspection after Phase 3 still found 0 transcript sessions, 0 index sources, 0 index chunks, and 0 tombstones. No unsupported backup was attempted.

The three published snapshots were re-verified before mutation and again after restart. Official `openclaw backup sqlite verify` returned `ok: true` for `main`, `research`, and global. Artifact SHA-256 values remain:

| Database | Snapshot | Artifact SHA-256 |
| --- | --- | --- |
| `main` | `.../2026-12-28T02-39-30-009Z-b8c890b0-bb40-49f9-8cd7-bd10f781e69f` | `dd38333fd535b1a61c661d69370ae83cab639043d8cb4e98aa159b50c4b00452` |
| `research` | `.../2026-12-28T02-39-32-819Z-1014951e-0827-4b71-b599-3a09328db9f0` | `dfffc03f5270988690925d42e8471750c9de3b3751de92916efb17d38e9f5371` |
| global | `.../2026-12-28T02-39-46-656Z-28a17a88-01c7-4ceb-a479-1a343911e7fe` | `0edea5f08ab3bde7dc94e0ebdb4daf00e663fd972168f92281fd05932cc6e7e5` |

The `main` snapshot still contains the complete Condition A transcript maxima and trajectory evidence: A-chat seq 22 / 42 events, A-files/A-teach seq 25 / 24 events, A-recall seq 16 / 13 events. Snapshot index remains 19 sources and 81 chunks, with 0 tombstones.

## 2. Pre-operation verification

Checked at 21:49 EST, with the explore Gateway still PID 26105.

| Check | Observed |
| --- | --- |
| Snapshots | all three published snapshots verified |
| Condition A maxima | 22 / 25 / 16 |
| Recovered Molty | `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` seq 115 |
| Clawrence | `84eb5e74-baea-4f5b-ade7-94902bd1b5b5` seq 79 |
| Live `main` index | 19 sources, 81 chunks, tombstones 0, revision 49 |
| Config checksum | `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5` |
| Eight skill/memory hashes | all match |
| Session status | all listed sessions `done` |
| Global audit max | 306 |
| Assignment / learning | none in progress |

Host measurements at 21:49:46 EST:

| Item | Observed |
| --- | --- |
| Gateway RSS | PID 26105, 1197056 KB |
| Memory free percentage | 74% |
| Pages free | 29053 |
| Swap | 5120.00M total, 3868.31M used |
| Ollama | PID 12284; `/api/ps` `{"models":[]}` |
| Files MCP | two Gateway-supervised `--read-only` processes, PIDs 11738 RSS 27344 KB and 17551 RSS 50896 KB, plus supervisor children |
| Listener | only the explore Gateway on 18792 |

Immediately before stop, Gateway RSS was 1197088 KB. Pages free had dropped to 4471. Swap used remained 3868.31M. `/api/ps` remained empty.

## 3. Gateway stop

The explore Gateway LaunchAgent is not loaded. `openclaw gateway stop` targets the service manager, so the established owner process was stopped directly.

Confirmed before stop: PID 26105, command `gateway run --bind loopback --port 18792`, listener on `127.0.0.1:18792`.

SIGTERM was sent at 21:49:54 EST. The process exited by 21:49:58 EST. Port 18792 was free. Ollama PID 12284 remained running. Files MCP children exited with the Gateway. WhatsApp was interrupted as an authorized consequence of this stop. Credentials and WhatsApp configuration were left unchanged.

## 4. Forget preview

Executed offline after the Gateway released the state directory:

```bash
openclaw memory forget --agent main \
  --session 4d5bad4b-3d38-4839-949a-7bc654a40510 \
  --session ac09d765-4625-4157-b8d4-bf50db4fb86c \
  --session 653e22d7-eceb-4888-8c14-f302042c7eed \
  --dry-run --json
```

Preview ran 21:50:03 to 21:50:06 EST, exit 0. Complete output is in `forget-preview.json`.

The preview selected exactly the three Condition A sessions, all `source: live`, with the recorded session keys:

| Session ID | Session key |
| --- | --- |
| `4d5bad4b-3d38-4839-949a-7bc654a40510` | `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` |
| `ac09d765-4625-4157-b8d4-bf50db4fb86c` | `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` |
| `653e22d7-eceb-4888-8c14-f302042c7eed` | `agent:main:dashboard:90e32470-2463-489d-952b-3bffa3a5d427` |

Reported artifacts: `indexChunks` 4, `indexSources` 3, `ftsRows` 4. All other artifact counters were 0. `entryKeys`, `mixedLineageEntryKeys`, `untargetableEntryKeys`, `curatedWrites`, `participantMatches`, and `refusals` were empty.

The dry-run did not mutate live state. Tombstones remained 0. Index remained 19/81. Hashes remained unchanged. The preview matched the investigated scope, so apply was allowed.

## 5. Forget apply

The same command was executed without `--dry-run` from 21:50:16 to 21:50:19 EST, exit 0. Complete output is in `forget-apply.json`. Selection and artifact counts matched the preview.

Persistent `main` changes observed after apply:

| Item | After apply |
| --- | --- |
| Tombstones | exactly the three Condition A session IDs, agent `main`, reason `forgotten`, `created_at` 1798426219185 / 21:50:19.185 EST |
| Index | 16 sources, 77 chunks, revision 51 |
| Condition A sources and chunks | 0 |
| FTS `brief` and `probe` | empty |
| Condition A transcript maxima | still 22 / 25 / 16 |
| Recovered Molty | still seq 115 and still indexed |
| Remaining session sources | the 10 non-Condition-A `main` sessions |
| Research / Clawrence | seq 79, index 2/20, tombstones 0 |
| Eight hashes | match |
| Invoice skill | `invoice-processing` remains the only workshop skill |
| Trajectory sidecars | A-chat 268095 bytes, A-files/A-teach 96699 bytes, A-recall 46816 bytes |

No SQLite edit, transcript deletion, memory reset, unrelated session removal, tombstone reversal, or eight-file restore was performed.

## 6. Restart and verification

The explore Gateway was restarted at 21:50:28 EST with `/Users/tom/localpilot-upstream/openclaw-explore/start-explore-gateway.command`. New PID 26240.

Immediate and settled checks used read-only sqlite inspection, live `memory search`, `mcp status` / `mcp show`, Gateway health, channel status, and session listings. Settled exclusion was rechecked at 21:52–21:53 EST.

| Check | Observed |
| --- | --- |
| Condition A transcripts | remain listed, seq 22 / 25 / 16, status `done` |
| Trajectory sidecars | original sizes remain; `main` snapshot still holds 42 / 24 / 13 events |
| Tombstones | exactly the three intended session IDs |
| Live index | 16 sources, 77 chunks, revision 51 |
| Condition A sources/chunks | absent |
| FTS `brief` / `probe` | empty |
| Live search `brief` / `probe` | `{"results":[]}` |
| Live search `invoice` / `Molty` | remaining memory-file hits; no Condition A paths |
| Recovered Molty | seq 115, source present, 25 chunks |
| Unrelated earlier sessions | remaining `main` session sources still indexed |
| Clawrence | seq 79, research index 2/20, tombstones 0 |
| Invoice skill | intact |
| Eight hashes | match |
| Config checksum | unchanged; `tools.toolSearch` remains `false` |
| Files MCP config | `--read-only` probe path and five-tool filter unchanged |
| Bindings | `whatsapp` `accountId: *` to `main` |
| WhatsApp | linked, connected, lifecycle `ready`, health `healthy`, existing self identity |

`main` still lists 13 sessions, including the three forgotten Condition A sessions. Forget retains transcripts.

### Background indexing

`hooks.internal.entries.session-memory.enabled` remains true.

Observed after restart:

1. Transcript-facts backfill completed at 21:50:57 EST: 13/13 `main` sessions. That pass is transcript maintenance. It is not a memory-index rewrite.
2. Live `memory search` then ran for `brief` and `probe`, and later again after the settled wait. Documented search finishes pending indexing. Both searches returned no hits. Revision stayed 51. The three tombstones remained. Condition A sources and chunks stayed absent.
3. Remaining session-source hashes and mtimes still carry their earlier sqlite fingerprints. Catch-up did not rewrite those sources.
4. Gateway logs after 21:50 EST contain no `session-startup-catchup` completion line and no catch-up failure line.
5. Source-inspected corpus listing filters forgotten session IDs before indexing.

Exclusion remaining after the live searches is the observed indexing check. A later wall-clock wait alone was not treated as that check. `memory index --force` was not run.

`openclaw memory status` remains offline-only while the Gateway owns the state directory. Direct sqlite inspection and live search were used instead.

## 7. Restart performance evidence

Measurements are observational. RSS change is not treated as a leak. Keep-alive, model configuration, polling, and runtime behavior were left unchanged.

| Point | Time | Gateway | Host / Ollama / MCP |
| --- | --- | --- | --- |
| Before stop | 21:49:46 EST | PID 26105, RSS 1197056 KB | free 74%; swap 5120.00M / 3868.31M used; Ollama empty; 2 Files MCP processes |
| Pre-stop | 21:49:54 EST | PID 26105, RSS 1197088 KB | pages free 4471; swap unchanged; Ollama empty |
| Listen ready | 21:50:34 EST | about 7 s after launch | WhatsApp still starting on the first health sample |
| Gateway ready log | 21:50:41.407 EST | startup total 12946 ms; ready `rssMb` 1401.9 | HTTP listening logged at 21:50:40.524 |
| WhatsApp reconnect | start 21:50:40.941, connected 21:50:43.996 | 3055 ms from lastStartAt to lastConnectedAt | inbound listen logged 21:50:43.998; CLI WhatsApp ready 21:50:44 |
| Settled | 21:52:37 EST | PID 26240, RSS 1168256 KB | free 74%; pages free 6316; swap 4096.00M / 2647.19M used; Ollama empty; no Files MCP process |
| Later idle | 21:53:27 EST | PID 26240, RSS 1195264 KB | swap unchanged from 21:52:37; Ollama empty; no Files MCP or `cua-driver` process |

Ollama serve remained PID 12284. The serve log still records `OLLAMA_KEEP_ALIVE:5m0s`.

macOS swap size changed from 5120.00M before stop to 4096.00M after restart. That change is recorded as observed. Its cause was not inferred.

Immediate startup RSS from the Gateway ready line is higher than the later settled `ps` RSS. Those figures come from different measurement points and are recorded separately.

## 8. Files MCP after restart

Configured authorization and tool exposure are unchanged: read-only filesystem MCP against `/Users/tom/localpilot-upstream/openclaw-fs-probe`, include list `list_directory`, `search_files`, `get_file_info`, `read_text_file`, `read_file`.

Before stop, two supervised Files MCP processes were running. After restart, idle process listing found no Files MCP process. Documented earlier tool reports already said MCP tools appear after an agent run discovers them. No assignment was issued to force MCP start. Runtime process presence after a later files assignment remains unverified for this restart.

`cua-driver` remains configured with the earlier read-tool filter. No `cua-driver` process was running. CUA tools remain unrestored to Molty `alsoAllow`.

## 9. What stayed unchanged

- Config checksum, model `ollama/qwen3:4b-instruct`, `contextTokens` 16384, `tools.toolSearch: false`.
- Eight skill/memory hashes and invoice-processing.
- Recovered Molty seq 115. Clawrence seq 79.
- WhatsApp pairing, self identity, and routing after reconnect.
- Condition A transcripts, trajectories, and accepted failures.
- Phase 1 snapshots.
- Untouched `openclaw` agent database.
- Independent desktop, procedural learning, filesystem, messaging, and multi-agent tracks.
- No LocalPilot implementation.

## 10. Next checkpoint

Condition B execution remains unapproved. The unexecuted Tool Search change and rollback procedure are in `docs/research/openclaw-condition-b-tool-search-checkpoint.md`.

Do not enable Tool Search, issue assignments, modify prompts, change models or context size, alter keep-alive, restore CUA tools, install perception, grant permissions, create agents, launch additional Gateways, or execute D1–D4 without a later approval.
