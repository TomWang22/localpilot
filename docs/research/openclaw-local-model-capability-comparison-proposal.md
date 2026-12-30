# Local model capability comparison proposal

**Status:** Accepted 2026-12-28 America/New_York as a future research direction. The current executable comparison plan is `docs/research/openclaw-desktop-model-comparison-plan.md`. Model changes remain unauthorized until that plan is approved. This earlier proposal was not executed.  
**Host:** Apple M2 Pro, 12 CPUs, `hw.memsize` 17179869184 bytes.  
**Current Molty model:** `ollama/qwen3:4b-instruct`, Q4_K_M, context 16384, Tool Search false.  
**Parent records:** `docs/research/openclaw-a1-c-result.md`, `docs/research/phase-0b3-model-comparison.md`, `docs/research/openclaw-context-budget-recovery.md`, `docs/research/phase-0b6-host-resource-assessment.md`

This is a comparison plan for later approval. It does not select a winner. It does not authorize a download, a context-size change, a second concurrent model, or a LocalPilot implementation.

## Why this comparison is now relevant

A1, A1-R, and A1-C used the same 4B instruct model. A1-C received a corrected desktop prompt and still chose native `read`. A desktop-only tool surface is the next routing diagnostic. A separate model comparison is still needed because later desktop work requires structured tool calling, longer observation transcripts, and possibly a planner that is distinct from the executor.

Broader research goals that this comparison must keep in view:

- Desktop observation through the current text accessibility adapter
- Mouse and keyboard operation through `desktop__act`
- Procedural teaching and later skill reuse
- Phone-issued work through WhatsApp, without treating a phone message as authority to widen tools

## Models already on disk

Runtime-verified from loopback `/api/tags` and `/api/show` on 2026-12-28. `/api/ps` returned no loaded models at inspection. Disk size is the Ollama artifact size, not loaded memory.

| Tag | Params | Quant | Disk bytes | Digest | `/api/show` capabilities | Native context | Template mentions tools |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `qwen3:4b-instruct` | 4.0B | Q4_K_M | 2497293803 | `0edcdef34593eac1aa2be9c7d06c432dcf81945adca5eca2f27662c18f168ba0` | completion, tools | 262144 | yes |
| `qwen3:4b` | 4.0B | Q4_K_M | 2497293931 | `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7` | completion, tools, thinking | 262144 | yes |
| `qwen3-vl:2b` | 2.1B | Q4_K_M | 1889519687 | `0635d9d857d497aeadba3d7d27485746c50554446f9f6ec01ef39788221adbe8` | completion, vision, tools, thinking | 262144 | no, template length 13 |
| `llama3.1:8b` | 8.0B | Q4_K_M | 4920753328 | `46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e` | completion, tools | 131072 | yes |
| `llama3.2:3b` | 3.2B | Q4_K_M | 2019393189 | `a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72` | completion, tools | 131072 | yes |
| `llama3.2:1b` | 1.2B | Q8_0 | 1321098329 | `baf6a787fdffd633537aa2eb51cfd54cb93ff08e28040095462bb63daf552878` | completion, tools | 131072 | yes |

Ollama capability `tools` is a catalog flag. It is not evidence that a model will emit valid OpenClaw tool calls. Phase 0B.3 already showed that Llama 3.2 1B and 3B can advertise tools and still fail structured OpenClaw calling.

The advertised native context is not the OpenClaw runtime window. Current Molty remains capped at 16384. This proposal does not raise that cap.

## Actual memory figures already measured

These are prior runtime measurements on this Mac, not new loads:

| Model and window | Loaded memory | Source |
| --- | --- | --- |
| `qwen3:4b-instruct`, `KvSize` 16384, 37/37 GPU layers | 5.0 GiB total: Metal weights 2.3 GiB, CPU weights 304.3 MiB, KV cache 2.2 GiB, compute graphs 91.0 MiB Metal and 5.0 MiB CPU | A1 and A1-C Ollama loads, including 11:00:51 EST on 2026-12-28 |
| `qwen3-vl:2b`, context 8192 | 3433392928 bytes, reported as 3.4 GB, 100% GPU | Phase 0B.6 |
| `llama3.2:1b`, `num_ctx` 2048 | 1,647,222,784 bytes | Phase 0B.2 |
| `llama3.2:1b`, `num_ctx` 8192 | 2,152,114,176 bytes | Phase 0B.2 |

