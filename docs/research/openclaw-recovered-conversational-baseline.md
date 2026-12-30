# OpenClaw recovered conversational baseline

**Status:** Inspected 2026-12-27 America/New_York after the successful 19:23 and 19:24 turns. These two turns are the recovered baseline. Tool Search remains off. CUA tools were not restored. Context was not increased. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Recovered session:** `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` on `agent:main:main`.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Parent records:** `docs/research/openclaw-post-recovery-retry-and-fresh-baseline.md`, `docs/research/openclaw-context-budget-recovery.md`  
**Next prepared work:** `docs/research/openclaw-condition-a-prestart-controls.md`, then Condition A in `docs/research/openclaw-tool-search-comparison-assignment-pack.md`. A-chat turn 1 is recorded in `docs/research/openclaw-condition-a-chat-turn-1.md`.

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, trajectory, Gateway RPC, or Control UI observation executed or captured on this Mac.
- **Source-inspected:** research clone or installed runtime source.
- **Reconstructed:** computed from stored prompts and the installed OpenClaw token estimator. Not a live Ollama usage count.
- **Documented:** installed OpenClaw docs.
- **Unresolved:** observed, but the responsible run was not identified from the recovered-session transcript or trajectory.

## Recovered baseline

The two Control UI observations match the stored WhatsApp turns on the reset main session. Both replies were short, friendly, and conversational. Neither turn called a tool. Neither turn compacted history.

| Observation | Turn 1 | Turn 2 |
| --- | --- | --- |
| Control UI time | 19:23 | 19:24 |
| User text | `Hey Molty! How's it going? 😀` | `What kinds of work can you help me with?` |
| Assistant text | `Hey Tom! 👋 Doing great, thanks for asking! 😊 How can I help you out today?` | `I can help with everything from coding and system troubleshooting to project planning and workflow automation. Just let me know what you need! 🚀` |
| Model | `qwen3:4b-instruct` | `qwen3:4b-instruct` |
| Ollama input tokens | 8599 | 9179 |
| Ollama output tokens | 23 | 29 |
| Generation | 36.4 tok/s | 34.7 tok/s |
| Control UI context | 52% | 56% |
| Transcript | user seq 108, assistant seq 112 | user seq 113, assistant seq 115 |
| Run id | `3906c1be-8c15-4eff-8c9f-ad92b288b1c9` | `ff04b5d0-582a-4d6f-8412-8e10670e8790` |

Runtime-verified:

- Both inbound messages were WhatsApp self-chat to `agent:main:main` and appeared in the Control UI history for that session.
- `chat.history` after the turns contains Reset plus those four messages. Session status is `done`. Transcript max seq is 115.
- Trajectory `model.completed` reports the same usage, `stopReason: stop`, `compactionCount: 0`, and empty `toolMetas`.
- Control UI 52% and 56% match actual prompt tokens against the 16384 window: `8599 / 16384 = 52.5%`, `9179 / 16384 = 56.0%`.
- Reset boundary `historyId` is `dfeaf734-48ca-4dd7-b5e7-feec46f084ca`. The post-reset live prompt has 20 injected tools and no CUA names. Filesystem MCP tools are present. The rendered prefix is 13,575 characters.
- Current `tools.effective` for `agent:main:main` lists 18 policy tools, the five `files__*` tools, and no `cua-driver__*` tools. The live prompt also injected companion tools `skill_library` and `skills_read`.
- Clawrence session `84eb5e74-baea-4f5b-ade7-94902bd1b5b5` remains `done` at seq 79. Clawrence `tools.effective` still lists 13 tools, still denies CUA, and still reports filesystem MCP as not yet connected for that session.
- `MEMORY.md` was not rewritten. Workshop skill `invoice-processing` remains present. WhatsApp binding to `main` is unchanged. `tools.toolSearch` remains `false`.

This is the recovered conversational baseline for later comparison.

## Timing and host state

Runtime-verified:

| Event | Turn 1 | Turn 2 |
| --- | --- | --- |
| Inbound | 19:22:27.799 | 19:24:49.440 |
| Provider admission | 19:22:49.733 | 19:24:50.128 |
| Model completed | 19:23:16.594 | 19:24:53.885 |
| Inbound-to-reply | about 48.8 s | about 4.4 s |

Turn 1 spent about 21.5 s assembling context, including a 21.7 s slow Git `ls-files` read. The later model call took about 26.8 s. Generation of 23 tokens at 36.4 tok/s accounts for well under one second of that call. Turn 2 reused a warm path and finished in about 4.4 s.

During the recovered window, `ollama ps` showed `qwen3:4b-instruct` loaded at 5.3 GB, 100% GPU, context 16384. After keep-alive expiry the model unloaded. Swap remained high: 3457 MB used shortly after the turns, 3337 MB used at the later inspection. Host memory pressure is already material at the current 16K window.

## Actual usage versus reconstructed estimates

OpenClaw admitted every recovered-session provider attempt on `route=compact_only` because the reconstructed estimate exceeded `promptBudgetBeforeReserve=12288`. Compaction did not rewrite history. The requests still reached Ollama and succeeded.

