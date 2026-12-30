# OpenClaw Condition A evidence archive

**Status:** Executed 2026-12-27 America/New_York after Phase 1 official evidence archival was approved. Phase 1 archival is accepted as complete, including the explained `openclaw` snapshot refusal. Phase 3 session-memory exclusion was later executed and is recorded in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. Condition B remains unapproved. This archive record itself remains the Phase 1 evidence record.  
**Target:** OpenClaw `2026.12.21` (`65b513a`), research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**SQLite repository:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-accepted-20261227`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-accepted-20261227-logs`  
**Parent records:** `docs/research/openclaw-condition-b-baseline-investigation.md`, `docs/research/openclaw-condition-a-consolidated-report.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** supported backup and verify commands, read-only sqlite inspection, hashes, process listings, Gateway and WhatsApp status, and session listings executed on this Mac. Snapshots were created at about 21:39 EST. Verification and continuity were rechecked at 21:46 EST.
- **Documented:** installed OpenClaw `2026.12.21` docs.
- **Source-inspected:** research clone source matching the installed version.
- **Unresolved:** observed, with the remaining gap stated.

Live sqlite inspection used read-only URI connections. Gateway token files were loaded into the CLI environment and were not printed. Independent live `.sqlite`, `-wal`, and `-shm` copies were not used as the backup mechanism.

## 1. Supported backups

The explore profile environment from `start-explore-gateway.command` was used. The repository mode is `700`.

Commands executed:

```bash
openclaw backup sqlite create --agent main --repository /Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-accepted-20261227 --json
openclaw backup sqlite create --agent research --repository /Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-accepted-20261227 --json
openclaw backup sqlite create --agent openclaw --repository /Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-accepted-20261227 --json
openclaw backup sqlite create --global --repository /Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-accepted-20261227 --json
```

`main`, `research`, and the global state database published snapshots. `--agent openclaw` failed:

```text
Unknown agent id "openclaw". Run openclaw agents list to see configured agents.
```

Runtime-verified: `openclaw agents list` reports only `main` (Molty) and `research` (Clawrence). Source-inspected `resolveConfiguredAgentId` accepts only configured agent ids. The live file `/Users/tom/localpilot-upstream/openclaw-explore/state/agents/openclaw/agent/openclaw-agent.sqlite` still exists. Read-only inspection found user_version 48, integrity `ok`, 0 sessions, and 0 index sources or chunks. No trajectory directory exists beside that database. No raw file copy was substituted for the refused official snapshot.

The first `backup sqlite list` failed because operator logs had been written inside the snapshot repository. Those logs were moved to the sibling `-logs` directory. Subsequent list and verify succeeded.

Each successful create recorded a `backup_runs` row. The refused `openclaw` create recorded a failed row. Pre-backup `backup_runs` was 0. Live `backup_runs` is now 4.

## 2. Published snapshots

Each snapshot is a directory containing `manifest.json` and `database.sqlite`. Official `openclaw backup sqlite verify <snapshot> --scratch <private-dir> --json` returned `ok: true` for every published snapshot. Computed artifact SHA-256 matched the manifest. Snapshot files have no `-wal` or `-shm` sidecars. Snapshot journal mode is `delete`.

| Database | Snapshot path | Created | Role | Schema | Artifact SHA-256 | Manifest SHA-256 | Size |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| `main` | `.../2026-12-28T02-39-30-009Z-b8c890b0-bb40-49f9-8cd7-bd10f781e69f` | 2026-12-28T02:39:30.009Z / 21:39:30 EST | agent / `main` | user_version 48 | `dd38333fd535b1a61c661d69370ae83cab639043d8cb4e98aa159b50c4b00452` | `72d5447887ca7de1b82766fc5c398c9a6fa6bb56ccffb0d270d6372d1937db2f` | 5988352 |
| `research` | `.../2026-12-28T02-39-32-819Z-1014951e-0827-4b71-b599-3a09328db9f0` | 2026-12-28T02:39:32.819Z / 21:39:32 EST | agent / `research` | user_version 48 | `dfffc03f5270988690925d42e8471750c9de3b3751de92916efb17d38e9f5371` | `255938083f0fbd284ac9c5f2238ca828ed91f1165b9330a6128b8be6ef734bc3` | 1634304 |
| global | `.../2026-12-28T02-39-46-656Z-28a17a88-01c7-4ceb-a479-1a343911e7fe` | 2026-12-28T02:39:46.656Z / 21:39:46 EST | global | user_version 42 | `0edea5f08ab3bde7dc94e0ebdb4daf00e663fd972168f92281fd05932cc6e7e5` | `ff87f95b090c351920cc3e4e0232a702e9d75da8485b5371cff24ce981c9ee9c` | 3387392 |

Independent read-only checks on each published `database.sqlite`:

| Database | `PRAGMA integrity_check` | `PRAGMA foreign_key_check` rows | `schema_meta` |
| --- | --- | --- | --- |
| `main` | `ok` | 0 | role `agent`, schema 48, agent `main`, app `2026.12.21` |
| `research` | `ok` | 0 | role `agent`, schema 48, agent `research`, app `2026.12.21` |
| global | `ok` | 0 | role `global`, schema 42, app `2026.12.21` |

Installed docs say verification checks the manifest, SHA-256, integrity, foreign keys, schema version, and role. The verify JSON reports `ok` and the manifest. The integrity and foreign-key results above are the independent sqlite checks on the published artifacts.

### Durations

Original create wall times were not retained as a timed log file. Observed sequence times:

| Operation | Snapshot `createdAt` | `backup_runs.created_at` | Outcome |
| --- | --- | --- | --- |
| `main` create | 21:39:30.009 EST | 21:39:31.016 EST | ok |
| `research` create | 21:39:32.819 EST | 21:39:33.312 EST | ok |
| `openclaw` create | none | 21:39:34.826 EST | failed |
| global create | 21:39:46.656 EST | 21:39:47.094 EST | ok |

The whole create sequence completed between 21:39:30 and 21:39:47 EST. Rechecked verify wall times at 21:46 EST were 1.00 s for `main`, 0.98 s for `research`, and 1.00 s for global.

### Atomicity

These are three separately published, transactionally consistent database snapshots. They are not one globally atomic snapshot across `main`, `research`, `openclaw`, and the global state database.

The supported mechanism snapshots one selected database at a time. The published timestamps differ. The global snapshot was taken after the `main` and `research` successes and the failed `openclaw` attempt, so it contains those three `backup_runs` rows. Cross-database atomicity is not claimed.

## 3. Snapshot versus live comparison

Compared at 21:46 EST. Discrepancies are reported. None were corrected.

### Session transcript maxima

`main` live and `main` snapshot maxima match:

| Session | Max seq |
| --- | ---: |
| Recovered Molty `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` | 115 |
| A-chat `4d5bad4b-3d38-4839-949a-7bc654a40510` | 22 |
| A-files/A-teach `ac09d765-4625-4157-b8d4-bf50db4fb86c` | 25 |
| A-recall `653e22d7-eceb-4888-8c14-f302042c7eed` | 16 |
| Other main sessions | unchanged from the pre-backup maxima |

`research` live and snapshot last seq remain 79 for `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`.

### Condition A sources and chunk hashes

Live and `main` snapshot match:

| Session | Index path | Source hash | Chunk SHA-256 |
| --- | --- | --- | --- |
| A-chat | `sessions/main/4d5bad4b-3d38-4839-949a-7bc654a40510.jsonl` | `sqlite:1798423548256:50f0b8a09970b522ac89986d2633d14c1cebccfafe3d7f05b70a5adcaa4f71ae` | `675d8dc727f37746e1368b57fad1b7779683df49e4928a4c159176242331a504` |
| A-files/A-teach | `sessions/main/ac09d765-4625-4157-b8d4-bf50db4fb86c.jsonl` | `sqlite:1798424363837:2a26a8ff8c8d2fe0cf95172958c707e4077ee3795c7bce9d20f80199973a92fa` | `b0b71357d5fb18cbfe0d818b9265e7bda95799ee5f89330a3d1ef7197a9fef61`, `b9056dc72736b2b7ed10c4343200efc6e8275bc843d1c6cfc2f8f95f6aaae5fc` |
| A-recall | `sessions/main/653e22d7-eceb-4888-8c14-f302042c7eed.jsonl` | `sqlite:1798424880636:133275a0d7f2167479953728c45f094af04a08ddcb8e75df19f38b9146828935` | `931574e52c92cf0dde9ed2b3531f48618f3fae5a6078b4f5029443defd6be569` |

Live FTS `brief` still returns the A-files/A-teach path and the A-recall path. Live FTS `probe` still returns those same two paths.

### Memory index and tombstones

| Store | Sources | Chunks | Tombstones | Revision |
| --- | ---: | ---: | ---: | ---: |
| live `main` | 19 | 81 | 0 | 49 |
| `main` snapshot | 19 | 81 | 0 | 49 |
| live `research` | 2 | 20 | not required for this archive | |
| `research` snapshot | 2 | 20 | | |

`main` snapshot index identity remains `sources: ["memory","sessions"]`, `provider: "none"`, `fts-only`. Embedding cache remains 0. Provenance rows remain 81. `memory_entry_origins` remains 0.

### Trajectory evidence

Live `main` and `research` sqlite tables `trajectory_runtime_events` are empty because the current events live in sidecar logs under `<database>.trajectories/`. The supported snapshots embed those logs.

`main` snapshot contains 421 trajectory events and 39 archive runs across all 13 sessions. Live log record counts match snapshot event counts for every session:

| Session | Snapshot events |
| --- | ---: |
| A-chat `4d5bad4b-3d38-4839-949a-7bc654a40510` | 42 |
| A-files/A-teach `ac09d765-4625-4157-b8d4-bf50db4fb86c` | 24 |
| A-recall `653e22d7-eceb-4888-8c14-f302042c7eed` | 13 |
| Recovered Molty `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` | 188 |

`research` snapshot contains 77 events for `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`, matching the live research trajectory log.

Cold-transcript archive tables in the `main` snapshot remain empty. Current transcripts were already inside the agent database.

Live `main` sqlite size remains 3342336 bytes. The `main` snapshot is larger because trajectories were embedded. That size difference is expected.

### Workshop and usage

Live and global snapshot:

- `skill_usage`: `invoice-processing`, `use_count` 4, last used before Condition A, agent `main`
- `skill_workshop_changes`: 2
- `skill_workshop_activity`: one `invoice-processing` row for `main`

Filesystem listing still shows only `.archive` and `invoice-processing` under Workshop skills.

### Global discrepancies

| Item | Live after archival | Global snapshot |
| --- | --- | --- |
| `backup_runs` | 4 | 3 |
| Audit max / count | 306 / 306 | 306 / 306 |
| `agent_databases` | `main`, `openclaw`, `research` | same three registrations |

The live global database now also contains the successful global snapshot row. The global snapshot itself does not contain that later row. Audit sequence did not advance during backup recording. These differences are expected from sequential per-database capture plus later recording of the global snapshot. They were left in place.

## 4. Config, skills, memory, and prompts

Config checksum remains `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`. Config mtime remains 19:11:10 EST.

All eight skill/memory hashes still match. Restoration was not performed.

| Path | SHA-256 |
| --- | --- |
| archive patch `invoice-processing` | `2a32321f48d1e07f610c7e43548a943878b4b0d6e1d3f525adc0ed2b39bdc713` |
| `workshop-skills/invoice-processing/SKILL.md` | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| `workspace/MEMORY.md` | `811823825c06f5194f9467ad23e3c39cc4054be4e2b20ff758aed9822cf793f2` |
| `workspace/USER.md` | `b1826bc4653a026c8e4c9d0f570136c3eab34ed62ff5ef595199a748dc3268f2` |
| `workspace/memory/2026-12-27-1514.md` | `a8d7fa2176dd1c98df20c89036afbc967fc871269458808931b7af45f3e78afb` |
| `workspace/memory/2026-12-27-1541.md` | `7af9522ccdefabecf80c597a31d5a5e879b33821e8014bd6649e0b8726dc37bc` |
| `workspace/memory/2026-12-27-1918.md` | `0fa745ccced13f3aa5d8b8d7139b5ed332e193a4487c76e26e4dc77f27fc963e` |
| `workspace/memory/2026-12-27.md` | `2e4efa8cb63d6b192e711790c4bebc58e8bf98aca34f12a9f575985995af07a3` |

Workspace prompt files were not rewritten. Observed hashes:

| Path | SHA-256 | mtime |
| --- | --- | --- |
| `workspace/AGENTS.md` | `792de76d163228f0fd8fbaab01da65fc90f63ad79173cb32ba9ecedb6c8929f6` | 15:37:49 EST |
| `workspace/SOUL.md` | `3446434cfa9c461e94eabd657e891e7a7e59a8c6288237fb7120700475607b5b` | 15:06:55 EST |
| `workspace/IDENTITY.md` | `0a8e45ee678771733ccadd5c2af751514530262dc7be0f5b8e0c5c432e9c9cac` | 15:06:55 EST |

## 5. Operational continuity

Checked after archival, without an assignment or WhatsApp test message.

| Item | Observed |
| --- | --- |
| Explore Gateway | PID 26105 still listening on `127.0.0.1:18792` and `[::1]:18792`. `gateway status` RPC `ok: true`. LaunchAgent remains not loaded. |
| Gateway RSS | about 1.00 GB at 21:46 EST. Earlier Condition A records were lower. The process remained the same PID. |
| WhatsApp | enabled, linked, running, connected, lifecycle `ready`, health `healthy`. Binding remains `whatsapp` `accountId: *` to `main`. |
| Recovered sessions | `agent:main:main` present, last seq 115. `agent:research:main` present, last seq 79. CLI status `done`. |
| Condition A sessions | A-chat, A-files/A-teach, and A-recall remain listed and retain seq 22, 25, and 16. Index chunks remain present. |
| Workshop | `invoice-processing` remains the only skill |
| Files MCP | two Gateway-supervised `--read-only` processes against `/Users/tom/localpilot-upstream/openclaw-fs-probe`, five-tool filter unchanged |
| `tools.toolSearch` | `false` |
| Model / context | `ollama/qwen3:4b-instruct`, `contextTokens` 16384, `num_ctx` 16384 |
| Keep-alive | current Ollama serve log still records `OLLAMA_KEEP_ALIVE:5m0s`. `ollama ps` was empty at 21:46 EST, after keep-alive expiry from the 21:28 A-recall activity. |
| Permissions | `tools.profile` `minimal`, `fs.workspaceOnly` true, exec deny, elevated disabled, deny list unchanged |
| CUA | no `cua-driver` process. CUA tools remain unrestored. |
| `memory status` | refused while the Gateway owns the state directory. Direct sqlite inspection was used instead. |

`openclaw memory status` is offline-only. That refusal did not mutate state.

## 6. Phase 3 procedure, later executed

Phase 3 was unapproved when this archive was written. The procedure below is the supported Condition A session-memory exclusion prepared at Phase 1. It was later executed and is recorded in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`.

