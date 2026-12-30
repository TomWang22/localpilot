# OpenClaw Condition A pre-start controls

**Status:** Recorded 2026-12-27 America/New_York before any Condition A assignment. Condition A isolated Control UI sessions are approved. A-chat turn 1 is recorded in `docs/research/openclaw-condition-a-chat-turn-1.md`. The completed six-turn A-chat script is recorded in `docs/research/openclaw-condition-a-chat-six-turn-report.md`. Broader software-operator architecture is recorded in `docs/research/openclaw-general-software-operator-architecture.md`. Executable procedures and demonstration-based learning are recorded in `docs/research/openclaw-executable-procedures-and-demonstration-learning.md`. CUA perception and screen-to-action integration are recorded in `docs/research/openclaw-cua-perception-and-screen-to-action.md`. The empirical integration test plan is recorded in `docs/research/openclaw-empirical-integration-test-plan.md`. The failed A-files run is recorded in `docs/research/openclaw-condition-a-files.md`. A-teach is recorded in `docs/research/openclaw-condition-a-teach.md`. A-recall is recorded in `docs/research/openclaw-condition-a-recall.md`. Condition A is accepted as recorded. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`. Condition B remains unapproved. No config change, runtime patch, safeguard disable, model download, context increase, routing change, desktop permission, or extra tool authorization was applied.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Recovered session preserved:** `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` on `agent:main:main`, status `done`, transcript max seq 115.  
**Clawrence preserved:** `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`.  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Assignment pack:** `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot. No assignment was issued.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, audit row, Gateway record, or local tokenizer count executed on this Mac.
- **Source-inspected:** research clone or installed runtime source.
- **Documented:** installed OpenClaw docs.
- **Reconstructed:** computed from stored prompts and the installed estimator or the local GGUF tokenizer.
- **Unresolved:** observed, with the remaining gap stated.

## Persistent-state isolation

A fresh session does not reset learned skills or workspace memory. Condition A and later Condition B must start from the same skill and memory state.

Runtime-verified snapshot, copied without changing live files:

| Path | SHA-256 |
| --- | --- |
| `workshop-skills/invoice-processing/SKILL.md` | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| archive patch `invoice-processing` | `2a32321f48d1e07f610c7e43548a943878b4b0d6e1d3f525adc0ed2b39bdc713` |
| `MEMORY.md` | `811823825c06f5194f9467ad23e3c39cc4054be4e2b20ff758aed9822cf793f2` |
| `USER.md` | `b1826bc4653a026c8e4c9d0f570136c3eab34ed62ff5ef595199a748dc3268f2` |
| `memory/2026-12-27.md` | `2e4efa8cb63d6b192e711790c4bebc58e8bf98aca34f12a9f575985995af07a3` |
| `memory/2026-12-27-1918.md` | `0fa745ccced13f3aa5d8b8d7139b5ed332e193a4487c76e26e4dc77f27fc963e` |
| `memory/2026-12-27-1541.md` | `7af9522ccdefabecf80c597a31d5a5e879b33821e8014bd6649e0b8726dc37bc` |
| `memory/2026-12-27-1514.md` | `a8d7fa2176dd1c98df20c89036afbc967fc871269458808931b7af45f3e78afb` |

Live hashes matched the snapshot after the copy. The only live workshop skill is `invoice-processing`. `probe-folder-brief` is absent.

Restore rule:

1. After each Condition A session, compare live hashes with the snapshot.
2. If a session changed skills or memory, restore the snapshot before the next teaching or recall session that must start from the shared baseline.
3. After A-recall is recorded, restore the snapshot again so a later approved B-teach starts from the same state.
4. Restore copies snapshot files back. It does not edit `invoice-processing` in place, and it does not delete recovered Molty history.

Isolated Control UI sessions keep recovered WhatsApp history out of the experiment. They do not isolate Skill Workshop or `MEMORY.md`. The snapshot is the isolation control for those stores.

## Identical conversational follow-ups

The earlier pack left turns 4 to 6 dependent on the agent's turn-3 answer. That would make A-chat and B-chat consume different context. The revised pack scripts all six chat turns. The human sends the same text in both conditions.

A-files uses one exact filesystem request. Teaching uses ordinary conversation, then a separate recall session. Those scripts are also identical across conditions.

## Latency versus generation speed

