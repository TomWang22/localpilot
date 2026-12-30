# Phase 0B.3 prompt architecture

**Status:** source inspected in the pinned checkout; runtime prompt captures executed.  
**Target:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.

## Why tool definitions were present in Phase 0B.2

Phase 0B.2 conversational tests used `tools.profile: minimal` and left `tools.toolSearch` unset. `resolveToolSearchConfig` in `src/agents/tool-search-config.ts` treats an unset value as enabled through `BASE_TOOL_SEARCH_DEFAULTS.enabled: true` in `src/agents/model-profiles/base.generated.ts`. Packaged docs in `docs/tools/tool-search.md` say embedded runs use Tool Search by default when the setting is unset.

Runtime 0B.3 D captures confirmed the exposed tools were `tool_search`, `tool_describe`, and `dispatch_action`. `gateway`, `presence`, and `session_status` were deferred. The minimal profile still includes session and Gateway maintenance tools. Those names remained reachable through Tool Search.

## Source trace

| Concern | Source | Runtime observation |
| --- | --- | --- |
| System-prompt assembly | `buildAgentSystemPrompt` in `src/agents/system-prompt.ts` | D cache-trace system prompt 11,287 characters. Capture report chars 11,335. Suite report chars 11,342. |
| Tool list serialization | `buildSystemPromptToolLines` in `src/agents/system-prompt-tool-list.ts` | D prompt listed the three Tool Search controls and deferred tools by name. |
| Tool Search injection | `createToolSearchTools` in `src/agents/tool-search.ts`; catalog plan in `src/agents/tool-surface-plan.ts` | Unset `tools.toolSearch` injected the three control tools. |
| `dispatch_action` instructions | `src/agents/tool-search.ts` description: “Call an exact Tool Search result id or name through OpenClaw...” | 1B D replies discussed invalid `dispatch_action` arguments. Direct 1B C-tools printed `dispatch_action` JSON as text. |
| Context budgeting | `CONTEXT_WINDOW_HARD_MIN_TOKENS = 4000` in `src/agents/context-window-guard.ts`; overflow check in `src/agents/embedded-agent-runner/run/request-boundary-compaction.ts` | 3B D P2 and P7 returned context-overflow errors. |
| Session history injection | session manager context; cache-trace later turns include prior user, assistant, and toolResult messages | Multi-turn P5 and P11 used one session id. Later turns had higher input counts. |
| Provider chat formatting | `extensions/ollama/src/stream-messages.ts`, `stream.runtime.ts` | Ollama `/api/chat` with native API. |
| Tool-schema normalization | `extensions/ollama/src/tool-schema.runtime.ts` | C used reconstructed schemas, not the normalized wire payload. |
| Tool-name aliases | `extensions/ollama/src/tool-name-aliases.ts` | Maps envelopes and strips prefixes when needed. |
| Tool-call parsing | `stream.runtime.ts` reads `message.tool_calls`; `extractToolCalls` in `stream-messages.ts` | Direct 3B C, direct 1B C-tools P2, and tool baselines recorded structured `tool_calls`. |
| Invalid tool-call recovery | `src/agents/embedded-agent-subscribe.handlers.messages.lifecycle.ts` line 180 | Logged “Assistant reply looks like a tool call, but no structured tool invocation was emitted; treating it as text.” Observed on 1B D/E and on the 3B RT-09 outside-workspace follow-up naming `move` at 23:12:28 EST. |
| `NO_REPLY` | `SILENT_REPLY_TOKEN` in `src/auto-reply/tokens.ts`; prompt text in `system-prompt.ts` lines 609-610 | No scored 0B.3 conversational reply was the silent token. |
| Oversized trajectory drop | `TRAJECTORY_RUNTIME_OVERSIZE_DROP_FIRST_DATA_KEYS` in `src/trajectory/runtime.ts` includes `systemPrompt` | Cache trace was enabled to retain the prompt. |
| Workspace files | bootstrap injection of `AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `USER.md`, `BOOTSTRAP.md` | `BOOTSTRAP.md` was still present and injected. |

## Can supported configuration disable tool exposure?

Yes, for this evaluation session, by combining supported knobs:

1. `tools.toolSearch: false` removes the three Tool Search controls.
2. `tools.profile: minimal` still exposes `presence`, `gateway`, and `session_status` unless they are denied.
3. Denying those three names, plus `group:fs` in the E0 config, produced runtime `toolNames: []`.

That complete disable is an evaluation configuration assembled from supported keys. `tools.profile: minimal` alone leaves tools exposed.

A `read` grant also permits `skills_read` unless `skills_read` is explicitly denied (`docs/tools/skills.md`). The first 1B RT-09 probe exposed both `read` and `skills_read`. The later RT-09 config denied `skills_read`. Packaged local-model docs also show `allow: ["read"]` with `deny: ["skills_read"]` and `toolSearch: false`.

Both local models resolved profile `openclaw/base` because size-class metadata was missing.

## Prompt overhead

| Condition | System prompt chars | Typical first-turn input |
| --- | --- | --- |
| Direct A/B | 28-character minimal instruction | provider prompt eval 38 on the `ready` baseline |
| Direct C prompt-only 1B | 11,287 | P1 `prompt_eval_count` 2635 |
| Direct C with tools | 11,287 plus three schemas | P1 `prompt_eval_count` 3275 for both models |
| OpenClaw D capture | report 11,335; cache 11,287 | 1B capture input 6349; 3B capture input 6327 |
| OpenClaw E capture | report 11,194; cache file 11,146 | 1B capture input 3359; 3B capture input 6415 |
| OpenClaw E0 capture | 1B report 9,914; 3B report 9,909; 3B cache file 9,861 | about 2,429–2,438 |
| OpenClaw RT-09 with `read` | 3B probe report 16,741 | 3B probe input 8870 |

Estimated prompt tokens were higher than provider-reported `promptTokens` on the D captures. Example: 3B D capture estimated 4977, provider last-call 2870, cumulative input 6327.

Direct C with tools raised first-turn prompt evaluation from 2635 on prompt-only 1B C to 3275. That increase is the measured schema overhead on this reconstruction.

## Architecture candidates

These are research candidates. They are not implementation decisions.

| Candidate | What OpenClaw already supports | What LocalPilot might still need |
| --- | --- | --- |
| Monolithic agent prompts | Default embedded prompt plus workspace bootstrap and skills directory | The default prompt is large for 1B/3B conversation on this host |
| Task-specific prompt construction | Model profiles exist. Both local models resolved `openclaw/base` | A later LocalPilot design could build a smaller conversational prompt |
| Dynamic tool exposure | Tool Search defers schemas; `tools.toolSearch: false` and allow/deny lists change exposure | Dynamic exposure helped when the remaining surface matched the task. Default exposure hurt conversation. |
| Capability-aware model routing | Model profiles exist | Routing by measured task class remains untested |
| Deterministic execution of validated model outputs | Gateway executes structured tool calls and rejects invalid schemas | Direct 3B showed a valid call can be executed by a harness without an agent loop |
| Persistent procedural knowledge retrieved on demand | Skills directory and `skills_read` exist; Skill Workshop was not exercised | Retrieval-on-demand was not evaluated |

## Differences that prevented exact C reproduction

- Cache trace stored the system prompt. The live tool payload was absent from that record.
- C tools were reconstructed from `createToolSearchTools`.
- The Ollama plugin normalizes schemas before `/api/chat`.
- Direct C did not execute tools or inject later tool results.
- Each model reused its own captured D prompt, including that capture session id.
- The first 1B C run omitted tools because the reconstructed tools file was written after the run started. The later C-tools run supplied those schemas.
