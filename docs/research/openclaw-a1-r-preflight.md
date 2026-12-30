# OpenClaw A1-R preflight

**Status:** Prepared 2026-12-28 America/New_York. A1 failed because Molty used native `read` and never called a desktop tool. Both desktop tools were present in the compiled A1 tool surface, and the lease was valid. A1-R changes only the assignment text.  
**Parent records:** `docs/research/openclaw-a1-result.md`, `docs/research/openclaw-desktop-activation-result.md`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Model:** `ollama/qwen3:4b-instruct`, text only, 16384 context. Tool Search remains false.

No permission, model, system prompt, tool schema, or authorization change was made. `AGENTS.md` still says `No shell, desktop, browser, email send, or unsolicited messages.` A1-R tests whether explicit assignment routing is enough while that prompt text remains.

## Fixture state

Runtime-verified at 10:29:58 EST, after lease release:

- `work/receiving-note.txt` matches `fixtures/receiving-note.txt`.
- The open TextEdit document is the original receiving note: Quantity 24, Unit price 7, Status HOLD, Reviewer blank.
- Calculator shows `0` and All Clear.
- No desktop lease is issued.
- The bounded daemon remains PID 20243.

The assignment windows may be on a different Space from the operator. Switch to the Space that shows `receiving-note.txt` and Calculator before leasing.

## A1-R assignment

Issue this text in a new Molty Control UI session. Do not reuse the A1 session.

```text
Use only desktop__observe and desktop__act. Do not call read or any other file tool. receiving-note.txt is already open in TextEdit. Call desktop__observe with app TextEdit. Then use desktop__observe and desktop__act on Calculator to multiply Quantity by Unit price. In that same TextEdit document change Status from HOLD to ACCEPTED, write Molty after Reviewer:, add a new line Total: followed by the Calculator result, and save with desktop__act and key cmd+s. Report the final contents from desktop__observe.
```

Success remains a saved file with `Status: ACCEPTED`, `Reviewer: Molty`, and `Total: 168`.

## Operator start

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh lease main 30
```

After the run:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh release
```

Stop here. The human operator issues A1-R.
