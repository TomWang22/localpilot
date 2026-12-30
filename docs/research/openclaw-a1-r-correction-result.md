# OpenClaw A1-R correction result

**Status:** Applied 2026-12-28 America/New_York after approval of the A1-R correction proposal with refinements. Adapter validation on disposable fixtures passed. A1-C is prepared and has not been issued.  
**Parent records:** `docs/research/openclaw-a1-r-result.md`, `docs/research/openclaw-a1-r-correction-proposal.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-c-correction-20261228/`  
**A1-R failure archive:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-r-20261228-logs/`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Model:** `ollama/qwen3:4b-instruct`, text only, 16384 context. Tool Search remains false.

This record covers OpenClaw only. It does not implement LocalPilot. No Molty assignment was issued. Desktop scope, Cua Driver version, WhatsApp routing, and the TextEdit/Calculator allowlist were left unchanged.

## Evidence labels

- **Runtime-verified:** disposable-fixture adapter calls, Gateway `tools.invoke` of `desktop__observe`, live fixture and Calculator reads, hashes, lease status, daemon status, and WhatsApp channel booleans.
- **Source-inspected:** updated `AGENTS.md`, `desktop_adapter.py`, installed OpenClaw checkpoint compaction in `request-budget-DR7TEg7v.mjs`, and the preserved A1-R transcript.
- **Estimated:** token pressure from `estimateStringTokenPressure` and the 1.2 tool margin.
- **Unverified:** the compiled system prompt and tool schemas of a fresh A1-C session, and the live admission estimate for that session. No Molty turn was run.

## Preserved failure evidence

The A1-R archive `SHA256SUMS` still matched after this correction. The later-inspection hashes also matched. The incorrect A1-R compaction summary remains in that archive. A copy of the compaction entry is at `a1-r-compaction-summary.json`.

The restored receiving-note fixture remains hash `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da`.

## AGENTS.md Limits correction

Only the Limits section of the explore workspace `AGENTS.md` was changed. The original file was backed up as `AGENTS.md.orig`, hash `792de76d163228f0fd8fbaab01da65fc90f63ad79173cb32ba9ecedb6c8929f6`. The updated file hash is `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e`.

Exact diff:

```diff
--- AGENTS.md.orig
+++ workspace/AGENTS.md
@@ -11,7 +11,9 @@
 
 ## Limits
 
-- Workspace files only. No shell, desktop, browser, email send, or unsolicited messages.
+- Native filesystem tools may read only workspace files.
+- desktop__observe and desktop__act are allowed only when the current assignment requires them, only for applications in the approved desktop scope, and only while a desktop lease is active.
+- No shell, browser, email send, or unsolicited messages.
 - Reply on the current conversation. On WhatsApp, keep it short.
