# OpenClaw context budget recovery and capability scalability

**Status:** Phase 1 recovery applied 2026-12-27 America/New_York. The later 19:15 same-session retries failed. The failed transcript was preserved and `agent:main:main` was reset. The 19:23 and 19:24 fresh-session turns succeeded and are recorded in `docs/research/openclaw-recovered-conversational-baseline.md`. Tool Search was not enabled, and 24K/32K context was not loaded.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`.  
**Backup:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/openclaw.json.pre-cua-tool-surface-recovery-20261227T191105`  
**Backup checksum:** `bb0ba4f48eedb471ecafd1f67d15aea01b17b4f617220e1d0245003d88444981`  
**Current explore checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Documented:** installed OpenClaw docs.
- **Source-inspected:** research clone or installed runtime source.
- **Configured:** present in the current explore config or on-disk state.
- **Runtime-verified:** a command or status check executed on this Mac during this investigation.
- **Reconstructed:** computed from stored failed-run schemas with the installed OpenClaw token estimator. Not a live post-change model request.
- **Estimated:** arithmetic from inspected model metadata. Not a load measurement.
- **Blocked:** withheld pending user retry or later approval.

## Phase 1 — Restore conversation

### Change

Runtime-verified:

- Config backup matched the pre-change file.
- Only `agents.entries.main.tools.alsoAllow` changed.
- Removed `cua-driver__list_apps`, `cua-driver__list_windows`, and `cua-driver__get_window_state` from Molty.
- Kept MCP server `cua-driver` registered with `mcp --direct` and the same three-tool filter.
- Kept filesystem MCP, Clawrence `cua-driver__*` deny, WhatsApp binding to `main`, `tools.toolSearch: false`, `qwen3:4b-instruct`, `contextTokens`/`num_ctx` 16384, invoice skill, and session `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`.
- Gateway hot reload applied at 19:11:11. Session transcript still ends at seq 90 with status `failed`.

### Effective tool surface

Runtime-verified `tools.effective` after reload:

Molty (`agent:main:main`) now lists 18 policy tools:

