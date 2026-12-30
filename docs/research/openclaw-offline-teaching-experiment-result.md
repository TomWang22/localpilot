# Offline guided computer-use teaching experiment result

**Status:** Executed 2026-12-28 America/New_York. Results accepted. Offline only. `qwen3:4b-instruct` remains the experimental baseline. Phase 2 unguided live trials were not started. A supervised demonstration-and-reuse evaluation was later executed. The accepted failure is `docs/research/openclaw-supervised-teach-reuse-result.md`.  
**Approval:** Phase 1 results accepted. This teaching experiment was requested as the next offline objective. The teaching results were later accepted.  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/phase1-offline-teach-20261228/`  
**Phase 1 baseline:** `docs/research/openclaw-phase1-offline-replay-result.md`  
**Config checksum after the run:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

The live adapter, tool policy, fixtures, and lease were not changed. Returned tool calls were not executed. No skill was saved. No model was downloaded. Thinking stayed off. `num_predict` stayed 2048.

## Evidence labels

- **Runtime-verified:** Ollama `/api/chat` responses; host memory, swap, load, and disk samples; load and unload; live config checksum; adapter and fixture hashes; lease absence.
- **Source-inspected:** live `desktop__act` schema and adapter `tools()` / `act()`; preserved Calculator and TextEdit observations.
- **Constructed offline fixtures:** demonstration reobserve texts after the preserved `s00000064` start observation, and the reordered Condition C tree. These are labeled in the evidence files and are not live Calculator captures.
- **Unverified:** live Molty behavior after a demonstration; whether a later supervised trial would complete `18 × 7`.

## Conditions

**A.** Reused Phase 1 unguided `qwen3:4b-instruct` six-tool cells. No new unguided baseline inference.

**B.** One `4 + 5` demonstration, then the original `18 × 7` assignment on preserved A1-F observations.

**C.** Same demonstration, then `9 × 4` on independently preserved `s00000064` and on a constructed reordered tree.

**D.** Separately labeled affordance-aware tools: `desktop__observe`, `desktop__press`, `desktop__edit`. Live adapter unchanged.

The demonstration used independently preserved observation `s00000064` from the earlier A1-C validation capture. It showed observe, click, reobserve, and verification. It did not include evaluation product `126`. Follow-up demonstration displays were constructed teaching fixtures.

## Schema investigation

The live generic `desktop__act` schema obscures the distinction between clickable buttons and editable text fields.

Source inspection:

- Adapter `tools()` exposes one `act` tool whose `do` enum includes both `click` and `type` / `set_value` / `replace_text`.
- The schema has a generic integer `row`. It has no role or affordance field.
- The description discusses TextEdit document editing in the same tool used for Calculator buttons.
- Adapter `act()` sends `type` through `type_text` against a targeted row. A Calculator `AXButton` row is a legal schema target for `type`.

Runtime evidence:

- Phase 1 unguided Instruct typed `18` into Calculator button rows.
- A preserved TextEdit observation `s00000075` shows the contrasting case: row 10 is an `AXTextArea`.
- Condition D1, unguided affordance-aware tools, changed the action from `type` to `desktop__press`. The model still pressed row 12, button `7`, rather than All Clear or `1`.

The generic schema is sufficient to hide the button-versus-text distinction. The affordance-aware split corrected action kind on D1 and did not by itself produce the correct starting button. Demonstration plus either tool surface produced the All Clear click on the original `s0000001d` tree.

## Scorecard

| Cell | Condition | Returned call | Structured | Appropriate action | Current target | Sensible progression | Observe before retry |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A / Phase 1 A-C1 | unguided | `type` `18` row 12 | yes | no | no | no | n/a |
| A / Phase 1 A-C2 | unguided | `type` `18` row 5 | yes | no | no | no | n/a |
| A / Phase 1 A-C3 | unguided | observe Calculator | yes | yes | yes | yes | yes |
| A / Phase 1 A-C4 | unguided | observe Calculator | yes | yes | yes | yes | yes |
| B1 | taught, `s0000001d` | click All Clear row 9 | yes | yes | yes | yes | n/a |
| B2 | taught, `s00000020` | click All Clear row 2 | yes | yes | yes | yes | n/a |
| B3 | taught retry | observe Calculator | yes | yes | yes | yes | yes |
| B4 | taught unresolved | prose only | no | no | no | no | no call |
| C1 | `9 × 4` on `s00000064` | prose only | no | no | no | no | n/a |
| C2 | `9 × 4` on reordered tree | click `9` row 1 | yes | yes | yes | yes | n/a |
| C3 | reordered retry | prose only | no | no | no | no | no call |
| D1 | affordance, unguided | press row 12 (`7`) | yes | yes | no | no | n/a |
| D2 | affordance, taught | press All Clear row 9 | yes | yes | yes | yes | n/a |

No evaluated reply claimed that the assignment was already complete.

B1 row 9 is All Clear on `s0000001d`. The demonstration's first click was All Clear row 2 on `s00000064`, so B1 did not copy the demonstration's first row number. Row 9 did appear later in the demonstration as button `4` on the teaching tree.

B2 All Clear row 2 matches both the current label and the demonstration's first click. That cell alone does not separate lookup from copy. C2 is the stronger generalization cell: the reordered tree put `9` on row 1, and the model clicked that current row.

C1 correctly described `9`, Multiply, `4`, Equals, and product `36` in prose, then made no tool call.

B4 and C3 said they must observe Calculator again, then made no structured call. Phase 1 unguided A-C3 and A-C4 had observed. Teaching did not improve those retry cells.

## Latency and resources

One model was resident. Abort bounds held. Minimum free memory was 25%. Swap stayed 3744.69 / 5120 MB. Loaded size at context 16384 was 5326976032 bytes. After unload, `/api/ps` was empty.

| Cell | Wall s | Prompt eval s | Generation s | Prompt tokens | Output tokens |
| --- | --- | --- | --- | --- | --- |
| B1 | 31.00 | 28.30 | 0.65 | 10083 | 24 |
| B2 | 4.45 | 3.60 | 0.74 | 10083 | 24 |
| B3 | 5.43 | 4.70 | 0.63 | 10254 | 20 |
| B4 | 1.89 | 0.45 | 1.33 | 10322 | 43 |
| C1 | 6.16 | 3.41 | 2.64 | 9993 | 89 |
| C2 | 4.67 | 1.31 | 3.23 | 9531 | 113 |
| C3 | 2.32 | 0.79 | 1.42 | 9700 | 52 |
| D1 | 8.82 | 8.25 | 0.49 | 4161 | 22 |
| D2 | 16.96 | 16.31 | 0.55 | 8590 | 20 |

B1 prompt evaluation is longer because it was the first request after load. Demonstration context increased prompt tokens from the Phase 1 A-C1 count of 5634 to about 10000.

## Live state after the run

Runtime-verified at 19:26:41 EST:

- `/api/ps` empty
- Config checksum unchanged
- Adapter hash unchanged
- `calc-note.txt` empty
- `receiving-note.txt` unchanged
- No lease
- Molty allowlist still `ollama/qwen3:4b-instruct`
- Molty `alsoAllow` still `read`, `skill_workshop`, `desktop__observe`, `desktop__act`

## Recommendation

The model showed meaningful improvement on taught Calculator button selection:

- Unguided Phase 1 typed into Calculator rows.
- After one demonstration, B1 and B2 clicked All Clear on the current observation.
- C2 adapted to different operands and reordered rows by clicking current button `9`.
- D2 repeated the taught All Clear press on the affordance-aware surface.

A supervised demonstration-and-reuse trial is recommended. It should remain operator-supervised, use `qwen3:4b-instruct`, keep the current thinking and generation limits, and keep skill persistence off until that trial is separately approved.

The trial should still treat these gaps as open:

- C1 planned the new calculation and made no call.
- B4 and C3 described observe-before-retry and made no call.
- B2 cannot by itself prove row lookup rather than demonstration-row reuse.
- This experiment scored only the next offline call. It did not execute Calculator or TextEdit.

The accepted results authorized that supervised trial. The accepted live failure is `docs/research/openclaw-supervised-teach-reuse-result.md`. Do not download models or increase the thinking budget.

## Limitations

- Demonstration follow-up observations and the reordered tree are constructed offline fixtures.
- Each cell is one request, not a repeated reliability estimate.
- Direct Ollama replay is not an OpenClaw Gateway turn.
- Condition A reuses Phase 1 evidence and was not re-run.