Use the same explore environment. Do not print the Gateway token.

The explore Gateway is a `gateway run` process, PID 26105. `gateway status` reports the LaunchAgent as not loaded. Stop that process through its owner, wait until port 18792 is free and state ownership is released, then run the offline memory commands.

### Exact commands

1. Confirm current evidence still matches this archive, including the eight hashes, Condition A maxima, and index counts.
2. Stop the explore Gateway. Do not use `memory forget` while the Gateway is running.
3. Preview:

```bash
openclaw memory forget --agent main \
  --session 4d5bad4b-3d38-4839-949a-7bc654a40510 \
  --session ac09d765-4625-4157-b8d4-bf50db4fb86c \
  --session 653e22d7-eceb-4888-8c14-f302042c7eed \
  --dry-run --json
```

4. Continue only if `sessionResolutions` selects those three sessions and the artifact counts match the current derived Condition A data. Current `main` origins are 0, so lineage-based memory-file entry removal may be empty. Session index chunks are the expected Condition A hits.
5. If the preview is accepted, apply the same command without `--dry-run`.
6. Restart with `/Users/tom/localpilot-upstream/openclaw-explore/start-explore-gateway.command`.
7. Verify exclusion immediately and again after background indexing resumes.

Do not delete transcripts. Do not run `memory reset`. Do not edit index rows by hand. Do not forget recovered Molty `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` or Clawrence `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`.

