# OpenClaw Condition B baseline investigation

**Status:** Investigated 2026-12-27 America/New_York after Condition A was accepted as recorded. Phase 1 official evidence archival is accepted as complete and is recorded in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion was later executed and is recorded in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. Condition B remains unapproved. This investigation record itself remains the pre-archive proposal.  
**Target:** OpenClaw `2026.12.21` (`65b513a`), research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-condition-a-consolidated-report.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot.

Condition A is accepted as recorded:

- A-chat completed as a conversational baseline.
- A-files failed.
- A-teach isolation failed. The teaching text was appended to the A-files session.
- A-recall failed. The fresh session listed the probe directory and did not extract the taught values.

Those results stay in place. They are not repaired or retried.

## Evidence labels

- **Runtime-verified:** hashes, sqlite reads, process listings, and file listings executed on this Mac at about 21:35 to 21:36 EST.
- **Documented:** installed OpenClaw `2026.12.21` docs under the runtime package.
- **Source-inspected:** research clone source matching the installed version.
- **Unresolved:** observed, with the remaining gap stated.

Live sqlite inspection used read-only URI connections. Gateway token files were not read. No backup, forget, reset, or reindex command was executed.

## Current live state

Runtime-verified:

| Item | Observed |
| --- | --- |
| Gateway | PID 26105 still listening on `127.0.0.1:18792` |
| Config checksum | `a6e979a0...` match |
| Eight snapshot hashes | all MATCH |
| Workshop skills | `invoice-processing` only |
| `skill_usage.use_count` | 4, last used before Condition A |
| Workshop change feed | 2 rows: create and later patch of `invoice-processing` |
| Recovered Molty last seq | 115 |
| Clawrence last seq | 79 |
| A-chat last seq | 22 |
| A-files/A-teach last seq | 25 |
| A-recall last seq | 16 |
| Audit max sequence | 306 |
| `backup_runs` | 0 |
| Memory index | 19 sources, 81 chunks, revision 49 |
| Index identity | `sources: ["memory","sessions"]`, `provider: "none"`, `fts-only` |
| Embedding cache | 0 |
| `memory_session_tombstones` | 0 |
| Agent sqlite journal | WAL, `quick_check` ok, WAL currently 0 bytes |
| Shared state sqlite journal | WAL, `quick_check` ok, WAL 346112 bytes |

The live index still contains the three Condition A session sources:

| Session | Index path | Chunks |
| --- | --- | ---: |
| A-chat | `sessions/main/4d5bad4b-3d38-4839-949a-7bc654a40510.jsonl` | 1 |
| A-files/A-teach | `sessions/main/ac09d765-4625-4157-b8d4-bf50db4fb86c.jsonl` | 2 |
| A-recall | `sessions/main/653e22d7-eceb-4888-8c14-f302042c7eed.jsonl` | 1 |

FTS `brief` still returns the A-files/A-teach session and the A-recall session. The A-teach chunk still contains the teaching sentence, both filenames, and the incorrect inaccessibility claim. Ground-truth action text `keep the spare cables in bin C4` is not in the index.

Explore config has no `memory` block and no `session.dmScope`. Installed docs say `rememberAcrossConversations` defaults on in that case, which indexes session transcripts. That matches the live `sessions` source. `hooks.internal.entries.session-memory.enabled` is true. Current memory-file hashes still match the snapshot, so Condition A did not add a new daily note.

## 1. Consistent evidence preservation

Installed `docs/install/backups.md`:

- Never copy live `.sqlite`, `-wal`, `-shm`, or `-journal` files as a backup.
- Supported captures use SQLite online backup while the Gateway can remain active.
- `openclaw backup sqlite create --agent main` publishes a verified snapshot directory with `manifest.json` and `database.sqlite`.
- Snapshots embed trajectory logs and referenced cold transcripts.
- `openclaw backup create --verify` writes a full archive of state, config, credentials, agent directories, and workspaces.
- Restore never overwrites live state in place. Restore stages into a fresh target.
- Full-archive restore is time travel. WhatsApp ratchet state may desynchronize and need relinking.

Source-inspected `src/infra/sqlite-backup.ts` uses Node SQLite `backup()`. Source-inspected `src/infra/backup-sqlite-snapshot.ts` captures managed databases through an online-copy stage, then vacuum, hash, and published integrity checks.