- core: `apply_patch`, `edit`, `gateway`, `ls`, `presence`, `read`, `session_status`, `web_fetch`, `web_search`, `write`
- plugin: `memory_get`, `memory_search`, `skill_workshop`
- MCP: `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, `files__search_files`

No `cua-driver__*` tool remains on Molty. Clawrence still lists no CUA tools and still denies `cua-driver__*`. Clawrence `tools.effective` still reports filesystem MCP as not yet connected for that session.

The last failed live prompt also injected `skill_library` and `skills_read`. Those companion tools were absent from this `tools.effective` listing. The reconstructed fixed-prompt estimate below keeps them, matching the stored failed-run tool list minus the three CUA schemas.

### Estimated fixed prompt

Reconstructed with the installed estimator from the failed-run system prefix and stored schemas:

| Surface | Tools in reconstruction | Estimated fixed tokens | Fits 14336 hard limit |
| --- | ---: | ---: | --- |
| Failed 19:03 prompt | 23 | 15470 | No |
| Same prefix without CUA schemas | 20 | 12413 | Yes, spare 1923 |
| Original pre-MCP 15-tool surface | 15 | 10665 | Yes |

The failed-run error recorded fixed instructions and tools as 15470, retained history 5334 then 5399, and reserved reply 2048. After CUA removal, the reconstructed fixed cost is under the hard limit, so compaction can run. History still exceeds the remaining 1923-token hard-limit remainder, so a successful retry still depends on compaction. That retry has not happened.

### User retry

The user retried at 19:15. Same-session recovery failed again. Details are in `docs/research/openclaw-post-recovery-retry-and-fresh-baseline.md`. The original CUA schemas were replaced by unavailable placeholders, compaction failed with `summary_failed`, and the request did not reach Ollama.

## Phase 2 — Dynamic tool discovery

### Why `tools.toolSearch` was disabled

Configured: explore config still has `tools.toolSearch: false`.

Prior runtime evidence from Phase 0B.3:

- Unset Tool Search is enabled by default (`BASE_TOOL_SEARCH_DEFAULTS.enabled: true`).
- Condition D left Tool Search on and exposed `tool_search`, `tool_describe`, and `dispatch_action`.
- Condition E set `tools.toolSearch: false` and scored better on the 3B suite.
- Phase 0B.3 prompt architecture recorded that default Tool Search exposure hurt conversation, while `tools.toolSearch: false` plus allow/deny lists changed exposure.
- Later evaluation proposals kept Tool Search off unless a later note justified turning it on.

The current explore profile inherited that direct-schema setting. It was a reliability choice for small local models, not a context-budget choice made after the CUA overflow.

### Current model and provider support

Documented and source-inspected:

- Tool Search is an OpenClaw embedded/Copilot surface, independent of a provider-native tool-search API.
- `qwen3:4b-instruct` advertises `completion` and `tools`.
- Native Ollama transport keeps `web_search`, and when Tool Search is unset also keeps `web_fetch`, `memory_search`, and `memory_get` direct.
- Explicit `tools.toolSearch: true` or object settings keep configured behavior. Local Ollama models use compact search limits 5 and 10.

Runtime Tool Search behavior on this explore Gateway is unverified. It remains off.

### Whether it reduces initially injected schemas

Documented and source-inspected. This is deferred schema loading, not skill discovery:

- Direct mode (`toolSearch: false`) injects every policy-approved tool schema.
- Tool Search mode injects `tool_search`, `tool_describe`, `dispatch_action`, a bounded name directory, and only direct-visible schemas.
- `tool_describe` returns the full input schema into the conversation when needed.
- Skill discovery remains a separate catalog plus `skills_read`.

Ordinary `tools.effective` listing is not proof of deferred injection. A search that still sends every schema would not be Tool Search.

### MCP on-demand loading

Source-inspected `selectDirectMcpToolNames` in `src/agents/tool-search-catalog.ts`:

- MCP tools with server instructions are not kept direct unless explicitly placed or always-loaded.
- MCP tools without instructions stay direct only while their combined schema JSON is at most 8,192 bytes. If that budget is exceeded, none of those MCP tools stay direct.
- The failed Molty prompt included CUA server instructions and no files-server instructions.
- Current files schemas reconstructed at about 5.4k JSON characters, under 8,192. CUA plus files exceeded that budget.

Implication, unverified on this Gateway: enabling Tool Search now, with CUA still registered but not allowed for Molty, could leave the five files tools direct because they publish no instructions and fit the 8,192-byte budget. Re-adding CUA later would likely defer CUA tools because CUA publishes instructions. That is the useful distinction between authorization and injection.

### Authorized without every-turn schemas

Documented: allow/deny still authorize first. Tool Search changes presentation, not permission. Filesystem, desktop, messaging, research, and skill tools can remain authorized while deferred. Messaging and native `computer` remain denied in the current explore policy. Desktop CUA tools are registered and currently withheld from both agents' effective surfaces.

### Persistence across turns

Source-inspected:

- The first Tool Search turn can pin initially direct MCP names in `sessionPinnedToolNames`.
- Later turns restore that pin from session tool listing.
- A described schema enters conversation history as a tool result. That is not the same as permanently promoting the schema into the system tool list.
- A documented release path that unloads a discovered schema from later turns was not found in the inspected Tool Search docs. Session pin restoration implies initially direct tools stay direct for the session. Deferred tools stay deferred unless later pinned.

Runtime confirmation on Molty or Clawrence is unverified.

### Discovery overhead

Documented bounds:

- Capability directory limited to 18,000 characters.
- MCP directory limited to 4,096 UTF-8 bytes.
- Search response budget 4,000 characters.
- Extra discovery turns can cost more than direct schemas when the catalog is small.

Phase 0B.3 measured that default Tool Search increased first-turn input on the then-current catalog. A current 16K `qwen3:4b-instruct` measurement with Tool Search on is unverified.

### Multi-agent independence

Configured and documented: tool policy is per agent. Molty and Clawrence already have different CUA denies. Tool Search itself is a global `tools.toolSearch` setting in the current config. Per-agent Tool Search overrides were not found. Independent identities, workspaces, and session stores remain per agent.

## Phase 3 — Prompt and context accounting

Figures below use stored Molty prompts from the last successful 15:44 turn and the failed 19:03 turn. Character counts are from the stored rendered system prompt unless noted. Token figures marked reconstructed use the OpenClaw estimator. Last successful Ollama usage was 8636 prompt tokens for the whole request, not a component split.

| Component | Evidence | Size | Disposition |
| --- | --- | --- | --- |
| System instructions | Stored prefix | 13,463 chars on both turns | Essential. Care, tooling, memory, and permission sections should stay. |
| Agent identity and personality | `IDENTITY.md` 101 bytes, `SOUL.md` 478 bytes, injected | Small | Essential. |
| `USER.md` | 653 bytes, injected | Small | Essential preference boundary. |
| `MEMORY.md` | 109 bytes, injected | Small | Essential, currently nearly empty. |
| `AGENTS.md` | 1,079 bytes, injected | Small | Essential operating rules. |
| Skills catalog | Rendered `## Skills` section 2,365 chars; workshop currently only `invoice-processing` | Moderate and grows with learned skills | Compressible later; keep `skills_read`. |
| Individual tool schemas | Failed run 23 schemas; reconstructed tool tokens 9,282 before margin | Dominant variable cost | Dynamically loadable. |
| MCP server instructions | Failed rendered prompt added 1,930 chars of CUA instructions | Moderate | Dynamically loadable with the MCP tools. Files server published none. |
| Conversation history | Failed estimate 5,334–5,399; last successful post-compaction Ollama prompt 8,636 including fixed cost | Grows until compaction | Compactable. |
| Tool results | Last successful turn tool result 144 chars | Usually small; can spike | Compactable / truncatable. |
| Reserved output | Config `maxTokens`/`num_predict` 2048 | Fixed | Essential reserve. |