### Full scope of `memory forget --session`

Documented and source-inspected:

The command selects sessions by exact ID or key in one agent store. A real purge records those session IDs as forgotten, then removes derived artifacts. Source-inspected `markMemoryForgotten` writes `memory_session_tombstones` before `purgeForgottenMemory` deletes selected chunks, sources, and the agent embedding cache.

Removed or rewritten derived artifacts can include:

- promotion-marker entries and session-reference sections in memory files
- whole extra lines that contain exact selected corpus snippets
- selected session-corpus lines
- transcript index chunks and their full-text and vector rows
- matching `memory_index_sources` rows
- short-term entries and ingestion seen-hash scopes
- origin rows
- matching content in leftover Dreaming rewrite backups
- the selected agent's entire embedding cache, even when the current cache is already empty
- stale index records for internal dreaming-narrative, cron, and heartbeat sessions

Retained or out of scope:

- original session transcripts and retained archives
- reminders
- other agents' indexes
- exports and external backups
- untracked paraphrases
- freeform files listed only in `curatedWrites`
- future sessions with new IDs

Docs state that repeating the purge does not lift the exclusion. Transcript indexing, including `memory index --force`, skips forgotten sessions. `memory search` and session-backfill also skip them.

Current explore state relevant to that scope: Condition A content is present as session-index chunks. Ordinary memory-file hashes still match the pre-Condition-A snapshot. Origins are 0. The dry-run report is required before any apply, because that report is the supported inventory of what the live store would actually remove.

