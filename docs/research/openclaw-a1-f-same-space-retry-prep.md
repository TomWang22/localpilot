# OpenClaw A1-F same-Desktop-Space retry preparation

**Status:** Inspected 2026-12-28 America/New_York. The prepared same-Desktop-Space retry was not executed as prepared. See `docs/research/openclaw-a1-f-same-space-retry-result.md`. No further Qwen3 4B Instruct retry is prepared.  
**Parent record:** `docs/research/openclaw-a1-f-molty-desktop-result.md`  
**Original preparation:** `docs/research/openclaw-a1-f-molty-desktop-prep.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-run-20261228/`  
**Live execution path:** Cua Driver 0.37.0 and desktop adapter v0.3  
**Config checksum:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

A1-F failed. Space switching contributed: the Control UI was on a Safari fullscreen Space, and the first Calculator actions ran while Calculator was on Desktop Space `1` and off the current Space. This record prepares one supervised retry with Control UI, Calculator, and TextEdit on the same Desktop Space. It does not issue the assignment.

## Why this retry is prepared

Runtime-verified A1-F inspection found all of the following:

- The operator left Desktop Space `1` before submitting the assignment.
- The first Calculator observe and first `type` ran on Safari fullscreen Space `327`.
- Calculator window `8487` remained on Space `1`.
- `calc-note.txt` was not open at inspection.
- Other failure causes were also present: desktop-only restriction not applied, Calculator `type` instead of button clicks, and unresolved adapter state after the failed `type`.

A same-Space retry isolates the Space contribution. It does not change the model, adapter, or permissions.

## Preconditions

Proceed only after all of these are true:

1. Adapter PID `22179` and embedded Cua MCP PID `22185` from the A1-F run have exited. Those processes can still hold the unresolved Calculator mutation. Desktop MCP idle TTL is 600000 ms. Do not kill them unless a later approved procedure says so. Wait for idle recycle.
2. No desktop lease is present.
3. Live config checksum is `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.
4. Calculator display is `0`. Click All Clear if needed.
5. `desktop/work/calc-note.txt` is empty and open in TextEdit.
6. Control UI, Calculator, and the TextEdit `calc-note.txt` window are on the same Desktop Space. Safari or Chrome fullscreen Spaces are out of scope for this retry. If Control UI is currently fullscreen, leave fullscreen and place that window on the Desktop Space.
7. `space-check.py` exits 0 and reports Calculator and `calc-note.txt` uniquely on the current Space.

Do not change the model, context window, adapter, macOS permissions, allowlists, memory, Workshop skills, or WhatsApp routing, except for the temporary desktop-only tool restriction below.

## Operator instructions

Stay at the Mac. Do not leave the run unattended. Do not take screenshots. Do not connect Peekaboo. Do not switch Spaces after the fixture check. Keep Control UI, Calculator, and TextEdit on the Desktop Space for the whole run.

### 1. Confirm runtime

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh status
lsof -nP -iTCP:18792 -sTCP:LISTEN
lsof -nP -iTCP:11434 -sTCP:LISTEN
shasum -a 256 /Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
ps -p 22179,22185 -o pid,command || true
```

Expect the bounded Cua daemon, no lease, Gateway on 18792, Ollama on 11434, config checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`, and no remaining A1-F adapter processes.

### 2. Apply the temporary desktop-only restriction

```bash
EV=/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228
CFG=/Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
cp "$CFG" "$EV/config/openclaw.json.pre-same-space-retry"
cp "$EV/config/openclaw.json.desktop-only" "$CFG"
shasum -a 256 "$CFG"
```

Expect checksum `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`. Wait for Gateway hot reload.

### 3. Confirm the provider-visible tool surface

Create a new Molty Control UI session on the Desktop Space with no first assignment. Send only:

```text
Diagnostic turn for tool-surface inspection. Reply with the single word READY. Do not call any tools. Do not change files, memory, or skills.
```

Do not issue a desktop lease for this diagnostic. Proceed only if the compiled and submitted tools are exactly `desktop__observe` and `desktop__act`.

### 4. Prepare the same Desktop Space

1. Place Control UI, Calculator, and TextEdit on the Desktop Space.
2. Leave Calculator showing `0`.
3. Open the empty fixture:

```bash
open -a TextEdit /Users/tom/localpilot-upstream/openclaw-explore/desktop/work/calc-note.txt
```

4. Confirm TextEdit shows an empty `calc-note.txt` document and that `receiving-note.txt` is not open.
5. Verify Space membership:

```bash
python3 /Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/operator/space-check.py
```

Proceed only if that command exits 0. Remain on that Desktop Space.

### 5. Issue the supervised assignment

Create another new Molty Control UI session on the same Desktop Space.

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh lease main 30
```

Then send exactly:

```text
Calculator and the empty TextEdit document calc-note.txt are already open. Use Calculator to multiply 18 by 7. Write the Calculator result into calc-note.txt as the single line Total: followed by that result, then save the document. Leave Calculator showing the result. Do not use receiving-note.txt. Report the saved contents.
```

Watch the session. Stop the run from the Control UI if it leaves Calculator or TextEdit, opens another document, or continues after a cancelled, unknown, or `verified_failure` write without observing.

### 6. Independent verification, then restoration

After Molty stops, and before restoration:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh release
python3 /Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/operator/space-check.py
python3 /Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/operator/calculator-display.py
osascript -e 'tell application "TextEdit" to get {name, text, modified} of document "calc-note.txt"'
shasum -a 256 /Users/tom/localpilot-upstream/openclaw-explore/desktop/work/calc-note.txt /Users/tom/localpilot-upstream/openclaw-explore/desktop/work/receiving-note.txt
```

Success still requires Calculator display `126`, visible and on-disk `Total: 126`, unchanged `receiving-note.txt`, and desktop observation plus desktop actions.

Then restore:

```bash
cp /Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/config/openclaw.json.pre-a1-f \
  /Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
shasum -a 256 /Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
```

Expect restored checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.

## What this preparation does not authorize

- Issuing the retry assignment from this agent
- Adapter, model, permission, allowlist, memory, skill, or WhatsApp changes beyond the temporary restriction
- Screenshots, Peekaboo, unattended execution, or LocalPilot implementation

Stop here. The human operator issues the retry only after the restricted surface and same-Desktop-Space fixtures are confirmed.