Safety and permission text is essential. Token recovery should not remove `AGENTS.md` limits, deny lists, or approval boundaries.

Clawrence workspace files are larger (`IDENTITY.md` 4,557 bytes). A Clawrence component budget after the MCP additions is unverified because Clawrence has not taken a post-MCP turn.

## Phase 4 — Context scaling

Runtime-verified current state:

- Model `qwen3:4b-instruct`, Q4_K_M, advertised context length 262144.
- Explore config still caps OpenClaw at `contextTokens: 16384` and Ollama at `params.num_ctx: 16384`.
- `ollama ps` was empty after the earlier keep-alive expired. No 24K or 32K load was attempted.
- Host swap was 3503.75 / 4096 MB used with the model unloaded. Memory pressure is already high.

Documented OpenClaw/Ollama contract:

- Native `/api/chat` sets `options.num_ctx` from `params.num_ctx`, else from `contextTokens`.
- `contextTokens` caps OpenClaw's active-input budget.
- The advertised 262144 window must not be treated as the runtime window.
- 24K and 32K are ordinary `num_ctx` values below the model's native maximum. They are not currently configured.

Estimated KV cache from inspected metadata: 36 layers, 8 KV heads, embedding 2560, head dim 80. FP16 KV estimate is about 90 KiB per token:

| `num_ctx` | Estimated KV | Status |
| ---: | ---: | --- |
| 16384 | ~1.4 GiB | Current configured window. Prior loaded size at this window was 5.3 GB. |
| 24576 | ~2.1 GiB | Estimated only. |
| 32768 | ~2.8 GiB | Estimated only. OpenClaw local discovery often caps at 32768. |

These estimates are not residency, latency, or swap measurements. Measuring 16K/24K/32K requires later approval, a quieter memory baseline, and matching `contextTokens` with `num_ctx`. The advertised OpenClaw context was not increased.

## Phase 5 — Long-term multi-agent scalability

The recovery goal is to keep authorized capabilities without injecting every schema into ordinary conversation.

| Approach | What exists now | Fit for this host | Limit |
| --- | --- | --- | --- |
| Direct schemas plus allow/deny | Current explore setting | Predictable for a small catalog | Another MCP can overflow 16K again. |
| Tool Search deferred schemas | Product default when unset | Best existing match for growing MCP catalogs | Extra discovery turns; small local models previously did worse; current 4B runtime unverified. |
| Task-specific tool surfaces | Per-agent `alsoAllow`/`deny` | Already used for Molty vs Clawrence | Manual, and ordinary conversation still pays for every allowed schema. |
| Specialist delegation | Separate agents, workspaces, histories | Preserves identity | WhatsApp currently binds only to Molty. Delegation tools are not on the current minimal surface. |
| Compact MCP schemas | Not a current explore setting | Could shrink CUA descriptions | Does not by itself defer unused tools. |
| Larger context windows | Model supports far more than 16K | May restore headroom | Unmeasured memory cost on 16 GB with current swap pressure. |

Recommended sequence, not yet applied:

1. User retries the preserved Molty session on the reduced CUA surface.
2. If that reply fits after compaction, keep the session.
3. Evaluate Tool Search on a disposable or later approved turn before restoring CUA tools to Molty.
4. Measure 24K/32K only after approval and only with matching Ollama `num_ctx`.
5. Restore desktop capability through deferred or task-specific exposure, not by putting every future integration into the ordinary conversational prompt.

Independent agent identities, skills, and histories remain intact. No model was downloaded. No desktop permission was granted. WhatsApp routing was not changed.
