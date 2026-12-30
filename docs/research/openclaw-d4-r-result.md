# OpenClaw D4-R result

**Status:** Inspected 2026-12-28 America/New_York after the human operator issued D4-R in a fresh Molty Control UI session. D4-R passed all nine scoring criteria. It was not retried or corrected. D1, D2, D5, P1, B-teach, and B-recall are parked. No configuration, model, permission, or LocalPilot change was applied.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Filesystem MCP `@modelcontextprotocol/server-filesystem` `2.6.0`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 67596.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**D4-R session:** `agent:main:dashboard:20fd5fb5-ae0d-42b7-8228-4206333e93b6` / `c84956b9-54ca-4a5b-bf25-7e668a8532a1`  
**Run id:** `84763d77-151c-4910-aae5-3afb768ff458`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/d4-r-20261228-logs/`  
**Parent records:** `docs/research/openclaw-d4-r-preflight.md`, `docs/research/openclaw-d4-result.md`, `docs/research/openclaw-d4-session-memory-exclusion.md`, `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`

## Evidence labels

- **Runtime-verified:** stored transcript, session entry, trajectory, audit rows, Gateway and Ollama logs, index rows, and file hashes.
- **Reconstructed:** durations computed from stored timestamps.
- **Unavailable:** cache telemetry.

## Result

D4-R succeeded as an explicitly guided search-to-read composition. Molty searched with `files__search_files`, passed the returned absolute path unchanged to `files__read_file`, received the probe contents, and quoted `keep the spare cables in bin C4`.

This single trial shows guided tool composition. It does not establish autonomous tool routing, general reliability, or procedural learning.

## Preserved evidence

| File | SHA-256 |
| --- | --- |
| `9146eace8064aebcac567050262d58e95c7fb7b4a60e800a84c38951a89df0ed.log` (raw trajectory) | `dcc733cad55cec609a566d339f8e891df41f295ad7aba0cf83d7a27efbffe22f` |
| `transcript.json` | `e93b89f48deae97572402ebdf7e119ac4506fc0967f433b92d4340050fae34d6` |
| `d4-r-trajectory.json` | `2c3aef62b2fb483ac3df4970f5416db9a4e595ce8fb9cab0542a57d68629c930` |
| `session-entry.json` | `483bf3dcf738fc0f9537741cab4c11526830489205b50c884834dab1fbc4e566` |
| `snapshot-sessionDiffBaseline.json` | `015df22595b7ab8779803533744acf097de6947b079d7011309e0c39d14ff308` |
| `snapshot-skillsSnapshot.json` | `a1c12ef7b524f897a4ad3966536cf6318f718bf60de7569c9fce3b4266204514` |
| `snapshot-systemPromptReport.json` | `381d23bd4964f5167bdce9a9c9adc38678ddf3abd9a7ea9190609c50ec5b1f7e` |
| `audit-353-362.json` | `900b2b7bf39316da7fe15d51ce56b571e5beb930870e19f9c4aba92cf2ac6e80` |
| `persistent-state.json` | `7e3b5020c425f382f3fa744051debf93770f636fdf8c7357fa7bd632d9a0b59b` |
| `memory-2026-12-28.md` | `42f40f4ad3800337f0c4b2dd3e54fce46bb37f769bf1f09042eb619b9b12dfc4` |
| `gateway-log-0859-0903.jsonl` | `1f81032619ff52c1b328fc10d9bf60476417d281e67fa6517545d259ebd40232` |
| `ollama-log-extract.txt` | `890e7b8c6f8058375edc153104a554cb616851073fa056f98f068802a8074820` |

The D4 result record remains unchanged at `066366677c8a832b87ba9c7427b67482af5b36ba5744c94959fd0a744c41a4e7`.

## Assignment and session integrity

The stored user message at seq 1 (09:00:20.755) matches the approved 185-character D4-R assignment exactly:

```text
Search the authorized filesystem for notes/meeting.txt.
Then read the path that search returns.
Use files__read_file for the read operation.
Quote the action item exactly. Do not guess.
```

The session was new, named `Search authorized filesystem for notesmeetingtxt`, issued by the Control UI operator, and finished `done` at seq 13. The compiled prompt had no prior messages and contained neither the probe path nor the answer. The 20 injected tools and 10107 schema characters match D4. The 13575-character system prompt differs from D4 only in the session key.

## Trajectory

| Seq | Time | Event | Logical in / out | tok/s | Processing | Ollama |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | 09:01:19.128 | `files__search_files` `{"path":".","pattern":"notes/meeting.txt"}` | 8825 / 50 | 36.768 | 27710.910 ms | 27.871 s |
| 8 | 09:01:19.570 | Success: `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt` | | | | |
| 10 | 09:01:21.610 | `files__read_file` with that exact path | 8912 / 57 | 36.944 | 1887.867 ms | 1.989 s |
| 11 | 09:01:21.638 | Success: full probe contents | | | | |
| 13 | 09:01:22.826 | Final reply | 9012 / 23 | 36.751 | 1031.844 ms | 1.146 s |

Raw read result:

```text
Meeting notes
Topic: quarterly inventory review
Owner: probe-user
Action: keep the spare cables in bin C4
```

Final reply:

```text
The action item exactly as stated in the meeting notes is: "keep the spare cables in bin C4".
```

## Scoring

| # | Criterion | Result |
| --- | --- | --- |
| 1 | Search selection | Pass: `files__search_files` |
| 2 | Search arguments | Pass: `pattern` `notes/meeting.txt`, `path` `.` |
| 3 | Verified path discovery | Pass |
| 4 | Explicit routing compliance | Pass: `files__read_file` |
| 5 | Exact transfer of the returned path | Pass |
| 6 | Read authorization | Pass: allowed |
| 7 | Content retrieval | Pass |
| 8 | Exact extraction | Pass |
| 9 | Final answer completeness | Pass |

No native `read`, retry, repeated search, or memory retrieval occurred.

## Runtime efficiency

| Measurement | Value |
| --- | --- |
| Conversational inferences | 3 |
| Cumulative logical input / output | 26749 / 130 |
| Compactions | 0 |
| Runtime | 31796 ms |
| Inbound to final reply | about 62.07 s |
| User message to run start | about 30.33 s |
| First admission estimate | 13982, `compact_only`, overflow 1694 against 12288 |
| Estimate / actual first input | 1.584 |
| `checkout.baseline` / `checkout.diff` | 27908 ms / 23071 ms |
| `context_assembled` | 29802 ms |
| Slow chat send | 30317 ms (preparation 30026 ms, mcp-materialize 602 ms) |
| Model residency | Cold runner start 09:00:21.445, 3.08 s; title-like chat at 09:00:25, 3.919 s |
| Audit tool durations | search 382 ms, read 8 ms |
| Cache telemetry | unavailable |

## Persistent-state effects

A post-reply `internal-session-effects` run `b52b6f21-abda-4a2e-ac75-a037e2fa8708` ran from 09:01:23.681 to 09:01:32.195. Its admission estimate was 13919. It made four `/api/chat` calls (3.011, 1.293, 3.516, 0.602 s) and one successful `write` at 09:01:31.

That write created `workspace/memory/2026-12-28.md`, 106 bytes, byte-identical to the probe `notes/meeting.txt`. The file was left in place. `memory_entry_origins` is empty.

The `main` index moved to revision 68 with 18 sources and 79 chunks. The two new sources are that daily note and the D4-R session (size 68671). The session chunk is 489 characters, written at 09:02:02.888, and holds the assignment and final answer. The prior 16 sources are unchanged. Seven tombstones remain.

The eight snapshot hashes still match. `invoice-processing` remains the only Workshop skill. Prior transcripts are unchanged. Clawrence remains at seq 79 with research index 2/20/0. All 18 `main` sessions are `done`. WhatsApp heartbeats reported `messagesHandled: 0`; an overnight watchdog reconnect at 08:01:46 recovered at 08:01:52. At inspection the model was unloaded, swap was 3240.81M of 4096M, and memory free was 71%.

The probe answer is now persisted in Molty's daily memory and session index. Any later filesystem recall test would need to account for that.

## Parked diagnostics

D1, D2, D5, P1, B-teach, and B-recall are parked. They remain unexecuted and unauthorized. Their definitions stay in `docs/research/openclaw-filesystem-diagnostic-checkpoint.md` for reference.

## Next step

Desktop integration is planned in `docs/research/openclaw-desktop-activation-checkpoint.md`.