Record these separately:

- End-to-end latency: inbound timestamp to assistant completion.
- Model-call time: provider admission to `model.completed`.
- Generation speed: transcript `generationTokensPerSecond`.
- Output token count.

Recovered baseline, runtime-verified:

| Measurement | Turn 1 | Turn 2 |
| --- | ---: | ---: |
| Inbound to reply | about 48.8 s | about 4.4 s |
| Generation | 36.4 tok/s | 34.7 tok/s |
| Output tokens | 23 | 29 |

Turn 1 generation of 23 tokens at 36.4 tok/s is well under one second. Most of the 48.8 s was assembly and the model call, not token generation speed.

## Token estimator, separate from Tool Search

This section does not enable Tool Search and does not patch the estimator.

### Algorithm

Source-inspected `src/agents/sessions/context-token-pressure.ts` and `packages/normalization-core/src/cjk-chars.ts`:

- Ordinary text uses `CHARS_PER_TOKEN_ESTIMATE = 4`, plus CJK weighting and dense-run extras for long identifiers, numbers, and punctuation.
- JSON-like payloads use 3 characters per token.
- Tool schemas are serialized as JSON of `{name, description, parameters}` and estimated at 4 characters per token.
- Each message adds 12 boundary tokens. Structured content blocks add 6.
- `SAFETY_MARGIN = 1.2` is applied after those estimates.
- A request with no matching provider measurement uses the transcript estimate. After a matching Ollama measurement, later pressure can reuse `usage.contextUsage` and add only unmeasured content with the safety margin.

Documented:

- Control UI **View context** sizes are character-based estimates from the last matching run, not the provider tokenizer.
- `/status` can show the pre-prompt estimate with `~` and `est`.
- Compaction docs say a request with no measurement uses nominal occupancy, and content appended after a measured response carries the estimator's safety margin.

Runtime-verified recovered session:

- Turn 1 and turn 2 stored `contextUsage.promptTokens` 8599 and 9179 from Ollama `prompt_eval_count`.
- Live estimates were 13670 and 13727, both `route=compact_only`.
- Session `contextBudgetStatus.source` after turn 2 was `pre-prompt-estimate`.
- `promptBudgetBeforeReserve` is 12288 because the default 20,000-token reserve is capped at one quarter of 16384, which is 4096.

### Ollama tokenizer differences

Runtime-verified:

- Local model blob is GGUF v3, architecture `qwen3`, name `Qwen3 4B Instruct 2507`.
- Tokenizer metadata: `tokenizer.ggml.model = gpt2`, `tokenizer.ggml.pre = qwen2`, 151936 tokens, 151387 merges, `add_bos_token = false`.
- Installed Ollama 0.22.0 has no `/api/tokenize` endpoint.
- A local BPE count of the stored recovered system prompt, using that GGUF vocab and merges, produced 0 unknown tokens.

Reconstructed comparison, not a live Ollama request:

| Text | Chars | Local Qwen tokens | OpenClaw 4-char estimate | Estimate / Qwen |
| --- | ---: | ---: | ---: | ---: |
| `Hey. How's it going?` | 20 | 7 | 5 | 0.71 |
| Recovered system prompt | 13575 | 3043 | 3613 | 1.19 |
| Recovered tool-schema JSON | 22692 | 4865 | 6740 | 1.39 |
| Ollama-style tool wrapper lines | 23310 | 5010 | 6954 | 1.39 |

System prompt plus Ollama-style tools counted 8053 local Qwen tokens. Recovered turn 1 actually used 8599. The remaining ~546 tokens are consistent with chat-template wrappers, runtime context, and the user message. The live OpenClaw estimate 13670 is far above that measured prompt.

The estimator can under-count a short English greeting and over-count JSON tool schemas. The 1.2 margin then widens the gap. On this surface, schema accounting is the larger tokenizer mismatch.

### Documented calibration and configuration

No documented Ollama-specific estimator calibration, `charsPerToken` override, or safety-margin setting was found in the installed docs or config schema.

Related documented controls, none of which were changed:

- `contextTokens` and `params.num_ctx` set the window Ollama is asked to use.
- `agents.defaults.compaction.keepRecentTokens` is 4000 on this profile.
- Compaction reserve defaults to 20,000 and is capped at one quarter of the window.
- `agents.defaults.compaction.memoryFlush.softThresholdTokens` defaults to 4000.
- `tools.toolSearch` changes which schemas are presented. It does not change the estimator.