### Tombstone reversal

No supported unforget or tombstone-reversal command exists in the installed CLI, installed memory docs, or memory-core CLI source. Production tombstone code inserts rows and does not delete them. Docs say repeating Forget does not undo exclusion, and removing an admission-policy rule does not undo it.

Restoring the Phase 1 `main` snapshot is a different operation. It would replace the later agent database with the archived Condition A database and matching trajectory history. It is not a targeted tombstone reversal. If later sessions exist, that restore would lose them unless they were archived first. Full-archive restore remains a WhatsApp ratchet risk and is not the recommended reversal path.

If Phase 3 later needs to be undone before Condition B:

1. Archive the then-current state with the supported sqlite backup.
2. Stop the Gateway through its owner.
3. Restore the Phase 1 `main` snapshot to a fresh path.
4. Activate that database with its matching trajectory history.
5. Restart and verify the three Condition A sources and chunk hashes are searchable again.

### Verifying exclusion after background indexing resumes

`hooks.internal.entries.session-memory.enabled` remains true. After Gateway restart, background session-memory indexing can resume.

Verify with the Gateway running only after restart, using read-only sqlite inspection first:

1. The three Condition A transcripts still exist at seq 22, 25, and 16.
2. `memory_session_tombstones` contains those three session IDs for agent `main`.
3. The three Condition A source paths are absent from `memory_index_sources`, `memory_index_chunks`, and FTS.
4. FTS `brief` and `probe` no longer return those Condition A paths.
5. Recovered Molty and earlier non-Condition-A sessions remain indexed.
6. Eight skill/memory hashes still match.
7. Config checksum is unchanged.
8. WhatsApp is linked again.