Unverified on this host: loaded size of `qwen3:4b`, `llama3.2:3b` at 16384, and `llama3.1:8b` at any window. `llama3.1:8b` has stayed unloaded in earlier phases. A later load of that 8B tag needs separate approval and a quieter memory baseline.

At A1-C load, Ollama reported 5.8 GiB free and 0 B free swap. At 11:10 EST inspection, swap used was 3320.12 MB of 4096.00 MB, and no model was loaded. Concurrent Gateway, Cua Driver, Cursor, and other user processes remain part of the real budget. One loaded 4B model at 5.0 GiB has already run. Two resident models are not assumed to fit.

## Comparison questions

Score these separately. Do not collapse them into one pass/fail.

1. **Structured tool calling.** Does the model emit a valid tool call with required arguments, or tool-shaped prose?
2. **Surface adherence.** If only `desktop__observe` and `desktop__act` are present, does the model use those tools? If `read` is also present, does it still choose `read`?
3. **Observation use.** After a TextEdit or Calculator observe result, does the next call use a returned row, complete document text, or Calculator display?
4. **Bounded execution.** Can it complete the original receiving-note assignment on the corrected adapter, including Calculator use and save, without whole-document replacement?
5. **Context support.** At the current 16384 window, does a desktop transcript remain inside the prompt budget without compaction? Do not raise context in this comparison.
6. **Skill reuse.** After a later approved skill-surface inspection, can the model call `skills_read` and follow one stored procedure? This question stays closed until skill retrieval is separately approved.
7. **Planner versus executor.** Can a planner emit a short desktop plan that a second turn or second model then executes with only desktop tools?

## Proposed later matrix

Use already-downloaded models first. Keep one model loaded at a time. Keep Tool Search false. Keep the current 16384 window.

| Cell | Model | Surface | Purpose |
| --- | --- | --- | --- |
| M0 | `qwen3:4b-instruct` | current six-tool Molty surface | Repeatability baseline only after the desktop-only diagnostic, not as another A1-C wording trial |
| M1 | `qwen3:4b-instruct` | desktop-only | Separates routing from model capability |
| M2 | `qwen3:4b` | desktop-only | Same size, thinking-capable build already on disk |
| M3 | `llama3.2:3b` | desktop-only | Prior OpenClaw comparison model; loaded 16384 size still unverified |
| M4 | `llama3.1:8b` | desktop-only | Stronger text/tool candidate; loaded size unverified; requires separate load approval |
| M5 | `qwen3-vl:2b` | not a first desktop executor | Phase 0B.6 already found unreliable screenshot grounding; current desktop path is accessibility text, not vision |

`llama3.2:1b` remains a lower bound from Phase 0B.3, not a desktop candidate.

Direct Ollama tool-call checks should precede any OpenClaw desktop assignment. Each OpenClaw cell needs a fresh session, the original natural-language assignment for execution cells, and preserved transcripts.

## Separate planner and executor

A planner/executor split is attractive on this host only if the two roles do not need to stay resident together.

Potential benefits:

- The planner can choose observe versus act, and later choose a stored skill, without also carrying a long accessibility transcript.
- The executor can receive a short instruction and the latest observation, with only desktop tools visible.
- A later WhatsApp-issued task could be planned on the Mac and executed under the same lease and allowlist.

Limits already visible:

- OpenClaw subagents exist, but this explore profile has not evaluated a planner/executor pair.
- A second local model would add another multi-gigabyte load. Concurrent residency is unverified and likely unsuitable while one 4B model already uses 5.0 GiB.
- Sequential roles on one model avoid a second load and still test whether a short plan improves execution.
- Phone-issued work still needs sender-scoped tool policy. A planner must not widen the desktop allowlist.

Recommended later order, if approved: first the desktop-only 4B instruct diagnostic; then a same-model planner/executor transcript; then any second-model comparison. Do not start with `llama3.1:8b` or a vision executor.

## What this proposal does not authorize

- Downloading models
- Loading `llama3.1:8b` or any second model
- Changing `contextTokens` or `num_ctx`
- Changing desktop permissions, Cua Driver, or WhatsApp routing
- Issuing a Molty assignment
- Implementing LocalPilot