No runtime patch was applied. Safeguards remain enabled.

## Post-reply estimates at 19:23:16 and 19:25:24

These admissions are now attributed. They were private background runs. They did not append recovered-session transcript events.

### 19:23:16.995, estimate 13485: memory flush

Runtime-verified:

- Turn 1 `agent.run.finished` at 19:23:16.605.
- Internal run `8b61544c-c1ce-4d52-a1a7-385cf89ed671` started at 19:23:16.996 on `agent:main:internal-session-effects:8b61544c-c1ce-4d52-a1a7-385cf89ed671-c0854bc2a7652fa4`.
- That run finished succeeded at 19:23:27.845.
- The session row records `memoryFlush: {kind: succeeded, compactionCount: 0}`.
- Memory files were unchanged after 19:18. This flush made no audited tool call.
- Earlier same-day memory-flush-style internal runs used the same unnamed `internal-session-effects:<uuid>` pattern. The 09:35 and 14:42 runs also logged `Memory flush writes are restricted to memory/2026-12-27.md`.

Documented: the flush runs after the reply, on a private detached view, once per compaction cycle. Source-inspected flush tool projection keeps `read` and persistence tools, which matches a slightly lower estimate than the foreground turn.

Turn 2 did not start another immediate flush. That matches the once-per-cycle rule.

### 19:25:24.471, estimate 15366: skill experience review

Runtime-verified:

- Turn 2 finished at 19:24:53.911.
- Review run `skill-workshop-review:59f2b114-f46e-4dd1-95eb-4b05c8b8191b` started at 19:25:24.472, 30.6 s later.
- It called `skill_workshop` at 19:25:30.108 and finished succeeded at 19:25:32.742.
- Workshop skills remained `invoice-processing` only.
- Main-session usage for the 19:15 quarter stayed 17778 input tokens, the sum of the two conversational turns. The review was not rolled into that conversational usage.

Documented and source-inspected: a queued review normally starts after 30 seconds idle. The review forks the conversation, appends a review instruction, and may call only `skill_workshop`. Trigger `memory` is blocked from skill review, so the 19:23 run was not that review.

The review estimate 15366 is above the 14336 hard input limit. The review still succeeded. How that background run passed admission is unresolved. Conversational recovered turns stayed at 8599 and 9179.

Why the 10-iteration threshold was met after two recovered turns is also unresolved. Counts are in memory. Reset cancels a queued review. Whether reset also cleared the main-session counter was not runtime-verified.

## Tool Search schema deferral: Condition A baseline only

Condition A keeps `tools.toolSearch: false`. Direct injection is the current measured surface.

Runtime-verified recovered prompt report after turn 2:

- 20 injected tools, listed in the recovered baseline.
- Report `schemaChars` 10107. Stored schema JSON reconstruction is about 22,578 to 22,692 characters, depending on serialization.
- No `tool_search`, `tool_describe`, or `dispatch_action`.
- Files tools were injected directly.

`tools.effective` is an authorization listing. Condition A must record the stored system prompt and injected tool names after each session. Later Condition B, if approved, is deferred only if those stored prompts omit deferred schemas rather than adding discovery tools beside the current 20 schemas.

Documented Tool Search behavior, unverified on this Gateway until Condition B: deferred tools stay callable through discovery, and some tools can remain direct.

## Ordinary conversational teaching

The earlier teaching script asked the agent to save a named `SKILL.md`. The desired experience is ordinary teaching: the user describes a procedure in conversation and later asks for it again.

The revised A-teach script never names `SKILL.md` or `skill_workshop`. Persistence is judged afterward from workshop files, memory files, and a fresh A-recall session. A claim without a stored procedure is recorded as a teaching miss, not repaired by a follow-up instruction to write a skill file.

## What stayed preserved

Runtime-verified at snapshot time:

- Recovered Molty session unchanged.
- Clawrence session unchanged.
- WhatsApp pairing and main binding unchanged.
- Invoice skill unchanged.
- `tools.toolSearch` remains `false`.
- Model remains `qwen3:4b-instruct`. Context remains 16384.
- Filesystem MCP remains read-only. CUA tools remain withheld.
- No assignment was issued.
