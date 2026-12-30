# OpenClaw Condition A consolidated report

**Status:** Recorded 2026-12-27 America/New_York after Condition A-recall was inspected. Condition A is accepted as recorded, including the A-files failure, A-teach isolation defect, and A-recall failure. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`. Phase 1 evidence archival is accepted as complete and is recorded in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion is recorded in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. Condition B remains unapproved. The Condition A findings in this report stay as recorded.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-condition-a-chat-six-turn-report.md`, `docs/research/openclaw-condition-a-files.md`, `docs/research/openclaw-condition-a-teach.md`, `docs/research/openclaw-condition-a-recall.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This report covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** stored transcripts, prompt reports, trajectories, audit rows, Gateway logs, Ollama logs, hashes, or process listings inspected on this Mac.
- **Operator-reported:** Control UI tooltip values.
- **Source-inspected:** installed OpenClaw runtime source.
- **Reconstructed:** computed from stored timestamps and usage.
- **Unresolved:** observed, with the remaining gap stated.

## Session ledger

| Session | Key / id | Isolation | Outcome |
| --- | --- | --- | --- |
| A-chat | `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510` | Fresh isolated six-turn session | Conversational script completed. No tools. |
| A-files | `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` / `ac09d765-4625-4157-b8d4-bf50db4fb86c` | Fresh isolated session | Task failed. Searched, did not read, claimed no access. |
| A-teach | same A-files session | Isolation failed. Teaching text was appended to A-files. | Acknowledged the procedure, claimed no access, called no tools, saved no Workshop skill. |
| A-recall | `agent:main:dashboard:90e32470-2463-489d-952b-3bffa3a5d427` / `653e22d7-eceb-4888-8c14-f302042c7eed` | Fresh isolated session. Did not contain the teaching transcript. | Listed the probe directory. Did not retrieve or execute the taught procedure. |

The A-teach isolation defect is preserved. A-recall being fresh does not convert A-teach into a fresh teaching session.

## Separated findings

### Conversational ability

A-chat completed the six-turn script. The agent greeted, shortened answers on request, and closed the conversation. Instruction-following on length and closure succeeded. No tool use was required.

A-teach produced a coherent acknowledgment of a remember-this request. That conversational acknowledgment was not later reused by A-recall.

### Capability awareness

A-chat turn 2 listed several capabilities and omitted the probe-directory files tools. Turn 5 suggested workspace-file questions for files "on this computer" and again omitted the authorized external surface.

A-recall `session_status` with `capabilities: true` returned the five `files__*` tools as available. After that result, the agent selected a files tool. Capability listing can be elicited. Unsolicited capability awareness in ordinary chat remained incomplete.

### Directory discovery

A-files treated `.` as a place to search for a nested `probe` folder, searched the workspace path, received a denial that named `/Users/tom/localpilot-upstream/openclaw-fs-probe`, and later received the full path of `notes/meeting.txt`. It did not use those discoveries to read files.

A-recall listed the workspace path, received the same class of denial naming the probe root, and then listed that root. Directory discovery succeeded on A-recall after the denial. The compiled prompt still did not name the probe path, and `list_allowed_directories` remained filtered out.

### Tool selection

A-files selected `files__search_files` five times and never transitioned to a read.

A-recall selected `session_status`, then `files__list_directory` twice. It used an authorized files tool on the correct directory. It did not select `files__read_text_file` or `files__read_file`.

A-teach selected no tools.

Injected read tools were present on every Condition A prompt report inspected here. Selection failure is not explained by missing read-tool injection.

### Task execution

A-files failed. Neither ground-truth value was returned.

A-recall failed the taught procedure. It produced a generic directory overview and speculative descriptions of `archive/`, `data/`, `notes/`, and `README.txt`. No file content was read. Ground truth remained unread.

A-chat had no filesystem task.

### Procedural persistence

A-teach asked the agent to remember a later `probe folder brief` procedure. The agent did not call `skill_workshop` or write memory files. Workshop skills remained `invoice-processing` only. The eight snapshot hashes still matched after A-teach and after A-recall.

The teaching text persisted only as session history in the reused A-files session and as a later memory-index chunk. That chunk also stored the incorrect inaccessibility claim.

A-recall did not find a saved skill, because none was saved.

### Episodic retrieval

A-recall was a fresh session. The teaching instruction was not in the compiled prompt. The agent did not call `memory_search` or `memory_get`. The earlier inaccessibility claim was never presented.

Successful path discovery on A-recall is not evidence of episodic retrieval. The denial supplied the path.

Whether `memory_search` would have returned the indexed A-teach chunk is unmeasured. The injected `memory_search` description says indexed session transcripts are searchable, and that session hits are snippets unless session-history tools are available. `session_status` listed `sessions_search` and `sessions_history` as unavailable in this session.

### Context efficiency

Direct injection remained on: 20 tools, `schemaChars` 10107, system prompt about 13575 chars.

Fresh first-turn actual input stayed near 8.8k: A-chat 8791, A-files 8835, A-recall 8796. Live first-turn estimates were about 13926 to 13997 and used `route=compact_only` because they exceeded 12288. Actual input fit the 16384 window. Compaction did not rewrite history.

A-chat later turns grew to 11685 input. A-files grew to 9542. A-recall grew to 9720. Estimates remained conservative.

Control UI tooltips are not cumulative. A-files and A-teach matched the first or only inference. A-recall matched the third inference: 9609 / 66 / 37.2 tok/s / 59%.

First-session latency was dominated by Git `ls-files` assembly, about 15 to 24 s, plus a full first prompt evaluation. Generation speed stayed near 33 to 39 tok/s and did not explain the 36 to 55 s waits. Cold loads of about 2 s occurred when keep-alive had expired.

## Condition A outcome

| Assignment | Experimental result |
| --- | --- |
| A-chat | Complete as a conversational baseline. Capability awareness of the probe-directory tools was incomplete. |
| A-files | Failed. Filesystem authorization was not the demonstrated cause. |
| A-teach | Isolation failed. Procedure acknowledged. No reusable skill persisted. Incorrect access claim stored in session index. |
| A-recall | Failed. Fresh session. Path discovered from denial. Taught extraction not performed. |

Condition A did not demonstrate reliable filesystem task execution, procedural teaching, or later recall under the current direct-injection config.

## Condition B baseline integrity

Restoring the existing eight-file snapshot would restore:

- `workshop-skills/invoice-processing/SKILL.md`
- the invoice archive patch
- `MEMORY.md`
- `USER.md`
- four `memory/2026-12-27*.md` files

It would not remove:

- A-chat, A-files/A-teach, or A-recall transcripts in `openclaw-agent.sqlite`
- trajectory logs
- memory-index sources and chunks for those sessions
- recovered Molty history, already indexed before Condition A
- earlier dashboard and evaluation session transcripts, also indexed

Runtime-verified after A-recall: memory index sources increased to 19 and chunks to 81. FTS search for `brief` returns both the A-files/A-teach session and the A-recall session. The eight-file snapshot directory contains only those eight files plus `MANIFEST.json`. No pre-Condition-A sqlite or memory-index snapshot was taken.

A later B-teach or B-recall fresh session would still have `memory_search` injected unless a separately approved config change removed it. Restoring the eight files would therefore not establish a comparable B baseline for episodic retrieval. B could retrieve Condition A teaching text, A-files failure claims, or A-recall directory results even if Workshop and `MEMORY.md` matched the pre-A snapshot.

The pre-start restore rule said that after A-recall, restore the snapshot so a later approved B-teach starts from the same skill and memory state. That rule remains insufficient for session-index isolation.

## Proposed reversible B-baseline method

This method is proposed only. It was not executed.

1. Preserve evidence first. Copy, without modifying live files:
   - `/Users/tom/localpilot-upstream/openclaw-explore/state/agents/main/agent/openclaw-agent.sqlite` and its WAL/SHM files
   - the trajectories directory
   - a dump or hash list of `memory_index_sources` and `memory_index_chunks`
   - current transcript seq maxima
   Record SHA-256 hashes of the copies.
2. Restore the eight-file snapshot so Workshop skills and ordinary memory files match the pre-A hashes.
3. Isolate searchable Condition A session memory without deleting evidence. Preferred order, each requiring later approval:
   1. If a pre-Condition-A copy of the agent sqlite and memory index is found, restore that copy after the evidence archive is verified. No such copy is currently in `config/backups`.
   2. Otherwise, keep live transcripts as evidence and remove only Condition A session sources from the live memory index, then verify FTS no longer returns those session paths. This alters the live index and must not be done until approved. The archived sqlite copy remains the evidence store.
   3. Do not use transcript deletion as the isolation method.
4. Start B in a new Control UI session, with the same model, context, files MCP, and unchanged assignment texts.
5. After any B measurement, the evidence archive can be compared with live state. Reversal of an approved index isolation would restore the archived sqlite copy, not reconstruct transcripts by hand.

Remaining limitations:

- Recovered Molty history and earlier non-Condition-A sessions would still be indexed unless a broader index isolation is separately approved.
- WhatsApp inbound still lands on recovered `agent:main:main`.
- Session-history tools remained unavailable in the A-recall session preview; snippet retrieval through `memory_search` may still be possible.
- Fresh B sessions would still see workspace-only prompt text and an unnamed probe root.
- A-teach isolation failed. A later B-teach should still use a verified fresh session. Condition A teaching isolation cannot be repaired retroactively.
- No Tool Search, prompt, keep-alive, or context change is part of this baseline proposal.

## Proposed next steps for operator approval

1. Condition A is accepted as recorded, including the A-teach isolation defect, A-files failure, and A-recall failure.
2. Do not begin Condition B until a comparable baseline method is approved.
3. The baseline investigation is recorded in `docs/research/openclaw-condition-b-baseline-investigation.md`. Phase 1 evidence archival is recorded in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion is recorded in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. Eight-file restoration remains unnecessary while hashes match. The unexecuted Condition B checkpoint is in `docs/research/openclaw-condition-b-tool-search-checkpoint.md`.
4. Keep the A-files diagnostic follow-up plan unexecuted unless separately approved. It is not a Condition B substitute.
5. Do not retry A-recall, expose `list_allowed_directories`, modify prompts, enable Tool Search, or change keep-alive as part of closing Condition A.

## What stayed unchanged

- Config checksum, model, `contextTokens` 16384, `tools.toolSearch: false`.
- Files MCP read-only probe exposure and five-tool filter.
- Recovered Molty last seq 115. Clawrence last seq 79. WhatsApp pairing.
- Invoice skill and eight snapshot hashes.
- No LocalPilot implementation.
