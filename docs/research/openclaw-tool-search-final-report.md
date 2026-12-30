# OpenClaw Tool Search final report

**Status:** Accepted and consolidated 2026-12-27 America/New_York after the completed Condition A/B conversational and filesystem comparison. Tool Search rollback was executed and verified. The verified rollback and this report were later accepted, and the A/B Tool Search experiment is closed. Live checksum remains `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`. `tools.toolSearch` is `false`. Condition B session-memory exclusion is recorded in `docs/research/openclaw-condition-b-session-memory-exclusion.md`. D3 preflight is recorded in `docs/research/openclaw-d3-preflight.md`. D4, D2, D5, D1, P1, B-teach, B-recall, prompt changes, model/context/keep-alive changes, permission grants, CUA restore, perception install, new agents, and LocalPilot implementation remain unauthorized.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition A / restored checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition B checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**Condition B backup preserved at rollback:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/openclaw.json.condition-b-pre-rollback-20261227T232357`  
**Pre-edit backup:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/openclaw.json.pre-tool-search-comparison-20261227T215708`  
**Parent records:** `docs/research/openclaw-condition-ab-chat-consolidated-report.md`, `docs/research/openclaw-condition-ab-files-comparison.md`, `docs/research/openclaw-condition-a-files.md`, `docs/research/openclaw-condition-b-files.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`  
**Next checkpoint:** `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`

This report covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** stored transcripts, prompt reports, trajectories, audit rows, Gateway logs, Ollama logs, hashes, index queries, process listings, and the rollback commands executed on this Mac.
- **Operator-reported:** Control UI tooltip values from the original session inspections.
- **Reconstructed:** computed from stored timestamps and usage.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

Logical input-token counts are stored OpenClaw `usage.input` values. They are not physical prompt-evaluation counts and they are not proof of prefix-cache reuse. `cacheTelemetry` remained `unavailable` and `cacheRead` remained 0 on the recorded conversational and files runs.

## Accepted comparison

The six-turn A/B conversational comparison and the A/B filesystem comparison are accepted as recorded.

Both stored filesystem assignments used the original text, including `notes/meeting.txt`. There was no assignment protocol deviation.

The evidence supports lower initial prompt overhead and successful deferred tool discovery and dispatch. It does not establish improved filesystem task correctness or successful-task efficiency.

## Distinctions required by this consolidation

### Initial prompt savings versus cumulative execution savings

Initial prompt savings are the first-inference input reductions:

| Session | A first input | B first input | Savings |
| --- | ---: | ---: | ---: |
| Chat turn 1 | 8791 | 5652 | 3139 |
| Files | 8835 | 5691 | 3144 |

Those first-inference savings measure the smaller deferred prompt before any tool result.

Cumulative execution savings add every later inference:

| Script | A cumulative input | B cumulative input | Savings | Savings % of A |
| --- | ---: | ---: | ---: | ---: |
| Six-turn chat | 61469 | 42429 | 19040 | 30.975% |
| Files | 55156 | 33932 | 21224 | 38.480% |

Chat cumulative savings are repeated initial-prompt savings across successful conversational turns. Files cumulative savings mix the smaller first prompt, one fewer inference, and a shorter failed tool loop. Files cumulative savings are not successful-task efficiency.

### Lower-cost failure versus successful-task efficiency

Successful-task efficiency requires the task to succeed, then compares cost. The six-turn chat script succeeded as conversation in both conditions, so the chat token and cold-latency savings are successful conversational efficiency for that script.

Both files runs failed. B-files used fewer tokens and one fewer inference than A-files, and still returned neither ground-truth value. That is a lower-cost failure. It is not evidence that Tool Search makes a successful filesystem task cheaper.

### Successful tool discovery versus correct tool selection

B-files discovered `files__list_directory` and `files__search_files` with `tool_search`, described both schemas, and dispatched `files__list_directory`. Discovery and dispatch succeeded.

Correct tool selection did not follow. The deferred catalog already named `files__read_text_file` and `files__read_file`. Search did not return those read tools. The model never described or dispatched a read tool. It also described `files__search_files` and never used it.

A-files had the Files schemas injected directly and still never selected a read tool. Direct injection did not produce correct selection. Deferred discovery also did not produce correct selection.

### Correct authorization enforcement versus incorrect interpretation of denial

Both files MCP denials were correctly enforced. A-files was denied the Molty workspace path. B-files was denied `/Users/tom/localpilot-upstream/openclaw-explore/workspace/probe`. Both denial texts named `/Users/tom/localpilot-upstream/openclaw-fs-probe`.

Both models then treated the probe folder as inaccessible. A-files later received the probe path `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt` and still claimed it could not read files outside the allowed directories. B-files quoted the authorized root from the denial and still claimed the probe folder and `README.txt` were inaccessible.

Authorization enforcement succeeded. Interpretation of the denial failed. The authorized probe directory is not classified as inaccessible because a workspace path was denied.

### Session indexing versus validated procedural learning

