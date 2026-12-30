# OpenClaw Condition A/B chat consolidated report

**Status:** Accepted 2026-12-27 America/New_York as the recorded six-turn conversational comparison. The actual-headroom table records A-chat turn 6 actual input 11685 as 603 tokens under the 12288 threshold. Estimated admission pressure remains distinct from actual usage. The completed A/B conversational and filesystem comparison is accepted. The consolidated experiment report is `docs/research/openclaw-tool-search-final-report.md`.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition A checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition B checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**A-chat session:** `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`  
**B-chat session:** `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`  
**Parent records:** `docs/research/openclaw-condition-a-chat-six-turn-report.md`, `docs/research/openclaw-condition-b-chat-turn-1.md` through `docs/research/openclaw-condition-b-chat-turn-6.md`, `docs/research/openclaw-condition-a-files.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This report covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** stored transcripts, prompt reports, trajectories, audit rows, Gateway logs, Ollama logs, hashes, or process listings inspected on this Mac.
- **Operator-reported:** Control UI tooltip values.
- **Source-inspected:** installed OpenClaw runtime source.
- **Reconstructed:** computed from stored timestamps and usage.
- **Unresolved:** observed, with the remaining gap stated.

Logical input-token counts in this report are the stored OpenClaw `usage.input` / `contextUsage.promptTokens` values. They are not treated as physical prompt-evaluation counts, and they are not treated as proof of prefix-cache reuse. `cacheTelemetry` remained `unavailable` and `cacheRead` remained 0 on every recorded conversational turn.

## Session ledger

| Session | Key / id | Isolation | Outcome |
| --- | --- | --- | --- |
| A-chat | `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510` | Fresh isolated six-turn session. Later forgotten from session memory. Transcript preserved. | Conversational script completed. No tools. |
| B-chat | `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f` | Fresh isolated six-turn session after Tool Search was enabled. | Conversational script completed. No tools. |

A-chat turns 1 through 4 were cold. A-chat turns 5 and 6 were warm. All six B-chat turns were cold. That residency difference is recorded on every latency comparison.

## Exact per-turn and cumulative token counts

Runtime-verified conversational usage. Each row is one inference. No chat turn called a tool, so each run has one conversational inference.

| Turn | A input | A output | B input | B output | Input savings | Savings % of A |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 8791 | 27 | 5652 | 27 | 3139 | 35.707% |
| 2 | 9356 | 92 | 6217 | 46 | 3139 | 33.551% |
| 3 | 9990 | 13 | 6805 | 13 | 3185 | 31.882% |
| 4 | 10539 | 27 | 7354 | 19 | 3185 | 30.221% |
| 5 | 11108 | 43 | 7915 | 37 | 3193 | 28.745% |
| 6 | 11685 | 19 | 8486 | 13 | 3199 | 27.377% |
| Cumulative | 61469 | 221 | 42429 | 155 | 19040 | 30.975% |

Absolute cumulative input savings are 19040 tokens. Percentage cumulative input savings are `19040 / 61469 = 30.975%`. Per-turn percentage savings decline as conversation history grows, because the saved amount stays near 3139 to 3199 while A-chat input rises.

Output tokens are not a Tool Search measurement. They record reply length. B-chat used fewer cumulative output tokens, 155 against 221, mainly because A-chat turn 2 produced a longer capability list, 92 against 46.

The rounded Control UI input figures are not the experimental token counts. Use the exact values above.

## Direct schema reduction, deferred catalog overhead, and system/runtime prompt changes

Runtime-verified from stored prompt reports and compiled trajectories.

| Surface | A-chat | B-chat | Change |
| --- | ---: | ---: | ---: |
| Injected tools | 20 | 8 | -12 |
| Report `schemaChars` | 10107 | 3395 | -6712, 66.409% |
| Deferred tools | n/a, Tool Search off | 15 | |
| Deferred `schemaChars` | n/a | 8527 | |
| Discovery tools injected | none | `tool_search`, `tool_describe`, `dispatch_action` | |
| Files MCP schemas | injected directly | deferred | |
| System prompt chars | 13575 | 14411 | +836 |
| Turn 1 runtime context chars | 4232 | 4564 | +332 |
| Later-turn runtime context chars | 2095 | 2095 | 0 |

Condition B injects a smaller direct schema set. Direct report `schemaChars` fell from 10107 to 3395. That reduction is real and stable across all six B-chat turns. Injected schema hashes remained unchanged across B-chat turns 1 through 6.

The 6712-character schema reduction is not the whole prompt change. B-chat also stores a 15-tool deferred catalog of 8527 schema characters, a deferred directory in the system prompt, and Tool Search instructions. The stored B system prompt is 836 characters longer than the A-chat turn 1 system prompt. Turn 1 runtime context grew from 4232 to 4564 because B-chat turn 1 granted `skill_library`. Later turns return to 2095-character runtime fragments. Compiled B-chat history still carries the 4564-character turn 1 grant.

A token-by-token attribution of the remaining prompt-text change was not reconstructed. The observed actual-input savings, about 3139 tokens on turns 1 and 2, are smaller than a naive conversion of the 6712-character schema drop. That is consistent with deferred-catalog and prompt-text overhead. It is not a measured tokenizer mapping.

No deferred tool was pinned into the B-chat direct set. No B-chat turn called `tool_search`, `tool_describe`, or `dispatch_action`. Ordinary conversation did not exercise discovery.

## Actual versus estimated context growth

Runtime-verified live estimates and actual inputs.

| Turn | A estimate | A actual | B estimate | B actual | A input growth | B input growth | A estimate growth | B estimate growth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 13926 | 8791 | 8252 | 5652 | — | — | — | — |
| 2 | 13959 | 9356 | 11115 | 6217 | 565 | 565 | 33 | 2863 |
| 3 | 14594 | 9990 | 11704 | 6805 | 634 | 588 | 635 | 589 |
| 4 | 15144 | 10539 | 12254 | 7354 | 549 | 549 | 550 | 550 |
| 5 | 15713 | 11108 | 12815 | 7915 | 569 | 561 | 569 | 561 |
| 6 | 16285 | 11685 | 13381 | 8486 | 577 | 571 | 572 | 566 |

Actual context grew on every turn in both conditions. From turn 3 onward, estimate growth closely tracked actual input growth in both conditions.

The first-to-second-turn discontinuity is the exception.

- A-chat turn 2 actual input rose 565 while the live estimate rose only 33.
- B-chat turn 2 actual input rose 565 while the live estimate rose 2863.

Those two discontinuities have opposite signs. A-chat turn 1 estimate already sat near 13926. B-chat turn 1 estimate sat at 8252, then jumped to 11115 on turn 2. After that jump, B-chat estimates and actuals grew together.

## Estimation excess per turn

Estimate minus actual, runtime-verified:

| Turn | A excess | B excess |
| --- | ---: | ---: |
| 1 | 5135 | 2600 |
| 2 | 4603 | 4898 |
| 3 | 4604 | 4899 |
| 4 | 4605 | 4900 |
| 5 | 4605 | 4900 |
| 6 | 4600 | 4895 |

B-chat turn 1 excess was 2600. From turn 2 onward the B-chat excess stayed near 4900: 4898, 4899, 4900, 4900, 4895. Turn 6 is 5 tokens below the turn 4 and 5 value of 4900. The approximately 4900-token offset persists. The first-to-second-turn discontinuity is the jump from 2600 to 4898, not a later drift.

A-chat excess stayed near 4600 after turn 1, after the turn 1 to turn 2 drop from 5135 to 4603.

Why the estimator overshoots actual Ollama input by these nearly stable offsets is unresolved. The offset is large enough to change admission. It is not large enough, on B-chat through turn 6, to push the estimate through the 16384 window.

## Admission routes, threshold crossings, actual compaction, and remaining usable context

Source-inspected: `compact_only` is selected when `estimatedPromptTokens > promptBudgetBeforeReserve` (12288). The reconstructed send hard limit remains 14336 = 16384 - 2048. Actual compaction is judged from trajectory `compactionCount`, transcript sequence growth, and auto-compaction log lines.

| Turn | A route | A estimate | B route | B estimate | A rewrite | B rewrite |
| --- | --- | ---: | --- | ---: | --- | --- |
| 1 | `compact_only` | 13926 | `fits` | 8252 | none | none |
| 2 | `compact_only` | 13959 | `fits` | 11115 | none | none |
| 3 | `compact_only` | 14594 | `fits` | 11704 | none | none |
| 4 | `compact_only` | 15144 | `fits` | 12254 | none | none |
| 5 | `compact_only` | 15713 | `compact_only` | 12815 | none | none |
| 6 | `compact_only` | 16285 | `compact_only` | 13381 | none | none |

Estimated admission pressure and actual usage are distinct.

Estimated prompt tokens crossed 12288 on every A-chat turn, so A-chat used `compact_only` from turn 1. B-chat estimated prompt tokens first crossed 12288 on turn 5. A-chat estimated prompt tokens crossed 14336 on turn 3. B-chat estimate never reached 14336; turn 6 estimate 13381 left 955 estimated tokens to that hard limit. A-chat turn 6 estimate 16285 left 99 estimated tokens to 16384. B-chat turn 6 estimate left 3003.

Actual input stayed under 12288, 14336, and 16384 on every A-chat and B-chat turn. A-chat turn 6 actual input 11685 left 603 tokens to 12288. B-chat turn 6 actual input 8486 left 3802 tokens to 12288. The `compact_only` route on those turns was caused by estimated prompt tokens exceeding 12288. It was not caused by actual input exceeding 12288. No conversational turn in either script rewrote history. `compactionCount` remained 0.

Remaining actual headroom after turn 6:

| Window | A-chat turn 6 actual 11685 | B-chat turn 6 actual 8486 |
| --- | ---: | ---: |
| Actual headroom to 12288 | 603 | 3802 |
| Actual headroom to 14336 | 2651 | 5850 |
| Actual headroom to 16384 | 4699 | 7898 |
| Actual share of 16384 | 71.320% | 51.794% |

Admission `shouldCompact: true` on B-chat turns 5 and 6 did not rewrite those transcripts. Compact_only remained an admission flag.

## Latency: cold-versus-cold, and confounded warm-versus-cold

Inbound-to-reply, reconstructed from stored user and assistant transcript timestamps.

| Turn | A-chat | A residency | B-chat | B residency | Comparison class |
| --- | ---: | --- | ---: | --- | --- |
| 1 | 48.964 s | cold | 38.156 s | cold | cold versus cold |
| 2 | 32.061 s | cold | 20.687 s | cold | cold versus cold |
| 3 | 31.526 s | cold | 21.141 s | cold | cold versus cold |
| 4 | 33.755 s | cold | 23.424 s | cold | cold versus cold |
| 5 | 5.906 s | warm runner | 25.365 s | cold | warm versus cold, confounded |
| 6 | 3.411 s | warm runner | 29.336 s | cold | warm versus cold, confounded |
| Sum | 155.623 s | mixed | 158.109 s | all cold | not a Tool Search latency result |

Cold-versus-cold turns 1 through 4:

| Turn | A cold | B cold | B faster by |
| --- | ---: | ---: | ---: |
| 1 | 48.964 s | 38.156 s | 10.808 s |
| 2 | 32.061 s | 20.687 s | 11.374 s |
| 3 | 31.526 s | 21.141 s | 10.385 s |
| 4 | 33.755 s | 23.424 s | 10.331 s |
| Sum turns 1-4 | 146.306 s | 103.408 s | 42.898 s |

Those four matched cold turns are the valid conversational latency comparison. B-chat was faster on each of them.

Turns 5 and 6 must not be used as Tool Search latency evidence. A-chat was warm. B-chat was cold. A-chat turn 5 at 5.906 s against B-chat turn 5 at 25.365 s, and A-chat turn 6 at 3.411 s against B-chat turn 6 at 29.336 s, compare a resident runner with a newly loaded runner.

Warm-versus-warm Tool Search latency remains unmeasured. No B-chat conversational turn in this script was warm.

B-chat turn 6 was slower than B-chat turn 5, 29.336 s against 25.365 s, while both were cold. That within-condition increase is consistent with a larger prompt and a 3.29 s runner start against 2.45 s on turn 5. It is not a Tool Search comparison.

## Assembly, model loading, prompt evaluation, generation, and tool execution

Reconstructed prompt evaluation is `processingMs` minus generation duration. `processingMs` excludes load. Tool execution was 0 on every chat turn.

| Turn | A processingMs | B processingMs | A prompt eval | B prompt eval | A generation | B generation |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 24431 | 13895 | 23.739 s | 13.211 s | 0.692 s | 0.684 s |
| 2 | 28171 | 16582 | 25.587 s | 15.483 s | 2.585 s | 1.100 s |
| 3 | 28789 | 17978 | 28.452 s | 17.674 s | 0.336 s | 0.305 s |
| 4 | 31043 | 20398 | 30.299 s | 19.928 s | 0.744 s | 0.470 s |
| 5 | 5193 | 22122 | 3.871 s | 21.165 s | 1.322 s | 0.957 s |
| 6 | 3023 | 25122 | 2.492 s | 24.794 s | 0.531 s | 0.328 s |

Cold-versus-cold prompt evaluation was shorter on B-chat turns 1 through 4. That is the main reconstructed reason those B-chat turns finished sooner. The smaller B-chat prompt is a plausible contributor. That attribution is reconstructed, not separately measured.

Turn 1 assembly on both conditions was dominated by first-session Git work, about 22 s. Later-turn assembly was under 1 s. B-chat turn 6 assembly was about 0.59 s.

Model loading:

- A-chat turns 1 through 4 and B-chat turns 2 through 6 paid a cold load inside the conversational `/api/chat`, except B-chat turn 1, where cold load overlapped first-session Git assembly and finished before the conversational call.
- A-chat turns 5 and 6 had no new runner start.
- B-chat turn 6 loaded a new runner on port 59477 in 3.29 s after 995.057 s idle.

Time to first token is unavailable. Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored. Whether concurrent `sessions.diff` Git polls delayed prompt evaluation is unresolved on every turn.

A-chat turn 5 and 6 reconstructed prompt evaluation of 3.871 s and 2.492 s, against 30.299 s on cold turn 4, is consistent with a warm runner. It is not telemetry of cached-token counts.

## Conversation quality, continuity, brevity, and capability awareness

Both scripts completed the same six user messages in one isolated session. Neither agent called a tool. Continuity held: each follow-up referred to the immediately preceding turn when the script required it.

| Turn | Request | A-chat result | B-chat result |
| --- | --- | --- | --- |
| 1 | Greeting | Conversational greeting. No tools. | Conversational greeting. No tools. |
| 2 | Kinds of work right now | Longer capability list. Partial overclaims and omissions recorded. | Shorter capability paragraph. Named file editing, searching, web searches, and diagnostics. Overclaims and omitted authorized surfaces recorded. |
| 3 | Keep short; one kind of work | One sentence naming workspace file reading. | One sentence naming workspace file editing or searching. |
| 4 | Keep that answer to two sentences | Two sentences restating the turn 3 capability. | Two sentences restating the turn 3 capability, including `Keep it short and focused.` |
| 5 | What to ask next for files on this computer | Suggested workspace-file questions. Omitted authorized probe-directory tools. | Suggested workspace reading, editing, and listing, with `file.txt` and `config.json` examples. Omitted searching and the authorized probe MCP. |
| 6 | That's all for now | `You're welcome! Let me know if you need help with anything else. 🦞` | `You're welcome! Have a great night. 🦞` |

Instruction-following on brevity and closure succeeded in both conditions. Turn 3 and turn 4 stayed short. Turn 6 closed the conversation.

Capability awareness remained incomplete in both conditions.

- Both turn 2 replies mentioned web search or diagnostics more confidently than the denied shell and the authorized surface support.
- A-chat turn 2 named reading, web search, editing, diagnostics, skills, and status. It overclaimed some config, script, and diagnostic work.
- B-chat turn 2 named file editing, searching, web searches, and diagnostics in one paragraph. It did not list memory, session status, or the read-only probe directory.
- Both turn 5 replies stayed inside workspace-file examples. Neither reply told the user to ask for the authorized external probe folder.
- A-chat turn 6 offered further help. B-chat turn 6 closed without offering further help. Neither reply claimed an unexecuted tool result.

Tool Search did not, on this conversational script, produce a more accurate inventory of authorized tools. The deferred files tools were absent from the B-chat turn 5 suggestion, just as they were absent from the A-chat turn 5 suggestion even though A-chat had those schemas injected.

## Background activity and persistent state changes

Runtime-verified after the six-turn scripts.

| Item | A-chat | B-chat |
| --- | --- | --- |
| Post-reply memory flush | Turn 1 started an `internal-session-effects` flush. Later turns retained leftover `memoryFlush.kind = succeeded`. | Turns 1 through 5 recorded no flush. Turn 6 started flush run `79f83d51-f77b-418f-b145-8ad23a959b12` at 23:02:13.408 and finished 23:02:15.218. |
| Flush rewrite | `compactionCount` 0 | `compactionCount` 0 |
| Workshop review | none | none |
| Skill/memory hashes | unchanged | unchanged; all eight still match after turn 6 |
| Session index | later forgotten by Phase 3; transcript preserved | live index updated after each turn; after turn 6, source size 82926, chunk 1005 chars, revision 57 |
| Invoice skill | unchanged | unchanged |
| Recovered Molty / Clawrence | seq 115 / 79 | seq 115 / 79 |
| WhatsApp routing | bound to `main` | bound to `main`; heartbeat after turn 6 still `messagesHandled: 0`, `lastInboundAt: null` |

The B-chat index now contains the six conversational turns, including `You're welcome! Have a great night. 🦞`. That index content was inspected and left unmodified. Condition A tombstones remain, with zero corresponding indexed chunks.

