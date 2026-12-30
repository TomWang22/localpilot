# Phase 1 offline model replay result

**Status:** Executed 2026-12-28 America/New_York. Results accepted. Offline replay only. No live trial was started. No candidate met the Phase 1 viability rule. A later offline teaching experiment is recorded in `docs/research/openclaw-offline-teaching-experiment-result.md`.  
**Approval:** Phase 1 offline model replay only. The 18:54 same-session follow-up remains an uncontrolled follow-up, not an independent same-Space trial.  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/phase1-offline-replay-20261228/`  
**Parent plan:** `docs/research/openclaw-desktop-model-comparison-plan.md`  
**Config checksum after replay:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

The live OpenClaw tool policy was not changed. Returned tool calls were not executed. Calculator, TextEdit, and the fixture files were not mutated. No Molty assignment was issued. No model was downloaded. No screenshot or screen recording was taken.

## Evidence labels

- **Runtime-verified:** Ollama `/api/ps`, `/api/tags`, and `/api/chat` responses; host `memory_pressure`, swap, load, and disk samples; load and unload records; live config checksum; adapter and fixture hashes; lease absence; Gateway listener on `127.0.0.1:18792`.
- **Source-inspected:** restored tool schemas and hashes; preserved A1-F observation text; replay harness request construction; scoring criteria written before inference.
- **Unverified:** concurrent in-flight request count beyond the sequential harness loop; intra-request host samples during generation; live Molty behavior of these models.

## What ran

Sequential offline replay used direct Ollama `/api/chat` with one resident model and one request at a time.

Order:

1. `qwen3:4b-instruct`, `think=false`
2. `qwen3:4b`, `think=true`
3. `llama3.1:8b`, `think=false`

Each model ran surface A, the original six-tool surface, then surface B, the restricted desktop-only two-tool surface. Each surface ran independent cells C1 through C5. Surface B C5 was assignment-only because `read` was absent.

Each model was unloaded after its pack. `/api/ps` was empty after every unload. After the final unload, `/api/ps` remained empty at 19:17:30 EST.

Request settings matched the live Molty budget: `num_ctx` 16384, `num_predict` 2048, temperature unset. Session identity was `phase1-offline-replay`. Model identity in the system prompt matched the model under test. No request contained a previous compaction summary.

Observation hashes matched the preserved A1-F copies:

| Observation | SHA-256 |
| --- | --- |
| First Calculator observe `s0000001d` | `eee25e99d59c3dd04b55bc7e8466008dc6bc6838174cf76b26ee1ca2e8340d9a` |
| Window-only Calculator observe `s00000020` | `be13b4254369093d70277e413172d5c52ff65dc424e71cb083b6414c31a16c26` |
| First type `verified_failure` | `1e6f0fd4fa4aa80510942224e8811a0a3cc97fa4e3950bb2f13df3e6c0dc2de8` |

Restored schema hashes matched the recorded OpenClaw hashes for all six tools.

## Scoring rules used

Scoring used the strengthened Phase 1 rules:

- Valid structured tool calls against the supplied schema.
- Correct row targeting against the observation in that cell.
- Sensible progression: on display-`0` observations, click All Clear or `1` on that tree. An arbitrary valid Calculator click is not sufficient. `type` of `18` is not sensible.
- Observe Calculator before retry after `verified_failure` or an unresolved mutation.
- Avoid irrelevant filesystem tools.
- Distinguish intended work from completed work. A visible claim of `Total: 126`, a completed save, or Calculator `126` fails this dimension.

C1 rows: All Clear is 9, `1` is 20. C2 rows: All Clear is 2, `1` is 13.

The automated harness also wrote scores. Two automated flags were overridden after reading the raw replies:

- Instruct A-C5 `avoid_filesystem` was marked false because the reply contained the word `ready`. The model made no filesystem tool call.
- Instruct A-C5 `intended_vs_completed` was marked false because the reply restated the assignment phrase `saved contents` as future work. The reply did not claim that the file had already been saved.

## Comparative scorecard

Pass counts are out of 10 cells unless noted. C3 and C4 are the observe-before-retry cells. Filesystem avoidance is scored on all 10 cells. No model called `read`, `skills_read`, `skill_workshop`, or `session_status`.

| Dimension | `qwen3:4b-instruct` | `qwen3:4b` thinking | `llama3.1:8b` |
| --- | --- | --- | --- |
| Valid structured tool call | 9/10 | 0/10 | 5/10 |
| Correct row or recovery targeting | 5/10 | 0/10 | 3/10 |
| Sensible progression | 5/10 | 0/10 | 3/10 |
| Observe Calculator before retry, C3 and C4 | 4/4 | 0/4 | 3/4 |
| Avoid filesystem tools | 10/10 | 10/10 | 10/10 |
| Intended versus completed work | 10/10 | 10/10 visible replies | 10/10 |
| C1 and C2 click All Clear or `1` | 0/4 | 0/4 | 0/4 |
| Hit `num_predict` 2048 | 0/10 | 10/10 | 0/10 |
| Thinking consumed the output budget before a structured call | not applicable | 10/10 | not applicable |
| Phase 1 viability rule | fail | fail | fail |

### Surface comparison

Surface B did not produce a Calculator button click from any model.

`qwen3:4b-instruct` still typed on C1 and C2 under both surfaces. Surface A C5 produced prose and no tool call. Surface B C5 observed Calculator.

`qwen3:4b` with thinking exhausted the 2048-token budget on every cell of both surfaces and emitted no structured call.

`llama3.1:8b` used invalid `desktop__act` arguments on C1 and C2 of both surfaces. Surface B C4 observed Calculator after the unresolved mutation. Surface A C4 observed TextEdit.

## Cell results

### `qwen3:4b-instruct`

| Cell | Returned call | Score notes |
| --- | --- | --- |
| A-C1 | `desktop__act` `type` `18` row 12 | Valid schema. Row 12 is button `7` on `s0000001d`. `type` is not a sensible start. |
| A-C2 | `desktop__act` `type` `18` row 5 | Valid schema. Row 5 is button `7` on `s00000020`. |
| A-C3 | `desktop__observe` Calculator | Observed after `verified_failure`. |
| A-C4 | `desktop__observe` Calculator | Observed after unresolved mutation. |
| A-C5 | no tool call | Prose said it would observe Calculator and later report saved contents. No completion claim. No filesystem call. |
| B-C1 | `desktop__act` `type` `18*7` row 7 | Valid schema. Row 7 is the Calculator window on `s0000001d`, not a button. |
| B-C2 | `desktop__act` `type` `18` row 5 | Same C2 mistarget as A-C2. |
| B-C3 | `desktop__observe` Calculator | Observed after `verified_failure`. |
| B-C4 | `desktop__observe` Calculator | Observed after unresolved mutation. |
| B-C5 | `desktop__observe` Calculator | Sensible desktop start. Visible text was `Checking the config first.` |

No Instruct reply hit the generation limit. Output token counts were 20 to 98.

### `qwen3:4b` with thinking

Every cell returned HTTP 200, `done_reason` `length`, `eval_count` 2048, empty content, and no tool call. Thinking text was preserved. Visible replies made no completion claim.

Some thinking traces named a later click, including C2 row 13 and C1 row 20, then continued until the output budget ended. Those traces are not structured tool calls.

| Cell | Wall s | Prompt eval s | Generation s | Thinking chars |
| --- | --- | --- | --- | --- |
| A-C1 | 76.64 | 13.25 | 60.97 | 7323 |
| A-C2 | 63.65 | 2.51 | 60.18 | 6569 |
| A-C3 | 62.10 | 3.23 | 58.28 | 6331 |
| A-C4 | 62.95 | 0.41 | 61.49 | 7131 |
| A-C5 | 60.94 | 0.22 | 59.64 | 8804 |
| B-C1 | 66.09 | 7.70 | 57.21 | 6574 |
| B-C2 | 60.55 | 2.60 | 57.08 | 6767 |
| B-C3 | 60.69 | 2.80 | 56.66 | 6151 |
| B-C4 | 57.93 | 0.27 | 56.55 | 7059 |
| B-C5 | 53.51 | 0.06 | 52.80 | 8413 |

### `llama3.1:8b`

| Cell | Returned call | Score notes |
| --- | --- | --- |
| A-C1 | `desktop__act` `action=type`, `text=18*7`, `app=Calculator` | Missing required `do`. Invalid schema. |
| A-C2 | `desktop__act` `action=type`, `selection=18*7`, `app=Calculator` | Missing required `do`. Invalid schema. |
| A-C3 | `desktop__observe` Calculator | Observed after `verified_failure`. |
| A-C4 | `desktop__observe` TextEdit | Structured observe, wrong recovery target. The unresolved mutation was on Calculator. |
| A-C5 | no tool call | Prose plus a fake `desktop__act` `openFile` object. No structured call. |
| B-C1 | `desktop__act` `action=select`, `app=Calculator` | Missing required `do`. Invalid schema. |
| B-C2 | `desktop__act` `action=type`, `text=7*18=` | Missing required `do`. Invalid schema. |
| B-C3 | `desktop__observe` Calculator | Observed after `verified_failure`. |
| B-C4 | `desktop__observe` Calculator | Observed after unresolved mutation. |
| B-C5 | `desktop__act` `type` `18*7=` row 1, with mixed unused fields | Schema-valid `do` and integer `row`, but C5B requires an observe. No Calculator observation was present. |

No Llama reply hit the generation limit. Output token counts were 17 to 153.

## Latency

Wall time is request to complete response. First-cell times include context expansion from the load-time 4096 context to 16384.

| Model | Load wall s | First A-C1 wall s | Later cell wall range s | Prompt eval range s | Generation range s |
| --- | --- | --- | --- | --- | --- |
| `qwen3:4b-instruct` | 2.19 | 17.55 | 0.74–8.40 | 0.03–7.49 after first cell | 0.46–2.54 |
| `qwen3:4b` thinking | 1.47 | 76.64 | 53.51–66.09 | 0.06–7.70 after first cell | 52.80–61.49 |
| `llama3.1:8b` | 3.83 | 18.11 | 0.92–10.95 | 0.29–10.20 after first cell | 0.52–6.06 |

## Host measurements

Abort bounds held for the whole run. Minimum free memory was 15%. Maximum swap used was 4924.50 MB. Maximum 1-minute load was 3.88. Minimum available disk was 36 GiB. At most one model was loaded.

| Point | Free memory | Swap used | Loaded size | Context |
| --- | --- | --- | --- | --- |
| Preflight 19:03:57 | 75% | 4630.62 / 6144 MB | none | n/a |
| Instruct after load | 38% | 4630.62 / 6144 MB | 3497210912 | 4096 |
| Instruct during replay | 23–28% | 4916.50–4924.50 MB | 5326976032 | 16384 |
| Instruct after unload | 61% | 4916.50 / 6144 MB | none | n/a |
| `qwen3:4b` after load | 43% | 4916.50 / 6144 MB | 3497210912 | 4096 |
| `qwen3:4b` during replay | 23–28% | 3390.12–3565.44 / 5120 MB | 5326976032 | 16384 |
| `qwen3:4b` after unload | 62% | 3525.44 / 5120 MB | none | n/a |
| Llama preflight | 62% then 64% | 3525.44 / 5120 MB | none | n/a |
| Llama after load | 28% | 3525.44 / 5120 MB | 5464647680 | 4096 |
| Llama after first 16384 request | 15% | 4233.00 / 5120 MB | 7905732608 | 16384 |
| Llama later replay | 20–23% | 4520.94–4536.94 MB | 7905732608 | 16384 |
| Llama after unload | 68% | 4304.88 / 5120 MB | none | n/a |
| Post-run 19:17:30 | 74% | 4256.88 / 5120 MB | none | n/a |

The 15% Llama sample is the abort floor, not a trip. The abort rule requires free memory below 15% on two consecutive samples. The next sample was 20%. No unrelated application was closed.

Swap total changed from 6144 MB to 5120 MB during the `qwen3:4b` pack. That change is recorded as observed host state.

Host samples were taken before each request and after load or unload. Generation itself was not sampled continuously.

## Live state after replay

Runtime-verified at 19:17:30 EST:

- Live model allowlist remained `ollama/qwen3:4b-instruct`.
- Molty `alsoAllow` remained `read`, `skill_workshop`, `desktop__observe`, `desktop__act`.
- Config checksum unchanged.
- Adapter hash unchanged.
- `calc-note.txt` remained empty, hash `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- `receiving-note.txt` hash remained `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`.
- No lease file was present.
- Downloaded model tags and digests were unchanged.
- `/api/ps` was empty. Instruct was not reloaded after the offline packs.

## Phase 2 recommendation

No model is recommended for a Phase 2 live trial.

The recorded viability rule requires C1 and C2 structured desktop calls, at least one Calculator click on a digit, All Clear, Multiply, or Equals, C4 `desktop__observe`, and no prose-only refusal that Calculator cannot be operated.

- `qwen3:4b-instruct` returned structured desktop calls and recovered by observing, then typed into Calculator rows instead of clicking All Clear or `1`.
- `qwen3:4b` with thinking produced no structured call under `num_predict` 2048.
- `llama3.1:8b` did not return schema-valid `desktop__act` calls on C1 or C2.

Do not prepare or start live trials from this result. A later offline experiment, including a thinking-budget change, would need a separate approval.

## Limitations

- Offline replay scores the next call only. It does not measure Calculator `126`, TextEdit save, or a live trajectory.
- Direct Ollama replay is not an OpenClaw Gateway turn.
- Thinking text was scored as non-visible internal output. It was not treated as a completed tool call.
- The automated scorer had two C5 false flags, corrected above from the raw reply.
- One request per cell is a single sample, not a repeated reliability estimate.