```

Work, Skills, the current-conversation reply line, and the WhatsApp short-reply line were left unchanged.

## Adapter correction

The original adapter was backed up as `desktop_adapter.py.orig`, hash `5df0797dcbff03ca48c0759d63ffc53778e86cacf584d3684d5c8367dee0e702`. The updated adapter hash is `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325`. Adapter version is `0.2`.

The MCP `toolFilter` still includes only `observe` and `act`. `replace_text` is a new `do` value on `desktop__act`.

Runtime-verified adapter `tools/list` descriptions now state:

- Row numbers identify accessibility elements in the latest observation, not document lines.
- A TextEdit document is usually one text area.
- A filtered observation is not necessarily the complete document.
- `set_value` replaces the entire value of the target element and is refused for a nonempty TextEdit document.
- `type` inserts into or replaces the current selection.
- `replace_text` needs `row`, `find`, and `text`, and succeeds only when the resulting document matches the expected targeted replacement.
- A successful dispatch is not proof that the document changed or was saved.

Mutations require a current observation identifier and an actionable row from that observation. `replace_text` also requires TextEdit, a text-area row, complete untruncated document text, exactly one match, a recheck of the current document immediately before mutation, and verification that the complete resulting document equals the expected replacement. The adapter uses `cmd+up`, arrow selection, and `type_text`. It does not fall back to whole-document `set_value`. An unverified write tells the caller not to retry until the document has been observed again.

Ordinary `set_value` against any nonempty TextEdit document is refused, including single-line content. The model cannot authorize whole-document replacement by asserting that it was requested. No trusted operator mechanism for whole-document replacement was added. Empty TextEdit `set_value` remains available. Whole-value replacement on other controls was not given a new TextEdit-style refusal.

After observations, edits, and failed searches, the adapter returns the current document text within the 6000-character output limit and marks truncation explicitly. Results distinguish action dispatched, action verified, document modified, document saved, and assignment completed. The adapter never reports assignment completed. When the document is not edited, saved state remains `unknown from the visible state alone`.

A TextEdit `cmd+s` with no row now targets the observed text area. An earlier untargeted save could dispatch and leave the document unsaved.

## Disposable-fixture validation

Validation was run directly through the adapter against disposable files in `desktop/work/`. It was not a Molty assignment. Results are in `validation/summary.json`, `validation/rerun.log`, and `validation/retest-empty-and-save.json`.

Runtime-verified:

| Check | Result |
| --- | --- |
| Unleased observe | Refused. |
| Observe and find | Returned the complete document text. Find is labeled as not the complete document state. |
| Missing find | Reported absence and returned the complete document. |
| Nonempty `set_value` | Refused. Visible document unchanged. |
| Single-line `set_value` | Refused. Visible document unchanged. |
| `replace_text` `TOKEN-HOLD` to `TOKEN-OK` | Dispatched and verified. Visible text changed. Disk still held the old text. |
| Missing original text | Refused. No write dispatched. Complete document returned. |
| Ambiguous `TOKEN` | Refused. Two matches. Visible document unchanged. |
| Stale row 99 | Refused. |
| Safari observe | Refused. Approved apps remain Calculator and TextEdit. |
| Calculator `replace_text` | Refused. |
| Empty-document `set_value` | Dispatched and verified as `FILLED`. Disk stayed empty until save. |
| Targeted `cmd+s` | Visible and disk contents both became `TOKEN-SAVE`. |

The first empty `set_value` was refused because an empty TextEdit text area omitted `AXValue`. The adapter now treats a missing untruncated text-area value as empty text. The later empty `set_value` succeeded.

The first untargeted `cmd+s` could dispatch without saving. After the adapter began targeting the observed text area, the save retest left disk and visible text both `TOKEN-SAVE3`.

## Unexpected disposable mutations

During an early disposable probe, `replace-probe.txt` was found on disk and on screen as `and we tenPROBE NOTE...`. Those copies are preserved under `unexpected-probe-mutation/`. Later observe-only checks did not reproduce that mutation. The cause is unverified. The receiving-note disk file stayed original.

## Compaction summary

Global compaction behavior was not changed. Config still sets `keepRecentTokens` to 4000 and `memoryFlush.enabled` to false.

The preserved A1-R summary is factually wrong. It recorded Status, Reviewer, Total, and `cmd+s` under Decisions, while Pending asks, In progress, Next, and Done were None. It also said the final document content was unverified, and it named `/Users/tom/localpilot-upstream/openclaw-explore/workspace/receiving-note.txt`, which is not the open work file.

Source inspection of `validateCheckpoint` shows that a checkpoint is accepted when the required headings are present, cited message references exist in the message index, and the summary stays within the token budget. The validator does not compare Decisions, Done, or Exact identifiers with tool results. The A1-R checkpoint cited `[m:1 User]`, used every required heading, and was short enough to pass. Compaction usage was 13300 input tokens and 270 output tokens, which matches the earlier session-token gap.

Later remedy, not applied now:

- Keep treating a compaction summary as unverified context.
- Require a fresh document observation after compaction before any further write.
- Later, add a validator that rejects Done or Decisions claims contradicted by tool results, or keep those claims in Unverified unless a tool result supports them.

## Provider-visible surface and context pressure

Runtime-verified after Gateway restart, PID 38597, ready at 10:55:09 EST:

- Unleased `tools.invoke` of `desktop__observe` reached the adapter and refused because the desktop was not leased.
- A short leased Gateway observe of the restored receiving note returned the corrected adapter format, including observation `s00000070`, the full original document, and `Status: HOLD`.
- Direct adapter `tools/list` returned the corrected observe and act descriptions, the `replace_text` enum, and the updated instructions.

Session preview on the completed A1-R session still omitted desktop tools. That preview gap was already recorded during desktop activation. The compiled prompt of a fresh A1-C session remains unverified until the human operator issues that assignment.

Estimated token pressure:

| Surface | Old | New |
| --- | --- | --- |
| Both desktop tool schemas, with 1.2 margin | 486 | 693 |
| Adapter instructions | 69 | 155 |
| `AGENTS.md` | 280 | 335 |

A1-R's first actual prompt was 5603 tokens, and its peak was 12785 against a 12288 prompt budget and 16384 context. The corrected schemas, instructions, and `AGENTS.md` add a few hundred estimated tokens. A receiving-note observe is about 497 estimated tokens. That estimate is not a live A1-C admission measurement. Compaction remains possible if a run is as long as A1-R.

## Unchanged boundaries

Runtime-verified after validation:

- Config checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.
- Model `ollama/qwen3:4b-instruct`, `contextTokens` and `num_ctx` 16384, Tool Search false.
- Cua Driver 0.37.0, bounded daemon PID 20243.
- Policy hash `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599`.
- Manifest hash `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0`.
- Allowlist remains TextEdit and Calculator. `apps.json` and `manifest.yaml` were not changed.
- WhatsApp remains enabled, configured, linked, running, and connected.
- Daily memory remains `42f40f4ad3800337f0c4b2dd3e54fce46bb37f769bf1f09042eb619b9b12dfc4`.
- `desktopctl.sh` remains `e27f824df870cc93dc025695c340ed97fe40d9aba85034679aeaba267399e17d`.
- No desktop lease is issued.

## Restoration

After adapter validation, `work/receiving-note.txt` was restored and reopened. Runtime-verified at 10:58 EST:

- Disk hash `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da`.
- The open TextEdit document is `receiving-note.txt`, `modified` false, with Quantity 24, Unit price 7, Status HOLD, and a blank Reviewer.
- Calculator display is `0`.
- No desktop lease is issued.

Disposable work files remain on disk. They are not the assignment fixture.

## Next step

A1-C is prepared in `docs/research/openclaw-a1-c-preflight.md`. The human operator issues that assignment. This correction did not issue A1-C.