Session indexing stored conversational and failure text for later retrieval. B-chat indexing stored the six conversational turns. B-files indexing stored the assignment and the incorrect inaccessibility claim. Indexing is persistence of session text. It is not a validated procedure.

Validated procedural learning would require a later isolated session to retrieve a taught procedure and execute it with verified tool results. A-teach isolation failed. A-recall failed. No B-teach or B-recall run was authorized. Session indexing after B-chat and B-files does not demonstrate procedural learning.

## Conversational comparison

Runtime-verified from `docs/research/openclaw-condition-ab-chat-consolidated-report.md`.

Both scripts completed the same six user messages in one isolated session. Neither agent called a tool. Continuity and brevity held. Capability awareness remained incomplete in both conditions. Neither turn 5 reply named the authorized probe-directory tools.

| Turn | A input | B input | A inbound-to-reply | B inbound-to-reply | A residency | B residency |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | 8791 | 5652 | 48.964 s | 38.156 s | cold | cold |
| 2 | 9356 | 6217 | 32.061 s | 20.687 s | cold | cold |
| 3 | 9990 | 6805 | 31.526 s | 21.141 s | cold | cold |
| 4 | 10539 | 7354 | 33.755 s | 23.424 s | cold | cold |
| 5 | 11108 | 7915 | 5.906 s | 25.365 s | warm | cold |
| 6 | 11685 | 8486 | 3.411 s | 29.336 s | warm | cold |
| Cumulative input | 61469 | 42429 | 155.623 s | 158.109 s | mixed | all cold |

Injected tools fell from 20 to 8. Report `schemaChars` fell from 10107 to 3395. The B system prompt was 836 characters longer because of the deferred directory and Tool Search instructions. No B-chat turn called a discovery tool.

Cold-versus-cold turns 1 through 4 are the valid conversational latency comparison. B-chat was faster on each of those turns, by about 10 to 11 seconds. Turns 5 and 6 compare a warm A-chat runner with a cold B-chat runner and are not Tool Search latency evidence. The mixed six-turn latency sums are not a Tool Search result.

## Filesystem comparison

Runtime-verified from `docs/research/openclaw-condition-a-files.md` and `docs/research/openclaw-condition-b-files.md`.

| Item | A-files | B-files |
| --- | --- | --- |
| Stored assignment | original `notes/meeting.txt` text | original `notes/meeting.txt` text |
| Injected surface | 20 tools, Files schemas direct | 8 tools, Files schemas deferred |
| First tool | `files__search_files` | `tool_search` |
| Filesystem calls | five searches, no list, no read | one denied list, no search, no read |
| Root named by denial | yes | yes |
| Model used disclosed root | no | no |
| Read tool called | no | no |
| Ground-truth values returned | neither | neither |
| Inferences | 6 | 5 |
| Cumulative input / output | 55156 / 507 | 33932 / 295 |
| First admission | `compact_only`, estimate 13997, actual 8835 | `fits`, estimate 8308, actual 5691 |
| Compaction rewrite | none | none |
| Inbound-to-reply | 55.372 s | 49.739 s |
| Residency | warm | cold |

A-files tooltip matched the first inference. B-files tooltip matched the final inference. Those tooltip rows are not like-for-like.

B-files discovery overhead was three inferences before the filesystem dispatch: `tool_search`, then two `tool_describe` calls. Those discovery tools themselves took milliseconds. The extra inferences added model time. A-files spent its extra inferences on repeated searches.

## Actual versus estimated context pressure

Estimated admission and actual usage remain distinct. `compact_only` is selected when estimated prompt tokens exceed 12288. Actual compaction is judged from `compactionCount`, transcript growth, and auto-compaction logs.

Chat:

- Every A-chat turn was admitted `compact_only` because the estimate exceeded 12288.
- B-chat stayed on `fits` through turn 4 and entered `compact_only` on turns 5 and 6.
- Actual input stayed under 12288 on every chat turn. A-chat turn 6 actual 11685 left 603 tokens to 12288. B-chat turn 6 actual 8486 left 3802.
- No chat turn rewrote history. `compactionCount` remained 0.
- Estimate excess stayed near 4600 on later A-chat turns and near 4900 on later B-chat turns. The estimator overshoot is unresolved.

Files:

- A-files first estimate 13997 used `compact_only`. Actual first input 8835 fit the window.
- B-files first estimate 8308 used `fits`. Actual first input 5691 fit the window.
- Neither files run rewrote history.

Lower estimated pressure is a real Tool Search effect. It did not, by itself, produce a successful files task.

## Cold versus warm latency, Git assembly, and discovery overhead

First-session Git assembly dominated the opening wait in both conditions. A-chat turn 1 Git `checkout.baseline` was 23,834 ms. B-chat turn 1 was 22,566 ms. A-files was 14,869 ms. B-files was 21,199 ms. Later turns in an existing session assembled in under 1 s.

Cold load is a residency cost. B-chat turns 2 through 6 and B-files paid a new runner start. B-chat turn 1 and B-files overlapped cold load with first-session Git assembly. A-chat turns 5 and 6 and A-files ran on a warm runner.