| Measurement | Turn 1 | Turn 2 |
| --- | ---: | ---: |
| Actual Ollama input | 8599 | 9179 |
| Actual × 1.2 | 10319 | 11015 |
| Live Gateway estimate | 13670 | 13727 |
| Live estimate / actual | 1.59 | 1.50 |
| Reconstructed estimate, installed estimator | 13572 | 14336 |
| Reconstructed estimate, no 1.2 margin | 11310 | 11946 |
| Live estimate as share of 16384 | 83% | 84% |
| Actual share of 16384 | 52% | 56% |
| Hard input limit | 14336 | 14336 |
| Pre-reserve budget | 12288 | 12288 |

Reconstructed fixed cost from the stored seq 111 / trajectory tool list:

| Component | Reconstructed tokens |
| --- | ---: |
| System prompt | 3625 |
| 20 tool schemas | 6675 |
| Empty request with 1.2 margin | 12375 |
| Empty request without margin | 10312 |

The empty recovered surface already estimates above 12288. Ordinary fresh conversation is therefore treated as over the pre-reserve budget before any user text is counted.

Source-inspected estimator behavior, from `src/agents/sessions/context-token-pressure.ts`:

- Tool schemas are estimated at 4 characters per token.
- JSON-like payloads use 3 characters per token.
- A 1.2 safety margin is applied after the character estimates.
- Preemptive compaction uses that estimate, not the later Ollama usage count.

The live first-turn estimate 13670 is close to the reconstructed 13572. The gap versus actual usage is therefore in the estimator, not in a missing reconstruction of the stored prompt. The 1.2 margin explains only part of the gap. Even the no-margin reconstruction, 11310 and 11946, remains about 30% above actual Ollama input. Actual usage multiplied by 1.2 still sits under 12288.

Turn 2 actual usage rose by 580 tokens. The live estimate rose by only 57 tokens. The estimator is a conservative budget gate. It is not a close predictor of measured prompt size.

Two later admissions were logged after the user-visible replies:

| Time | Live estimate | Relation to recovered replies |
| --- | ---: | --- |
| 19:23:16.995 | 13485 | 0.4 s after turn 1 `model.completed` |
| 19:25:24.471 | 15366 | 30.6 s after turn 2 `model.completed` |

Those later attempts did not append transcript events. The recovered-session trajectory ends at turn 2 `session.ended` 19:24:53.913. Later inspection attributed 19:23:16 to the post-reply memory flush and 19:25:24 to a skill experience review. See `docs/research/openclaw-condition-a-prestart-controls.md`. They remain excluded from the conversational baseline. The 15366 figure is still material: it is above the 14336 hard input limit, while the successful conversational turns used 8599 and 9179 tokens.

## Whether conservative estimation limits usable context

Yes. On this recovered 16K surface, conservative estimation is unnecessarily limiting usable context.

Runtime-verified effects:

- Fresh greetings that actually used about half the window were classified `compact_only`.
- The Control UI context meter followed actual Ollama usage. OpenClaw's own budget gate followed the inflated estimate.
- Compaction was considered on every recovered turn even though history was two short exchanges and `compactionCount` stayed 0.
- The earlier 19:03 and 19:15 failures already showed the operational cost of that gate: once estimated fixed cost plus retained history exceeded the hard limit, compaction could fail before Ollama was reached.

The recovered turns succeeded because the later boundary check can skip compaction when the estimated request plus reserved output still fits the 16384 window. Source-inspected `request-boundary-compaction.ts` returns without compacting when the request still fits. That skip kept conversation working. It did not restore an accurate remaining-budget figure.

Practical remaining headroom after the recovered baseline, using actual usage:

- Turn 2 used 9179 of 16384 tokens, leaving about 7200 tokens before the configured window and about 5157 tokens before the 14336 hard input limit.
- The live estimate 13727 leaves only 609 tokens before that same hard limit.

Adding more tool schemas, longer runtime context, or ordinary multi-turn history will therefore hit OpenClaw's estimated limits well before Ollama fills the 16K window. Raising context is not the first recovery step. The current 16K window still has real unused capacity on this conversational baseline.

No estimator setting was changed. `keepRecentTokens` remains 4000. Context remains 16384.

## What stayed preserved

Runtime-verified after inspection:

- Recovered Molty session kept, not reset again.
- Clawrence session unchanged.
- WhatsApp pairing and main-agent binding unchanged.
- Invoice skill unchanged.
- Filesystem MCP remains registered read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe`.
- CUA MCP remains registered. CUA tools remain off Molty's allowlist and denied for Clawrence.
- Shell, elevated, browser, email, and unsolicited messaging remain denied.
- No model was downloaded. No macOS permission was granted. Desktop tools were not restored.

## Next step

Use this recovered baseline as Condition A's expected conversational floor. A-chat turn 1 is recorded in `docs/research/openclaw-condition-a-chat-turn-1.md`. Issue one Control UI message at a time. Do not enable Tool Search, reset the recovered session, restore desktop tools, grant permissions, download models, or increase context. Condition B remains unapproved.