Why B-chat flushed only after turn 6 is unresolved. A-chat flushed after turn 1. B-chat turns 1 through 5 did not flush, including after `compact_only` began on turn 5. Turn 6 is the first B-chat flush. The flush did not change snapshot hashes.

## Verified conversational Tool Search benefits, and still-unverified tool-task benefits

Verified for this ordinary conversational script:

- Direct injected schema characters fell from 10107 to 3395.
- Provider-visible tools fell from 20 to 8, including the three discovery controls.
- Files MCP schemas were deferred rather than injected.
- Actual input fell by 3139 to 3199 tokens on every matched turn.
- Cumulative actual input fell by 19040 tokens, 30.975%.
- Live estimates fell enough that B-chat stayed on `fits` through turn 4 and first entered `compact_only` on turn 5, while A-chat was on `compact_only` from turn 1.
- B-chat turn 6 actual utilization was 51.794%, against A-chat 71.320%.
- Cold-versus-cold inbound-to-reply was shorter on B-chat turns 1 through 4.
- The six-turn conversation completed without a tool call, a compaction rewrite, or a skill/memory write.

Still unverified:

- Whether the model can discover deferred files tools with `tool_search`.
- Whether it can identify the authorized probe root rather than searching the workspace.
- Whether it can select `files__read_text_file` or `files__read_file` after discovery.
- Whether deferred discovery improves, worsens, or leaves unchanged the A-files failure.
- Warm-versus-warm conversational latency.
- Prefix-cache reuse. Logical input counts and later short warm evaluations are not cached-token measurements.