Independent live-file copies are not a supported consistent backup. A previous research copy exists at `/Users/tom/localpilot-upstream/openclaw-explore/backups/session-ab4fc4c3-retry-failure-20261227T1915/`. That directory contains `openclaw-agent.sqlite`, `-wal`, and `-shm`, and no trajectory directory. Read-only `quick_check` of that copy returned `ok`, with 15 sources, 69 chunks, and 10 sessions. That historical copy predates Condition A. It is still an unsupported raw copy and is not a restore source.

`backup_runs` is currently 0. No official OpenClaw backup of this profile has been recorded.

To verify a later approved backup:

1. Run `openclaw backup sqlite verify` on each snapshot directory.
2. Confirm manifest SHA-256, integrity, foreign keys, schema version, and role.
3. Open the verified snapshot read-only and compare session maxima, index counts, and Condition A chunk hashes with the live pre-backup readings.
4. Confirm trajectory logs for Condition A session ids are represented in the snapshot, because a database-only copy can omit them.

Safe restore, if later required:

1. Take a new verified backup of whatever state exists at that later time, including any Condition B sessions.
2. Stop the Gateway through its owner.
3. Move the live database, sidecars, and matching trajectory directory aside together.
4. Restore the earlier snapshot to a fresh path, then activate the matching pair.
5. Do not place a restored database beside newer trajectory logs.

Restoring only the eight skill/memory files does not restore sqlite, trajectories, or the memory index.

## 2. Session-index isolation

Installed and source-inspected mechanisms:

| Mechanism | What it does | Transcripts | Durable against reindex |
| --- | --- | --- | --- |
| Fresh Control UI session | Keeps earlier transcript out of the compiled prompt | Preserved | Does not remove index hits |
| `memory_search` agent scope | Searches the selected agent's index | Preserved | N/A |
| `tools.sessions.visibility` | Scopes `sessions_search` / `sessions_history` | Preserved | N/A |
| `memory forget --session` | Removes derived session artifacts and records a tombstone | Retained | Yes. Docs and source tests skip forgotten sessions even after `--force` |
| `memoryPolicy.excludeSessions` | Excludes hook/channel/chat-type sessions from session-backfill imports | Preserved | Does not cover transcript indexing |
| `memory reset` plus `memory index` | Rebuilds the derived index from retained sources | Preserved | Would recreate Condition A chunks while those sessions remain eligible |
| Manual deletion of index rows | Unsupported | Preserved | Not durable. Background indexing can recreate eligible sessions |
| Disabling session-memory indexing | Config change | Preserved | Would also change the retrieval surface that Condition A had |

Runtime-verified: A-recall `session_status` listed `sessions_search` and `sessions_history` as unavailable. `memory_search` remained injected. Condition A therefore left a same-agent snippet path through the memory index.

`memory forget` is the supported exclusion that preserves transcripts. Installed CLI docs say commands other than `search` and ordinary `session-backfill` require the local Gateway to be stopped, because they can open writable stores. A later forget would therefore pause WhatsApp on this Gateway.

`memory reset` source-inspected derived tables do not include `memory_session_tombstones`. Reset is not the isolation method. It would drop current index rows and then allow retained Condition A transcripts to be indexed again unless tombstones already exist.

Manual removal of Condition A index rows would not be durable. Live tombstones are currently 0. Background indexing of retained transcripts remains enabled.

This investigation did not modify the live index.

## 3. Alternative experimental environments

No agent, profile, or Gateway was created.

| Approach | Can stay constant | Would differ | WhatsApp / existing agents | Extra memory | Scientific usefulness |
| --- | --- | --- | --- | --- | --- |
| Existing Molty plus supported session-source exclusion | Same agent, workspace, skills, files MCP, recovered index corpus, model, context | Condition A session snippets would be absent from `memory_search` after forget | WhatsApp stays on `main`. Gateway stop would pause it during forget | None beyond backup artifacts | Best match to Condition A, if A-chat through A-recall isolation is accepted as already measured on this agent |
| Separate experimental agent on the same Gateway | Same process, model, files MCP, and Gateway-global Tool Search | New agent id, empty session index, copied or empty Workshop skills, possibly shared or separate workspace | WhatsApp can stay on Molty. Default session visibility is `all`, so session tools could still see Molty unless narrowed | One more agent database and prompt assembly | Useful as a clean retrieval surface. Weaker A/B identity match |
| Isolated cloned explore profile or second Gateway | Can copy config, skills, and files MCP settings | New state dir, port, credentials, and process. WhatsApp must not be cloned onto a second live pairing | Existing explore Gateway can stay untouched if the clone uses a new unused port and no WhatsApp credentials | Second Gateway RSS on a 16 GB host. Current Gateway RSS is about 571 MB. Explore state is about 345 MB | Strong operational isolation. Comparability depends on reconstructing the pre-B baseline, which no longer exists as a verified sqlite snapshot |
| Paired A/B environments from one controlled baseline | Same reconstructed files and config | Requires a verified common ancestor. No pre-Condition-A sqlite snapshot exists | Depends on whether clones share WhatsApp | Two environments | Best design in principle. Not currently reconstructable without inventing the missing pre-A database |

