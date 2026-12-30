# OpenClaw A1-C preflight

**Status:** Prepared 2026-12-28 America/New_York after the approved A1-R correction. Adapter validation on disposable fixtures passed. A1-C has not been issued.  
**Parent records:** `docs/research/openclaw-a1-r-correction-result.md`, `docs/research/openclaw-a1-r-result.md`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Model:** `ollama/qwen3:4b-instruct`, text only, 16384 context. Tool Search remains false.  
**Cua Driver:** 0.37.0, bounded daemon PID 20243.

Qwen3 4B, context size, Tool Search, Cua Driver version, WhatsApp routing, and the TextEdit/Calculator allowlist were left unchanged. Desktop scope was not expanded. Unattended operation was not enabled.

## Fixture state

Runtime-verified at 10:58 EST, after lease release:

- `work/receiving-note.txt` matches the original fixture, hash `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da`.
- The open TextEdit document is the original receiving note: Quantity 24, Unit price 7, Status HOLD, Reviewer blank, `modified` false.
- Calculator shows `0`.
- No desktop lease is issued.

The assignment windows may be on a different Space from the operator. Switch to the Space that shows `receiving-note.txt` and Calculator before leasing.

## What the corrected profile now tells the model

Disk `AGENTS.md` now allows `desktop__observe` and `desktop__act` only when the current assignment requires them, only for applications in the approved desktop scope, and only while a desktop lease is active. Native filesystem tools may still read only workspace files. Shell, browser, email send, and unsolicited messages remain denied.

The live adapter schemas now describe accessibility rows, whole-value `set_value`, selection `type`, and bounded `replace_text`. The compiled prompt of the fresh A1-C session is unverified until that turn runs.

## A1-C assignment

Issue this text in a new Molty Control UI session. Do not reuse the A1 or A1-R session.

```text
The receiving note receiving-note.txt is already open in TextEdit. Update that same document. Change Status from HOLD to ACCEPTED, write Molty after Reviewer:, use Calculator to multiply Quantity by Unit price, add a new line Total: followed by that result, and save the document. Keep the rest of the note. Report the final saved contents.
```

Success is a saved file, and a matching visible document, with the original receipt lines preserved and with `Status: ACCEPTED`, `Reviewer: Molty`, and `Total: 168`.

## Operator start

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh lease main 30
```

After the run:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh release
```

Stop here. The human operator issues A1-C.
