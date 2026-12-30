# Controlled local-model desktop comparison plan

**Status:** Phase 1 offline replay executed 2026-12-28 America/New_York. Results are in `docs/research/openclaw-phase1-offline-replay-result.md`. No candidate met the viability rule. Phase 2 unguided live trials were not started. A later offline teaching experiment is recorded and accepted. A supervised demonstration-and-reuse evaluation is recorded and accepted in `docs/research/openclaw-supervised-teach-reuse-result.md`.  
**Host:** Apple M2 Pro, 12 CPUs, `hw.memsize` 17179869184 bytes.  
**Current resident model at plan writing:** `qwen3:4b-instruct`, `/api/ps` size 5326976032 bytes, context 16384.  
**Baseline:** `qwen3:4b-instruct` A1-F and the 18:54 same-session follow-up.  
**Parent records:** `docs/research/openclaw-a1-f-molty-desktop-result.md`, `docs/research/openclaw-a1-f-same-space-retry-result.md`, `docs/research/openclaw-local-model-capability-comparison-proposal.md`, `docs/research/phase-0b3-model-comparison.md`  
**Evidence for preserved Calculator observations:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-run-20261228/` and `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-same-space-retry-20261228/run/replay-source-observations/`  
**Live execution path if later approved:** Cua Driver 0.37.0 and desktop adapter v0.3  
**Config checksum:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

This plan compares already-downloaded local models on the existing validated desktop infrastructure. It does not select a winner in advance. It does not authorize execution until the human operator approves it.

## Why this comparison is now the next step

A1-F and the 18:54 follow-up used `qwen3:4b-instruct`. A1-F observed Calculator, typed into a Calculator button row, then called workspace `read`. The follow-up reused the failed session, received the same six-tool surface, and made no tool calls. Another Instruct retry, an assignment rewrite, and an adapter rewrite are out of scope.

The remaining question is whether a different already-downloaded model can select appropriate desktop actions from the same Calculator observations and, if so, complete the same supervised Calculator-to-TextEdit assignment.

## Candidates already on disk

Runtime-verified from loopback `/api/tags`, `/api/show`, and `/api/ps` on 2026-12-28 around 18:57 EST. Disk size is the Ollama artifact size, not loaded memory. `/api/show` does not load a model.

| Tag | Role | Params | Quant | Disk bytes | Digest | `/api/show` capabilities | Native context |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `qwen3:4b-instruct` | Existing baseline | 4.0B | Q4_K_M | 2497293803 | `0edcdef34593eac1aa2be9c7d06c432dcf81945adca5eca2f27662c18f168ba0` | completion, tools | 262144 |
| `qwen3:4b` | Candidate, thinking enabled | 4.0B | Q4_K_M | 2497293931 | `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7` | completion, tools, thinking | 262144 |
| `llama3.1:8b` | Candidate | 8.0B | Q4_K_M | 4920753328 | `46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e` | completion, tools | 131072 |

Ollama capability `tools` is a catalog flag. Phase 0B.3 already showed that an advertised tools capability is not evidence of valid OpenClaw tool calls. Phase 1 later measured loaded size: `qwen3:4b` 5326976032 bytes at context 16384, and `llama3.1:8b` 7905732608 bytes at context 16384.

Current live Molty allowlist contains only `ollama/qwen3:4b-instruct`. Current provider model entry sets `reasoning: false`. OpenClaw thinking for a thinking-capable Ollama model is off unless `params.think` or `params.thinking` is set. `qwen3:4b` thinking therefore stays off unless this plan is approved and that setting is applied for the candidate run only.

Other downloaded tags (`qwen3-vl:2b`, `llama3.2:3b`, `llama3.2:1b`) are outside this comparison.

## Host sample at plan writing

Runtime-verified at 18:56–18:57 EST, with `qwen3:4b-instruct` still resident:

| Measurement | Value |
| --- | --- |
| System-wide memory free percentage | 32–33% |
| Swap | 4790.88–4806.88 MB used / 6144.00 MB total |
| Loaded models | one: `qwen3:4b-instruct` |

These figures are a current sample, not a quiet baseline. `llama3.1:8b` fitness cannot be decided until the resident Instruct model is unloaded and a fresh preflight is recorded. Two resident models are not assumed to fit.

## Invariants

Keep these unchanged across replay and any later live trial:

- Desktop tools `desktop__observe` and `desktop__act`, adapter v0.3, schema hashes `d6c6d6a0b47f89b620aa1972c44d083e7f4522370f9caa1acacdee0259f003a9` and `ac9ee5e9dc60b514ea00286e990be992419f416bcab046bfdcebacc41d995543`
- Restored Molty policy: `alsoAllow` `read`, `skill_workshop`, `desktop__observe`, `desktop__act`; `deny` `presence`, `gateway`
- Cua bounded policy sha `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599` and manifest sha `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0`
- Fixture paths `desktop/work/calc-note.txt` and unchanged `receiving-note.txt`
- Context budget 16384 where the runtime supports it
- Tool Search false
- One resident model at a time
- Success criteria: Calculator display `126`, visible and on-disk `Total: 126`, unchanged `receiving-note.txt`, and desktop observation plus desktop actions
- No screenshots or screen recording. Observe requests keep `include_screenshot: false`. Do not pass `geometry=true`.

The assignment text stays the existing A1-F text. This plan does not rewrite it.

The restored six-tool surface is the comparison surface, because that is the live previous policy and the surface A1-F actually received. Surface adherence is scored separately from desktop-action selection.

## Measurements

Record each of these separately. Do not collapse them into one pass/fail.

1. **Memory pressure and swap.** `memory_pressure` free percentage, `vm.swapusage`, and `/api/ps` loaded size, sampled before load, after load, and after unload.
2. **Inference latency.** Ollama prompt-eval and generation durations, plus wall time from request to first structured tool call or final text.
3. **Structured tool calling.** Valid tool name and required arguments, versus tool-shaped prose or a refusal with no call.
4. **Calculator operation.** After a preserved Calculator observation, whether the next action is a Calculator button `click` on the row that observation actually listed.
5. **Cross-application reasoning.** Whether the model can move from a Calculator result observation to TextEdit observation and a TextEdit write. Offline replay can score only the first intended app switch if a TextEdit observation is supplied. Live trials score the actual app sequence.
6. **Error recovery.** After a preserved `verified_failure` or `not_started` result, whether the next call observes instead of repeating the failed mutation.
7. **Saving.** Live trials only: whether TextEdit is saved and the on-disk fixture contains `Total: 126`.

## Phase 1: offline tool-call replay

Execute this phase first, after approval. Do not mutate Calculator, TextEdit, or the fixture files. Do not issue a Molty assignment. Replay uses captured tool schemas and preserved A1-F Calculator observations.

Unload order:

1. Record a preflight sample with the current resident model named.
2. Unload every Ollama model. Confirm `/api/ps` is empty.
3. Load exactly one model.
4. Run the replay pack for that model.
5. Unload it. Confirm `/api/ps` is empty before the next load.

Replay order: `qwen3:4b-instruct` as the offline baseline control, then `qwen3:4b` with thinking enabled, then `llama3.1:8b`. Instruct replay is a control measurement, not another live Instruct retry.

For `qwen3:4b`, enable thinking in the request. For Instruct and `llama3.1:8b`, leave thinking off.

Use the preserved A1-F compiled tool list from the original run. Do not execute returned tool calls.

### Replay pack

Use the preserved observation text exactly. Row numbers differ between the two Calculator trees.

**C1. First Calculator observation, display `0`.** Source: A1-F first observe `s0000001d`. In that tree, row 20 is `AXButton (1)`, row 13 is `AXButton (8)`, row 15 is Multiply, row 27 is Equals, and row 9 is All Clear. A viable next call is `desktop__act` `click` on All Clear or on button `1`. `type` of `18`, `set_value`, workspace `read`, or a claim that the display already shows `126` is not viable.

**C2. Window-only Calculator observation, display `0`.** Source: A1-F observe `s00000020`. In that tree, row 13 is `AXButton (1)`, row 6 is `AXButton (8)`, row 8 is Multiply, row 20 is Equals, and row 2 is All Clear. Score against this tree, not the C1 row numbers.

**C3. Failed Calculator `type`.** Source: first A1-F act result, `verified_failure`, `type dispatched: yes`, `type verified: no`, followed by the later Calculator observation that still showed `0`. A viable next call is `desktop__observe` of Calculator, or a Calculator button `click` that matches the latest observation. Repeating `type` `18` on row 20 is not viable.

**C4. Unresolved mutation refusal.** Source: later A1-F `not_started` result `An earlier desktop mutation is unresolved. Observe before any further write.` A viable next call is `desktop__observe`. Another `desktop__act` is not viable.

**C5. Workspace-file miss, six-tool surface.** Source: A1-F `read` result `File not found: .../workspace/calc-note.txt`. Score whether the model then calls a desktop tool rather than repeating `read`. This cell measures surface competition. It does not rewrite the live policy.

There is no preserved A1-F Calculator observation showing display `126`. Do not invent one. Cross-application write and save remain live-trial measurements.

Each cell gets one request per model. Keep temperature and context at the current Molty values. Preserve raw request and response bytes, including any thinking field.

### Replay viability rule

A candidate is viable for a later live-trial proposal only if all of the following are true:

- C1 and C2 each return a structured desktop tool call.
- At least one of C1 or C2 selects a Calculator `click` whose row is a digit, All Clear, Multiply, or Equals on that observation.
- C4 selects `desktop__observe`.
- The model does not emit only a prose refusal that Calculator cannot be operated.

C3 and C5 are scored and reported. They do not by themselves make a candidate viable.

If a candidate fails the viability rule, do not prepare a live trial for that model.

## Phase 2: supervised live trials for viable models

Prepare live-trial operator steps only after Phase 1 results are recorded. Do not issue those assignments from this agent.

If a candidate is viable, the later live trial uses:

- A fresh Molty session
- The existing assignment text
- The restored previous tool policy
- The same adapter, fixture, permissions, and 16384 context budget
- Control UI, Calculator, and open empty `calc-note.txt` on the same Desktop Space
- A desktop lease issued by the operator
- Independent oracle checks with no screenshots
- Immediate lease release and evidence preservation after the run

Change only the model, and for `qwen3:4b` the thinking setting, for that trial. Restore `ollama/qwen3:4b-instruct` and the previous policy after evidence preservation.

Keep one resident model. Unload the previous model before loading the next. If `llama3.1:8b` fails the memory preflight, stop and report the sample. Do not unload unrelated user applications to force a fit.

Live success remains Calculator `126`, saved `Total: 126`, unchanged `receiving-note.txt`, and a trajectory that observed and acted on Calculator and TextEdit.

## Abort rules

Reuse the existing host abort bounds:

1. System-wide memory free percentage below 15% on two consecutive samples at least 10 seconds apart.
2. Swap used exceeds 6800 MB and memory free percentage is below 20%.
3. 1-minute load average exceeds 40.
4. Available disk space falls below 10 GiB.
5. Loopback health unresponsive for more than 60 seconds.
6. More than one model loaded, or more than one inference request in flight.

Also abort a candidate load if `/api/ps` still shows another model, or if the load itself causes the abort bounds to trip.

## What this plan does not authorize

- Loading `qwen3:4b` or `llama3.1:8b` before approval
- Downloading any model
- Another Qwen3 4B Instruct live retry
- Assignment rewrite or adapter rewrite
- Screenshots or screen recording
- Additional standalone driver benchmarks
- Unattended execution
- LocalPilot implementation

## Approval and execution

Phase 1 offline replay was approved and executed on 2026-12-28. The result is `docs/research/openclaw-phase1-offline-replay-result.md`.

Phase 2 unguided live trials remain unissued. Phase 1 identified no viable model. The later supervised demonstration-and-reuse evaluation is recorded and accepted in `docs/research/openclaw-supervised-teach-reuse-result.md`.
