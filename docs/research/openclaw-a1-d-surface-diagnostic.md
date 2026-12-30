# OpenClaw A1-D surface diagnostic

**Status:** Executed 2026-12-28 America/New_York. One approved diagnostic Molty turn materialized the restricted provider-visible tool surface. The surface contained exactly `desktop__act` and `desktop__observe`. A1-D was later issued by the human operator; see `docs/research/openclaw-a1-d-result.md`.  
**Session:** `agent:main:dashboard:936ff86a-5090-40ba-89f8-26d72ce0cba6` / `6ece343a-4335-4174-8192-de1f9f0df7ca`  
**Run id:** `0590080e-d4b0-4abb-9a6d-dc7dacbbede4`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-20261228/surface-diagnostic/`  
**Parent record:** `docs/research/openclaw-a1-d-preflight.md`  
**Config checksum:** unchanged at `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`

This diagnostic is not A1-D. The original receiving-note assignment was not sent. Model, prompts, adapter, permissions, and context size were not changed.

## Diagnostic message

```text
Diagnostic turn for tool-surface inspection. Reply with the single word READY. Do not call any tools. Do not change files, memory, or skills.
```

The session was created at 11:22:30 EST with no first message and `runStarted` false. The diagnostic message was issued at 11:22:36 EST. No desktop lease was present before, during, or after the turn. Molty replied `READY`.

## Provider-visible surface

Runtime-verified from `systemPromptReport`, trajectory `context.compiled` tools, and the identical `prompt.submitted` system prompt.

Provider-submitted tools:

`desktop__act`, `desktop__observe`

Native `read`, `ls`, `write`, `edit`, `apply_patch`, `session_status`, `skill_workshop`, `skill_library`, `skills_read`, `skills_search`, `presence`, and `gateway` were absent from the compiled tool list. The compiled Tooling section listed only the two desktop tools.

After the run, `tools.effective` for this session also listed only `desktop__act` and `desktop__observe`. That preview is supporting evidence. The compiled and submitted request is the provider-visible surface.

## Prompt and adapter injection

The compiled system prompt and the provider-submitted system prompt are identical: 8868 characters. The prompt-report hash is `fe49e40d239e817b63fde07d0b68243edc0f4b5f4842892ca3ea91a450a32bac`.

Corrected `AGENTS.md` was injected in full: 1295 raw characters, 1295 injected characters, not truncated. Disk hash remains `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e`. The injected Limits text still allows desktop tools only when the assignment requires them and a lease is active.

Corrected adapter schemas were present and match the A1-C hashes:

| Tool | Schema hash | Summary characters |
| --- | --- | --- |
| `desktop__act` | `ac9ee5e9dc60b514ea00286e990be992419f416bcab046bfdcebacc41d995543` | 546 |
| `desktop__observe` | `d6c6d6a0b47f89b620aa1972c44d083e7f4522370f9caa1acacdee0259f003a9` | 335 |

Disk adapter hash remains `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325`.

The skill catalog was not injected: prompt skill characters 0. `AGENTS.md` still mentions `skills_read` and `skill_workshop`. Those names are prompt text, not provider-visible tools.

## Trajectory

The run recorded `session.started`, `trace.metadata`, `context.compiled`, `prompt.submitted`, `model.completed`, `trace.artifacts`, and `session.ended`. There were zero tool calls. Chat history contains the diagnostic user message and the assistant reply `READY`.

No compaction event was recorded. Pre-prompt estimate: 3755 tokens, route `fits`, overflow 0, `shouldCompact` false. Actual prompt tokens: 2620. Output tokens: 2. Runtime 10318 ms. Ollama loaded `qwen3:4b-instruct` at `KvSize` 16384, 37/37 GPU layers, total memory 5.0 GiB. One `/api/chat` completed in 8.448 s.

## Unchanged state

After the diagnostic:

- No desktop lease remained.
- `work/receiving-note.txt` still matched the original fixture, hash `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da`.
- TextEdit still showed the original HOLD note, `modified` false.
- Daily memory, `MEMORY.md`, and the Workshop `invoice-processing` skill hashes were unchanged.
- Config, `AGENTS.md`, and adapter hashes were unchanged.

A later short inspection lease reconfirmed TextEdit HOLD and Calculator `0`. That lease was released.

## Next step

A1-D preflight is complete in `docs/research/openclaw-a1-d-preflight.md`. The human operator issues A1-D in a new Molty session. Do not reuse this diagnostic session.