Then wait long enough for ordinary background indexing, or run an approved later search that causes indexing to finish, and repeat steps 2 through 5. Exclusion remains effective only if the tombstones are still present and the Condition A paths stay absent after that later indexing pass. `memory index --force` is also documented to skip forgotten sessions, but that command is a later offline operation and is not part of this Phase 1 approval.

`memory search` can run while the Gateway is up. It was not used here, because search can finish pending indexing.

## 7. Separate experimental tracks

These remain distinguishable:

- Original A-chat and A-files scripts stay the Tool Search comparison baseline. Condition B remains unapproved.
- Original A-teach and A-recall findings stay preserved, including the isolation defect. A future controlled teaching/recall pair would be a separate experiment.
- Filesystem diagnostic variants D1–D4 remain unexecuted in `docs/research/openclaw-condition-a-files-diagnostic-follow-up-plan.md`.
- Screen perception and visual grounding remain in `docs/research/openclaw-cua-perception-and-screen-to-action.md`.
- Accessibility-based semantic interaction, mouse interaction, and keyboard interaction remain in `docs/research/openclaw-empirical-integration-test-plan.md`. Desktop testing has not begun.
- Human demonstration and procedural teaching remain in `docs/research/openclaw-executable-procedures-and-demonstration-learning.md`.
- Multi-agent operation and capability sharing remain in `docs/research/openclaw-multi-agent-operation-investigation.md`.
- Conversational supervision and messaging remain in the recovered Molty baseline and messaging investigations.
- Runtime and context efficiency on the M2 Pro 16 GB host remain a separate measurement track.

No capability in those tracks was made dependent on Condition B succeeding.

## Proposed next approval checkpoint

1. Keep Condition A accepted and unrepaired.
2. Phase 1 archival is accepted as complete, including the explained `openclaw` snapshot refusal.
3. Phase 3 session-memory exclusion is recorded in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`.
4. The unexecuted Condition B Tool Search checkpoint is in `docs/research/openclaw-condition-b-tool-search-checkpoint.md`.
5. Keep Condition B unapproved.
6. Do not enable Tool Search, change keep-alive, modify prompts, restore CUA tools, grant permissions, or install perception without a later approval.

## What stayed unchanged

- Config checksum, model, `contextTokens` 16384, `tools.toolSearch: false`.
- Files MCP read-only probe exposure and five-tool filter.
- Recovered Molty last seq 115. Clawrence last seq 79. WhatsApp pairing and routing.
- Invoice skill and eight snapshot hashes.
- Phase 1 live index was sources 19, chunks 81, tombstones 0. Later Phase 3 exclusion is recorded separately.
- Condition A transcripts, trajectories, and failures remain. Snapshot copies still contain the Condition A indexed chunks.
- No LocalPilot implementation.