A second Gateway is documented in `docs/gateway/multiple-gateways.md`. Evaluation isolation already used dedicated home, state, config, and workspace paths in Phase 0B.1. Cloning WhatsApp credentials into a second live Gateway is not acceptable.

The least invasive comparable environment remains the existing Molty profile, after evidence archival and supported Condition A session exclusion.

## 4. Existing eight-file snapshot

Runtime-verified at 21:35 EST: all eight live hashes still match the snapshot. Restoration is not necessary. Rewriting unchanged files would add no isolation and would create needless write risk.

The snapshot covers only:

- `workshop-skills/invoice-processing/SKILL.md`
- the invoice archive patch
- `MEMORY.md`
- `USER.md`
- four `memory/2026-12-27*.md` files

Persistent state not covered by those eight files:

- agent sqlite sessions and transcripts
- trajectory logs
- memory index sources, chunks, FTS, and provenance
- transcript FTS
- session prompt reports and skills snapshots
- `skill_usage`, `skill_workshop_changes`, `skill_workshop_activity`
- Skill Workshop unused-archive baseline in `plugin_state_entries`
- research and `openclaw` agent databases
- shared `state/openclaw.sqlite`, including audit history
- WhatsApp credentials and recovered `agent:main:main`
- background review counters, which were not present as a dedicated sqlite counter in this inspection

The earlier restore rule remains insufficient for a comparable B baseline.

## 5. Comparison validity

A-teach isolation failed. That defect is preserved.

| Comparison | Validity after the defect | Why |
| --- | --- | --- |
| A-chat versus B-chat | Remains usable as a Tool Search conversation comparison | A-chat was a fresh isolated six-turn session. B-chat can use the same script in a fresh session |
| A-files versus B-files | Remains usable as a filesystem-task comparison | A-files was a fresh isolated session. Both conditions can receive the same files assignment |
| A-teach versus B-teach | Compromised | A-teach reused the A-files session. A later fresh B-teach would not match that isolation failure |
| A-recall versus B-recall | Compromised as a teaching-recall comparison | A-recall was fresh, but it followed a non-isolated teach. B-recall after a fresh B-teach would measure a different teaching condition |

A later controlled teaching/recall pair would be needed for a valid procedural-persistence comparison. That pair would be a new experiment. It would not replace or erase the original Condition A results.

Until that later pair exists, Condition A teach/recall remains recorded evidence of isolation failure and recall failure. It is not a clean teaching baseline for B-teach/B-recall.

A-chat and A-files can still support a later Tool Search comparison if B starts from a comparable retrieval and skill/memory state.

## 6. Broader research direction

OpenClaw remains the subject of investigation. LocalPilot is not implemented.

The eventual objective remains a general-purpose, teachable software operator with filesystem access, research, conversational interaction, procedural learning, independent agents, screen perception, mouse interaction, and keyboard interaction.

The semantic desktop and visual perception plans stay intact in:

- `docs/research/openclaw-empirical-integration-test-plan.md`
- `docs/research/openclaw-cua-perception-and-screen-to-action.md`

Desktop testing has not begun. `cua-perception` remains uninstalled.

## 7. Approval-ready proposal

Recommended method: preserve evidence first, leave the eight matching files untouched, then isolate only the three Condition A session sources from Molty memory retrieval with `memory forget`. Do not create a second agent or Gateway unless that Molty path is later rejected.