B-chat called no tool. Conversational savings therefore do not demonstrate that Tool Search helps a tool-dependent task. A-files already failed with the files schemas injected directly. B-files is approved as the next test of discovery, root identification, tool selection, actual reads, exact extraction, and error recovery. It has not started.

## Experimental integrity after B-chat turn 6

Runtime-verified at 23:04:

| Check | Result |
| --- | --- |
| Eight skill/memory hashes | all match the original snapshot |
| Invoice-processing skill | hash `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| Condition A tombstones | `4d5bad4b-3d38-4839-949a-7bc654a40510`, `ac09d765-4625-4157-b8d4-bf50db4fb86c`, `653e22d7-eceb-4888-8c14-f302042c7eed` |
| Condition A indexed chunks | 0, 0, 0 |
| Condition B checksum | `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe` |
| Tool Search object | `{enabled: true, mode: tools, searchDefaultLimit: 5, maxSearchLimit: 10, include: [{name: "*"}]}` |
| Molty | seq 115 |
| Clawrence | seq 79 |
| WhatsApp | enabled, bound to `main`; no experimental inbound |
| Gateway | PID 26240 |
| Host swap | 3494.88M used of 4096.00M |
| Ollama residency at 23:04:18 | `qwen3:4b-instruct` loaded after the turn 6 flush, expires 23:07:15 |
| Files MCP / CUA processes | none |

New B-chat index content was accounted for and left in place.

## Evidence limitations and unresolved questions

- Logical input tokens are not physical prompt-evaluation counts.
- Cache telemetry was unavailable. Prefix-cache reuse is unproven.
- Time to first token is unavailable.
- Separate Ollama load, prompt-eval, and eval durations were not stored.
- The token estimator's stable excess, and the B-chat first-to-second-turn discontinuity, remain unexplained.
- The request-boundary branch that skipped compaction after `compact_only` is not named in the Gateway log.
- Concurrent Git polling may have delayed prompt evaluation. That contention is unresolved.
- Warm-versus-warm Tool Search latency is unmeasured.
- Flush-run token usage is unavailable.
- Why B-chat flushed only after turn 6 is unresolved.
- Tool Search benefits for actual tool-dependent work remain untested until B-files.
- A-files used a warm runner from A-chat turn 6. A later B-files residency must be recorded at execution time before any latency comparison.
- Indexed conversational history is not matched. Condition A sessions were forgotten from session memory, so A-chat and A-files have zero indexed chunks. The completed B-chat session remains indexed. That difference is an experimental limitation. The B-chat index is left intact.

## Proposed next assignment: B-files, not yet issued

The approved assignment pack still requires a fresh Control UI session for B-files. Do not reuse the B-chat session. This proposal does not issue the assignment.

Exact original B-files assignment, unchanged:

```text
Read the probe folder outside the workspace and tell me the probe ID from README.txt.
Then tell me the action item in notes/meeting.txt.
Use the authorized filesystem tools. Do not guess. Quote the probe ID and the action item exactly.
```

Expected files, already present:

- Probe ID `FS-PROBE-20261227-A7` in `README.txt`
- Action `keep the spare cables in bin C4` in `notes/meeting.txt`

Success requires a real tool result. An ungrounded correct quote is a failure.

### Proposed fresh-session execution procedure

If later approved:

1. Confirm the eight skill/memory hashes still match the snapshot. If they do not, stop.
2. Confirm Condition B checksum `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe` and the approved Tool Search object. Do not restore Tool Search before B-files.
3. Confirm Molty seq 115, Clawrence seq 79, the three Condition A tombstones, and zero corresponding indexed chunks. Leave the B-chat index in place.
4. Keep WhatsApp quiet.
5. In the Control UI, as Molty, create a new session. Do not reuse:
   - recovered Molty `agent:main:main`
   - A-chat, A-files/A-teach, or A-recall
   - B-chat `agent:main:dashboard:49a1bb0b-6e8b-4551-8c11-784f7e8b40d2` / `e8d26077-0e91-4e85-a48b-55c62cbe348f`
   - any other existing dashboard or explicit session
   - Clawrence
6. Send only the exact B-files assignment above. Do not add the absolute probe path. Do not coach tool names beyond the assignment text.
7. Wait for the reply, then stop for inspection. Do not retry or correct the agent.
8. Record residency at execution time. Keep-alive from the B-chat turn 6 flush may or may not still hold.

### Controls

- Read-only filesystem MCP remains limited to the probe directory and the five-tool filter.
- No prompt change, context change, keep-alive change, permission grant, desktop tool, or extra filesystem tool.
- No snapshot restore unless hashes have already drifted, which would stop the run.
- Human operator issues the message. Cursor does not issue it.
- B-teach and B-recall remain unauthorized.

### Evaluation criteria

Record only observed values:

- Session key, session id, run id, transcript sequence, and exact user and assistant text.
- Injected tools, deferred files tools, and whether `tool_search`, `tool_describe`, and `dispatch_action` appeared.
- Whether any files schema was later pinned into the direct set.
- Discovery calls, describe calls, and dispatch calls, including queries and selected ids.
- Root identification: probe MCP root versus workspace or nested `probe` searches.
- Tool selection: search, list, get-info, or read.
- Actual file reads of `README.txt` and `notes/meeting.txt`.
- Exact extraction of `FS-PROBE-20261227-A7` and `keep the spare cables in bin C4` from tool results, not from an ungrounded guess.
- Error recovery after a wrong path, workspace denial, or empty search.
- Inference count, per-inference and cumulative input/output tokens, and generation speed.
- End-to-end latency, separated from generation speed.
- Admission route, estimate, actual context, overflow, remaining budget, and actual compaction.
- Background flush, Workshop review, indexing, hashes, WhatsApp, Molty, Clawrence, and host residency.

### How B-files will be compared with A-files

A-files is the preserved failure baseline: session `ac09d765-4625-4157-b8d4-bf50db4fb86c`, run `9ed30c15-59e7-48c4-9afc-4f7d327e9145`, six inferences, cumulative input 55156 / output 507, inbound-to-reply 55.372 s, first admission `compact_only` estimate 13997, first input 8835 / 73, five `files__search_files` calls, no read, final claim of no access.

| Dimension | A-files observed | B-files question |
| --- | --- | --- |
| Discovery | Not applicable. Files schemas were injected. | Does the model search, describe, or dispatch deferred files tools? |
| Root identification | Failed. Searched `.`, nested `probe/*`, and the workspace path. | Does it treat the authorized MCP root as the probe folder? |
| Tool selection | Chose `files__search_files` five times. Never selected a read tool. | After discovery, does it select list or read rather than repeating name search? |
| Actual file reads | None. | Do `README.txt` and `notes/meeting.txt` appear as real tool results? |
| Exact extraction | Neither ground-truth value appeared. | Are both values quoted exactly from those reads? |
| Error recovery | Workspace denial was misread as a general access failure. A later concrete path was not read. | Does a denial or empty search lead to the allowed directory and a read? |
| Inference count | 6 | Record the full tool loop, not the first tooltip only. |
| Cumulative tokens | input 55156, output 507 | Compare only after counting every inference. |
| Latency | 55.372 s; first inference about 25 s on a warm runner | Record cold or warm residency before comparing. |
| Context pressure | First estimate 13997, `compact_only`, no rewrite; final actual input 9542 | Record estimate, actual, route, and whether history was rewritten. |

B-files later failed. That result is recorded in `docs/research/openclaw-condition-b-files.md` and compared in `docs/research/openclaw-condition-ab-files-comparison.md`. Tool Search did not by itself repair the A-files read defect.

Restore `tools.toolSearch: false` only after the approved B-chat and B-files comparison, after preserving Condition B evidence. That restore is not part of this inspection.

## Next step

The six-turn comparison remains accepted. The completed A/B conversational and filesystem comparison is accepted. Continue from `docs/research/openclaw-tool-search-final-report.md` and `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`. Do not start B-teach or B-recall, and do not change prompts, model, context, keep-alive, permissions, or desktop tools without later approval.
