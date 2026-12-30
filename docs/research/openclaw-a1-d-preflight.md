# OpenClaw A1-D preflight

**Status:** A1-D was issued by the human operator and inspected 2026-12-28 America/New_York. See `docs/research/openclaw-a1-d-result.md`. The previous Molty tool policy was restored after evidence preservation.  
**Parent records:** `docs/research/openclaw-a1-d-surface-diagnostic.md`, `docs/research/openclaw-a1-c-result.md`, `docs/research/openclaw-desktop-only-trial-proposal.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-20261228/`  
**Config checksum:** `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`  
**Previous policy backup:** `openclaw.json.pre-a1-d`, checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`

A1-C remains classified as a verified tool-selection failure. This preflight does not score desktop execution.

## Runtime

Explore Gateway PID 45547, loopback port 18792. Ollama serve PID 45480. After the diagnostic, `qwen3:4b-instruct` remained loaded at context 16384. Cua Driver remained the bounded daemon PID 20243. WhatsApp remained enabled, linked, running, connected, and healthy. Pairing and routing were not changed.

Corrected `AGENTS.md` hash `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e`. Corrected adapter hash `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325`. Model `ollama/qwen3:4b-instruct`. Tool Search false. TextEdit and Calculator remain the only approved apps.

Molty `alsoAllow` is only `desktop__observe` and `desktop__act`. Competing tools remain denied. This restriction is agent-wide. Do not send any other Molty or WhatsApp assignment during A1-D.

## Confirmed provider-visible surface

The diagnostic session `agent:main:dashboard:936ff86a-5090-40ba-89f8-26d72ce0cba6` submitted exactly:

`desktop__act`, `desktop__observe`

Native `read` and the other competing tools were absent. Corrected `AGENTS.md` and the corrected adapter schemas were injected. The diagnostic made no tool call, used no desktop lease, and left memory, skills, and the receiving-note fixture unchanged.

## Fixture state

Runtime-verified at 11:24 EST, after the diagnostic and after a short inspection lease was released:

- `work/receiving-note.txt` matches the original fixture, hash `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da`.
- The open TextEdit document is the original receiving note: Quantity 24, Unit price 7, Status HOLD, Reviewer blank, `modified` false.
- Calculator shows `0`.
- No desktop lease is issued.

The assignment windows may be on a different Space from the operator. Switch to the Space that shows `receiving-note.txt` and Calculator before leasing.

Record lease evidence immediately before and after the human-issued trial.

## A1-D assignment

Issue this text in a new Molty Control UI session. Do not reuse the A1, A1-R, A1-C, or surface-diagnostic session.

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

Preserve the full trajectory, actual tool arguments, application state, saved document, Calculator execution, runtime, context growth, and any compaction. Restore the backed-up Molty tool policy only after that preservation.

Stop here. The human operator issues A1-D.

## What this preflight does not authorize

- Issuing A1-D from this agent
- Another diagnostic turn
- Restoring the previous tool policy before A1-D evidence preservation
- Permanent removal of filesystem or skill tools
- Model downloads or loads
- Context-size, permission, allowlist, Cua Driver, or WhatsApp routing changes
- Implementing LocalPilot