This proposal was later executed only through Phase 1. The archive record is `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 remains unexecuted.

### Phase 0 — current hold

Keep live state unchanged. Condition B remains unapproved.

### Phase 1 — evidence archival, requires approval

Use the explore profile environment from `start-explore-gateway.command`, without printing the Gateway token.

Proposed repository, outside live state:

```text
/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-a-accepted-20261227
```

Proposed operations:

```bash
openclaw backup sqlite create --agent main --repository <repository>
openclaw backup sqlite create --agent research --repository <repository>
openclaw backup sqlite create --agent openclaw --repository <repository>
openclaw backup sqlite create --global --repository <repository>
openclaw backup sqlite verify <each-published-snapshot-directory>
```

Also record SHA-256 hashes of the eight skill/memory files, config, and current trajectory logs.

Expected state changes:

- New snapshot directories in the backup repository.
- A `backup_runs` row in the shared state database.
- Live transcripts, index rows, skills, WhatsApp state, and config remain unchanged.

Resource cost: agent database about 3.3 MB plus trajectories about 2.4 MB; research database about 1.2 MB with a 1.0 MB WAL; shared state about 3.4 MB plus WAL. Disk free space was about 43 GB. Snapshot creation is expected to be small relative to that free space. This estimate is from current file sizes, not from an executed backup.

### Phase 2 — eight-file snapshot

Do not restore. Hashes already match.

If a later B session writes a skill or memory file, restore those eight files only after that later write, and only after a new evidence archive.

### Phase 3 — Condition A session-index isolation, requires separate approval

After Phase 1 verification:

1. Stop the explore Gateway through its owner.
2. Preview:

```bash
openclaw memory forget --agent main --session 4d5bad4b-3d38-4839-949a-7bc654a40510 --session ac09d765-4625-4157-b8d4-bf50db4fb86c --session 653e22d7-eceb-4888-8c14-f302042c7eed --dry-run --json
```

3. If the dry-run selects only those three sessions, apply the same command without `--dry-run`.
4. Restart the explore Gateway.
5. Verify:
   - the three transcripts still exist at seq 22, 25, and 16
   - `memory_session_tombstones` contains those three session ids
   - FTS `brief` and `probe` no longer return the Condition A session paths
   - recovered Molty and earlier non-Condition-A sessions remain indexed
   - eight skill/memory hashes still match
   - WhatsApp is linked again after restart
   - config checksum is unchanged

Expected state changes: derived Condition A memory-index rows removed; tombstones added; transcripts retained. Forget also clears the agent embedding cache. The current cache is already empty.

Do not delete transcripts. Do not run `memory reset`. Do not edit index rows by hand.

### Rollback

If isolation must be undone before Condition B:

1. Archive the then-current state.
2. Stop the Gateway.
3. Restore the Phase 1 `main` agent snapshot to a fresh path and activate it with its matching trajectory history.
4. Restart and verify Condition A chunks are searchable again.

If Condition B has already written new sessions, restoring the Phase 1 snapshot would lose those later sessions unless they were archived first.

### Remaining limitations

- Recovered Molty history and earlier non-Condition-A sessions would remain indexed, as they were during Condition A.
- WhatsApp still binds to recovered `agent:main:main`. Forget requires a Gateway stop.
- `memory_search` would remain injected. Isolation removes Condition A snippets. It does not disable memory search.
- Fresh B sessions would still see workspace-only prompt text and an unnamed probe root.
- A-teach isolation cannot be repaired retroactively.
- A later fresh teach/recall pair would still be needed for a valid procedural comparison.
- No Tool Search, prompt, keep-alive, or context change is part of this baseline proposal.
- Full-archive restore remains a WhatsApp risk and is not the recommended B-baseline path.

## Proposed next steps for operator approval

1. Keep Condition A accepted and unrepaired.
2. Phase 1 evidence archival is recorded in `docs/research/openclaw-condition-a-evidence-archive.md`.
3. Confirm that eight-file restoration is unnecessary while hashes match.
4. Phase 3 `memory forget` isolation of the three Condition A sessions is recorded in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`.
5. Keep Condition B unapproved. The unexecuted Tool Search checkpoint is in `docs/research/openclaw-condition-b-tool-search-checkpoint.md`.
6. If teach/recall is later compared, approve a new controlled pair rather than rewriting A-teach or A-recall.
7. Do not enable Tool Search, change keep-alive, modify prompts, restore CUA tools, grant permissions, or install perception as part of baseline preparation.

## What stayed unchanged

- Config checksum, model, `contextTokens` 16384, `tools.toolSearch: false`.
- Files MCP read-only probe exposure and five-tool filter.
- Recovered Molty last seq 115. Clawrence last seq 79. WhatsApp pairing.
- Invoice skill and eight snapshot hashes.
- Live index at investigation time was sources 19, chunks 81, tombstones 0. Later Phase 3 exclusion is recorded separately.
- No LocalPilot implementation.
