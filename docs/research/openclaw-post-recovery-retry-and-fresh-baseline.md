# OpenClaw post-recovery retry failure and fresh-session baseline

**Status:** Inspected 2026-12-27 America/New_York after the 19:15 Control UI retries. The failed transcript was preserved. `agent:main:main` was then reset. The later 19:23 and 19:24 turns succeeded and are recorded in `docs/research/openclaw-recovered-conversational-baseline.md`. Tool Search remains off. CUA tools were not restored. Context was not increased.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`.  
**Failed session:** `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` on `agent:main:main`.  
**Evidence backup:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/session-ab4fc4c3-retry-failure-20261227T1915/`  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`

This record covers OpenClaw only. It does not implement LocalPilot. No assignment was issued to Molty.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, or Gateway RPC executed on this Mac during this investigation.
- **Source-inspected:** research clone or installed runtime source.
- **Reconstructed:** computed from stored prompts and the installed OpenClaw token estimator. Not a live Ollama usage count.
- **Documented:** installed OpenClaw docs.
- **Blocked:** withheld pending the user's fresh conversational message or a later Tool Search comparison.

## What the 19:15 retries actually did

Runtime-verified:

- The user retried from the Control UI, not WhatsApp. Channel `webchat`.
- First retry run id `retry:9398df45-4b5d-437c-aa3f-dd47b7c8ab17` started at 19:15:30 and finished in 1106 ms.
- Second retry run id `retry:retry:9398df45-4b5d-437c-aa3f-dd47b7c8ab17` started at 19:15:40 and finished in 525 ms.
- Each user retry produced one compact-only attempt plus three empty-error resubmissions.
- Transcript seq 91 and seq 100 are the same text: `Continue from where you stopped. Check which actions already completed before retrying anything.`
- The original WhatsApp assignment remained earlier history at seq 82. It was not resubmitted.
- Assistant error messages have `usage.input = 0` and `usage.output = 0`.
- `ollama ps` was empty after the retries. No 19:15 `/api/chat` load was observed.
- Compaction started and failed with `summary_failed`. Nothing was committed.

The conversational request did not reach Ollama.

## Whether the three CUA schemas were absent

Runtime-verified from the stored retry system prompt at seq 94:

- The live tool list still contained 23 names, including `cua-driver__list_apps`, `cua-driver__list_windows`, and `cua-driver__get_window_state`.
- Those three entries were no longer the original CUA schemas. Each description was `This saved tool name is no longer available. Choose a current tool.` with empty object parameters.
- Seq 94 recorded `unresolvedToolNames: ["cua-driver__get_window_state", "cua-driver__list_apps", "cua-driver__list_windows"]`.
- The rendered tooling list and MCP instructions no longer named the CUA tools. The seq 93 system update removed the CUA MCP instruction section.
- `tools.effective` for `agent:main:main` before reset listed 18 policy tools and no `cua-driver__*` names. Filesystem MCP tools were present.

The original CUA schemas were absent. Stale session-level tool names survived the 19:11 configuration reload as unavailable placeholders.

Source-inspected cause:

- `readSessionToolSnapshot` restores saved tool bindings from the session pin when the history id still matches.
- After the allowlist change, current tools no longer included the CUA names, so `prepareSessionToolSurface` substituted the unavailable placeholder.
- A later session reset changes the prompt history id to the reset boundary, which is the supported way to drop that pin. Runtime confirmation of the post-reset live prompt waits for the user's first message.

## Actual budget numbers

Live Gateway estimates:

| Attempt | `estimatedPromptTokens` | `promptBudgetBeforeReserve` | Route |
| --- | ---: | ---: | --- |
| First retry | 16399 | 12288 | `compact_only` |
| First retry resubmits | 18508 | 12288 | `compact_only` |
| Second retry start | 18508 | 12288 | `compact_only` |
| Second retry resubmits | 19378 | 12288 | `compact_only` |

Configured window remains 16384. Reserved reply remains 2048. Hard input limit remains 14336.

The 19:15 error text did not repeat the earlier `fixed / pending / retained / reserved` breakdown. The stored error was:

`Compaction could not produce a summary, so nothing was compacted (cold summary: the system prompt, tools and checkpoint instruction leave no room for history in the context window; second cold summary: the system prompt, tools and checkpoint instruction leave no room for history in the context window).`

Reconstructed with the installed estimator from seq 94 rendered prefix and stored tools:

| Component | Estimated tokens | Notes |
| --- | ---: | --- |
| Fixed instructions and tools, including CUA placeholders | 12742 | Fits the 14336 hard limit |
| Same surface without the three placeholders | 12551 | Placeholders cost about 191 |
| Original 19:03 rendered surface with full CUA schemas | 16118 | Did not fit |
| History after last compaction, before retry | about 3391 | 16133 reconstructed total minus 12742 fixed |
| Retry instruction | 43 | Pending user text |
| First retry runtime context | 758 | custom message |
| First retry system update | 1239 | custom message |
| Reserved output | 2048 | Configured |

Live first-retry estimate 16399 is above the 12288 pre-reserve budget and just above the 16384 window, which matches `route=compact_only`. The reconstructed full retry request with runtime context and system update is higher than 16399. The live Gateway estimate is the admission figure. The reconstruction is a component split, not a replacement for that live number.

## Compaction result

Runtime-verified:

- Compaction executed because the request exceeded `promptBudgetBeforeReserve`.
- Compaction failed. It did not succeed, and it did not retain a new checkpoint.
- Failure reason changed from the 19:03 `unshrinkable_request` to `summary_failed`.
- The cold-summary path never sent a summary request to Ollama. Seq 95–98 and 102–105 have zero usage. Compaction start-to-fail was about 9 ms.

Source-inspected:

- `createColdCheckpointRequest` fits history into `promptTokens - checkpointInstruction`.
- If history exists and nothing fits, it throws `the system prompt, tools and checkpoint instruction leave no room for history in the context window`.
- `agent-session-compaction.ts` computes that history budget as `floor((window - reservedTokens - fixedTokens) / 1.2)`.

Reconstructed cold history budget after the reduced surface: about 1328 tokens with the placeholders, about 1487 without them. That is too small for the retained conversation plus the checkpoint instruction.

### `keepRecentTokens`

Configured: `agents.defaults.compaction.keepRecentTokens` is 4000. Documented default is 20000. The setting keeps at least that many recent tokens verbatim after a successful checkpoint.

This retry never reached the retention cut, because summary generation failed first. `keepRecentTokens` therefore did not cause the observed `summary_failed` result.

Reconstructed follow-on risk: after the reduced surface, remaining hard-limit history budget is about `14336 - 12742 = 1594`. A later successful compaction that still kept 4000 recent tokens would remain over the hard limit. That second threshold was not reached on 19:15.

## Try again behavior

Documented and source-inspected: Control UI recovery sends the continuation sentence through `chat-pane-run-recovery.ts`. It does not resubmit the original failed request.

Runtime-verified:

- Both 19:15 user messages were that continuation sentence.
- The original assignment stayed in history.
- Each retry also appended runtime context. The first retry also appended a system-prompt update.
- OpenClaw then retried the empty error three times, appending empty error assistant messages.

Those retry instructions and error stubs increased pressure. Live estimates rose from 16399 to 18508, then to 19378. The continuation text itself is small. The larger cost is the extra turn context plus the failed-attempt residue.

## Stale session-level tool state

Yes. After the 19:11 reload:

- Policy catalog no longer authorized CUA tools.
- The existing session still serialized the three CUA names as unavailable placeholders.
- Full CUA schemas and CUA MCP instructions were gone.
- Filesystem MCP tools remained live.

A configuration reload alone did not rebuild a clean session tool surface.

## Fresh-session baseline

The failure remained context-related, and same-session compaction could not fit. After preserving evidence, `sessions.reset` was called for `agent:main:main` with the failed `expectedSessionId`.

Runtime-verified after reset at 19:18:51:

- Reset succeeded. No model run started. Ollama remained unloaded.
- OpenClaw kept session id `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` and appended reset event seq 107.
- `chat.history` now returns one message: `Reset`. `totalMessages` is 1.
- Transcript seq 82, 85, 91, 94, 100, and 106 remain readable.
- Backup sqlite captured seq 0–106 before the reset.
- Session-memory hook wrote `workspace/memory/2026-12-27-1918.md`. `MEMORY.md` itself was not rewritten.
- Config checksum unchanged. WhatsApp binding unchanged. Invoice skill still present. Clawrence session unchanged.
- `tools.effective` after reset lists the core and plugin tools, no CUA tools, and reports MCP servers `files` and `cua-driver` as configured but not yet connected for this session. That is the normal post-reset preview. The first user turn is expected to rediscover `files`. CUA tools should stay off Molty's allowlist.

The user can now send a simple conversational message personally. Do not use Try again on the old failed replies.

## Tool Search comparison, prepared and not executed

Do this only after the fresh conversational baseline succeeds. Keep the current 4B model, 16384 context, reduced CUA surface, filesystem MCP authorization, and identical Molty allowlist.

| Condition | `tools.toolSearch` | Authorized capabilities | What to record |
| --- | --- | --- | --- |
| A | `false` (current) | Current Molty allowlist, files MCP, no CUA | Live injected tool names and schema bytes; reconstructed and actual prompt tokens; whether a no-tool chat succeeds; whether a simple allowed tool call is accurate; latency; `ollama ps` and memory pressure |
| B | `true` | Same allowlist and MCP registration | Same measurements, plus whether `tool_search` / `tool_describe` / `dispatch_action` appear, whether files schemas are deferred or still direct, and whether a discovered schema remains on the next turn |

Phase 0B.3 previously disabled Tool Search because default deferred exposure hurt small-model conversation. That result used 1B/3B models, not the current 4B baseline. Condition B is unverified on this Gateway.

Do not restore CUA tools, download models, grant permissions, or raise context for this comparison.

## Next step

The fresh conversational baseline succeeded. See `docs/research/openclaw-recovered-conversational-baseline.md`. Condition A pre-start controls are recorded in `docs/research/openclaw-condition-a-prestart-controls.md`. Condition A is approved. Condition B remains unapproved. Do not retry the old failed session. Do not enable Tool Search.