Discovery overhead on B-files was three model inferences and a long truncated search result that grew input by 949 tokens. Catalog materialization was 13 ms. The Files MCP process started only at the first filesystem dispatch.

The B-files 49.739 s wait versus A-files 55.372 s is not a Tool Search latency result. B-files was cold. A-files was warm.

## Task correctness

Conversational correctness for the six-turn script succeeded in both conditions: the requested replies were produced, with the recorded capability-awareness limitations.

Filesystem correctness failed in both conditions. Success required verified reads quoting `FS-PROBE-20261227-A7` and `keep the spare cables in bin C4`. Neither run produced those reads.

## Persistent-state effects

Across the comparison:

- Eight skill/memory hashes remained unchanged.
- Invoice-processing remained the only live workshop skill.
- No Workshop review wrote a new skill.
- Recovered Molty remained seq 115. Clawrence remained seq 79.
- Condition A tombstones remained in place after Phase 3.
- WhatsApp remained bound to `main`, with no experimental inbound.
- Chat and files sessions were indexed. Indexing stored text. It did not create a validated skill.

A-chat turn 1 and A-files flushed. B-chat flushed only after turn 6. B-files did not flush. Flush runs did not change snapshot hashes.

The B-files index chunk contained the incorrect claim that the probe folder is inaccessible. That persistence was verified after rollback. Retrieval-induced contamination was not established. The chunk was later excluded through supported session-memory forget. The transcript and trajectory remain.

## Rollback execution and verification

Approved rollback was executed at 23:23:57 EST.

1. Live Condition B checksum was verified as `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`.
2. The complete Condition B configuration was preserved at `openclaw.json.condition-b-pre-rollback-20261227T232357`, checksum `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`.
3. The pre-edit backup was verified as `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5` with `tools.toolSearch: false`. Structural comparison before restore found every other field unchanged.
4. The pre-edit backup was copied over the live config. Restored checksum is `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`. `tools.toolSearch` is `false`.
5. Gateway hot reload applied without restart: `config change detected; evaluating reload (tools.toolSearch)` at 23:23:58.656, `config hot reload applied (tools.toolSearch)` at 23:23:58.938, `config source revision 2 accepted (file)` at 23:23:58.945. PID remained 26240. `openclaw config get tools.toolSearch --json` returned `false`. Gateway RPC probe succeeded.
6. Post-rollback verification: eight hashes match; invoice-processing hash matches; Condition A tombstones remain; A-chat seq 22, A-files/A-teach seq 25, A-recall seq 16, B-chat seq 22, B-files seq 20, Molty seq 115, and Clawrence seq 79 remain, with trajectory files present; Files MCP remains `--read-only` against the probe directory with the five-tool filter; WhatsApp remains linked, connected, ready, healthy, and bound to `main`. Heartbeat 23:24:44 still showed `messagesHandled: 0`, `lastInboundAt: null`.
7. B-chat and B-files index entries were preserved. Index remained revision 58, 18 sources, 79 chunks. No session was forgotten. No SQLite snapshot was restored. Memory was not rewritten.

The Phase 1 `main` snapshot was not used as a Tool Search rollback.

## Remaining telemetry limitations

- Logical input tokens are not physical prompt-evaluation counts.
- Cache telemetry was unavailable. Prefix-cache reuse is unproven.
- Time to first token is unavailable.
- Separate Ollama load, prompt-eval, and eval durations were not stored.
- Title-call request bodies and token usage were not captured.
- The token estimator's stable excess, and the B-chat first-to-second-turn estimate discontinuity, remain unexplained.
- The request-boundary branch that skipped compaction after `compact_only` is not named in the Gateway log.
- Concurrent Git polling may have delayed prompt evaluation. That contention is unresolved.
- Warm-versus-warm Tool Search latency is unmeasured.
- Same-residency A/B files latency is unmeasured.
- Flush-run token usage is unavailable.
- Why B-chat flushed only after turn 6 is unresolved.
- Later B-files per-inference admission estimates after the first `fits` record were not stored.
- Whether described Files schemas were pinned into later B-files provider-visible tool lists is unverified.
- A live post-run MCP read of the probe files was not re-invoked. Disk contents were re-read.

## What this experiment established

- Tool Search reduced initial prompt size and actual first-turn input on both chat and files sessions.
- Conversational token use fell on every matched chat turn, and cold conversational latency fell on turns 1 through 4.
- Estimated context pressure fell enough to change admission route on early B-chat turns and on B-files.
- B-files discovered deferred Files tools and dispatched one of them.

## What this experiment did not establish

- Improved filesystem task correctness.
- Successful-task filesystem efficiency.
- Correct read-tool selection.
- Correct interpretation of an access denial.
- Validated procedural learning from session indexing.
- Warm-versus-warm latency.
- Prefix-cache reuse.

## Next step

The A/B Tool Search experiment is closed. Continue from `docs/research/openclaw-d3-preflight.md`. Do not issue the D3 assignment from this agent. Do not execute D4, D2, D5, D1, or P1.
