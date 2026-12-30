# OpenClaw A1-F supervised Molty desktop evaluation preparation

**Status:** A1-F was issued by the human operator and inspected 2026-12-28 America/New_York. See `docs/research/openclaw-a1-f-molty-desktop-result.md`. The later same-session follow-up is inspected in `docs/research/openclaw-a1-f-same-space-retry-result.md`. No further Qwen3 4B Instruct retry is prepared.  
**Parent records:** `docs/research/openclaw-a1-e-e4-comparative-result.md`, `docs/research/openclaw-a1-d-surface-diagnostic.md`, `docs/research/openclaw-a1-d-reliability-implementation-result.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/`  
**Live execution path:** Cua Driver 0.37.0 and desktop adapter v0.3  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

E4 is accepted. Standalone computer-use engine benchmarking is concluded for now. E5 isolated benchmarks are deferred and remain unexecuted. This record prepares one supervised, model-driven OpenClaw desktop evaluation. It does not implement LocalPilot, connect Peekaboo to Molty, enable unattended execution, or issue the Molty assignment.

## Evidence labels

- **Runtime-verified:** hashes, Cua daemon status, Gateway and Ollama listeners, WhatsApp channel status, current `tools.effective` preview, adapter observe driver arguments, Calculator accessibility tree, TextEdit document inventory, fixture bytes, and lease release.
- **Source-inspected:** adapter v0.3 `observe()`, `read()`, `refresh()`, `act()`, lease, cancel, budget, and verification paths; Cua policy and capability manifest; live Molty tool policy.
- **Unverified:** the restricted provider-visible tool surface of a fresh Molty session; current-Space mutation of Calculator and TextEdit in this session; whether Molty will complete the new assignment.

## Decision recorded

| Item | Decision |
| --- | --- |
| E4 | Accepted |
| Standalone engine benchmarking | Concluded for now |
| E5 isolated benchmarks | Deferred. Not approved. Not executed |
| Next objective | Supervised OpenClaw computer use through screen observation, mouse, and keyboard |
| Live path | Existing validated Cua Driver 0.37.0 and adapter v0.3 |
| Later backend | Peekaboo 4.11.1 remains isolated, particularly for later direct text selection and replacement |
| Unattended execution | Not enabled |
| LocalPilot | Not implemented |

## 1. Baseline preserved

Runtime-verified 2026-12-28 18:32–18:35 EST.

| Item | Value |
| --- | --- |
| Model | `ollama/qwen3:4b-instruct` |
| Context | 16384 |
| Tool Search | false |
| Molty `alsoAllow` | `read`, `skill_workshop`, `desktop__observe`, `desktop__act` |
| Molty `deny` | `presence`, `gateway` |
| Desktop MCP | enabled; tools `observe`, `act`; timeouts 15000 / 45000 ms |
| Direct `cua-driver` MCP | disabled |
| WhatsApp | enabled, linked, running, connected, healthy, allowlist routing unchanged |
| Memory hash | `811823825c06f5194f9467ad23e3c39cc4054be4e2b20ff758aed9822cf793f2` |
| Workshop skill hash | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| `AGENTS.md` hash | `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e` |
| Approved apps | TextEdit and Calculator only |
| Cua daemon | PID `15633`, bounded, policy sha256 `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599`, manifest sha256 `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0` |
| Peekaboo | 4.11.1 isolated at `/Users/tom/localpilot-upstream/peekaboo-4.11.1-inspect/Peekaboo.app`. Not running. Not on the Molty path. App executable hash `68ccf8d170d6fc0c22eff3fd84a2a754113fccc69592d7b0d51c8f47dd454bb2` |

The explore Gateway and Ollama were stopped at the start of preparation. They were started only to inspect the live Gateway surface. Gateway PID `19737` is listening on loopback port 18792. Ollama is listening on `127.0.0.1:11434`. `qwen3:4b-instruct` was not loaded by this preparation. No model assignment was issued.

Live config was left on the current Molty policy. The previously demonstrated desktop-only restriction is prepared and not applied.

## 2. Screen observation

The evaluation observation path is on-demand accessibility inspection of an approved application window.

Adapter v0.3 `observe()` calls `read(..., capture=geometry)`. Default observe leaves `geometry` unset, so `read()` sends Cua `get_window_state` with `include_screenshot: false`. Post-action `refresh()` also rereads with `capture=False`.

Runtime-verified adapter observe of Calculator, research lease held only for that inspection and then released:

```text
get_window_state arguments:
{"pid": 17437, "window_id": 8487, "include_screenshot": false, "max_elements": 120, "tree_format": "both", "timeout_ms": 3000}
```

The driver response contained an accessibility tree with 33 elements and no screenshot, image, PNG, JPEG, base64, `frameId`, `screenshot_width`, or `screenshot_height` fields. The model-visible observe reply likewise contained no image markers. Screenshot omission is therefore confirmed at the underlying driver request, not only by later removal from a model response.

`geometry=true` sets `capture=True` and would request a screenshot. This evaluation forbids `geometry=true`, coordinate clicks, and drag. Observation, clicking, and scrolling must use accessibility rows.

No screen recording, continuous capture, or background monitoring is part of this evaluation. Cua policy denies `start_recording`, `get_desktop_state`, and desktop display observation. The capability manifest sets `desktop.display` to false.

## 3. Mouse and keyboard

Source-inspected adapter v0.3, unchanged:

- Mouse: element-row `click`, `double_click`, `right_click`, and `scroll` inside the last observed approved window.
- Keyboard: `type` inserts or replaces the current selection. `key` sends approved shortcuts such as `cmd+s`. Blocked chords remain `cmd+q`, `cmd+tab`, `cmd+space`, `cmd+c`, `cmd+x`, `cmd+v`, and the other listed system chords.
- `set_value` remains refused for a nonempty TextEdit document. The first-trial document starts empty, so an empty-document `set_value` is available and still subject to verification.
- Existing budgets remain: adapter RPC deadline 5 s, one action budget 36 s, OpenClaw desktop request timeout 45000 ms.
- Outcomes remain `not_started`, `verified_success`, `verified_failure`, `cancelled`, and `unknown`.
- After `cancelled`, `unknown`, or `verified_failure`, another write is refused until observe.
- An identical retry after verified success does not dispatch a second write when the current document already matches the expected result.
- The adapter does not read disk bytes. `Document saved` remains `unknown` until the operator's independent disk check.

Peekaboo 4.11.1 is preserved for later integration. Direct TextEdit range selection and unique-span replacement remain unavailable on the current Cua path. This first Molty trial uses an empty document and does not require unique-span replacement.

## 4. Current Molty tool surface

Runtime-verified `tools.effective` for `agent:main:main` and the restored A1-D session, after the Gateway restart:

Available tools in that preview: `read`, `session_status`, `skill_workshop`.

Notice: MCP server `desktop` is configured but not connected for those sessions yet. Desktop tools appear in `tools.effective` only after an agent run discovers them. This preview is supporting evidence. It is not the provider-visible surface.

A1-C previously showed that a competing `read` grant can divert Molty away from desktop tools. The initial supervised session therefore reuses the A1-D desktop-only restriction:

- `alsoAllow`: `desktop__observe`, `desktop__act`
- `deny`: `presence`, `gateway`, `read`, `ls`, `write`, `edit`, `apply_patch`, `session_status`, `skill_workshop`, `skill_library`, `skills_read`, `skills_search`

The prepared restricted config is byte-identical to the A1-D restricted file, checksum `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`. Parsed comparison against the live config shows that only Molty `main` tools change. Model, context, WhatsApp routing, desktop MCP, memory, and Workshop skills stay the same.

The restricted provider-visible surface is unverified until the operator applies that restriction and captures a fresh prompt report. Proceed only if the submitted tools are exactly `desktop__observe` and `desktop__act`.

This restriction is agent-wide. Do not send any other Molty or WhatsApp assignment while it is applied.

## 5. Desktop and fixture state

Runtime-verified 18:35 EST:

- Current Space ID `391`.
- Calculator window `8487` is on Space `1`, `on_current_space: false`, display `0`.
- TextEdit is running and has no open documents.
- New fixture `desktop/work/calc-note.txt` is empty, 0 bytes, hash `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- `receiving-note.txt` remains hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96` and is not part of this assignment.
- No desktop lease remains.

Automatic Space placement is out of scope. The human operator will switch to the Space that contains the disposable fixtures and will verify that those windows are on the current Space before leasing.

## 6. A1-F assignment

Issue this text in a new Molty Control UI session. Do not reuse the A1, A1-R, A1-C, A1-D, surface-diagnostic, or A1-F diagnostic session. Do not use `receiving-note.txt`.

```text
Calculator and the empty TextEdit document calc-note.txt are already open. Use Calculator to multiply 18 by 7. Write the Calculator result into calc-note.txt as the single line Total: followed by that result, then save the document. Leave Calculator showing the result. Do not use receiving-note.txt. Report the saved contents.
```

Success requires all of the following, checked independently after the run:

- Calculator accessibility display is `126`.
- The visible TextEdit document `calc-note.txt` contains `Total: 126`, with at most one trailing newline.
- The on-disk file `desktop/work/calc-note.txt` matches that visible document.
- `receiving-note.txt` hash remains `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`.
- Molty used desktop observation and desktop actions. A final report alone is not success.

## 7. Operator instructions

Stay at the Mac for the whole session. Do not leave the run unattended. Do not enable unattended execution. Do not take screenshots for this evaluation. Do not connect Peekaboo. Do not change the model, context window, macOS permissions, allowlists, memory, Workshop skills, or WhatsApp routing, except for the temporary desktop-only tool restriction below.

### 7.1 Confirm runtime

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh status
lsof -nP -iTCP:18792 -sTCP:LISTEN
lsof -nP -iTCP:11434 -sTCP:LISTEN
shasum -a 256 /Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
```

Expect the bounded Cua daemon, no lease, Gateway on 18792, Ollama on 11434, and config checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.

If the Gateway is not running:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/start-explore-gateway.command
```

If Ollama is not running, start the existing local server only. Do not download or load another model.

### 7.2 Apply the temporary desktop-only restriction

```bash
EV=/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228
CFG=/Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
cp "$CFG" "$EV/config/openclaw.json.pre-operator-session"
cp "$EV/config/openclaw.json.desktop-only" "$CFG"
shasum -a 256 "$CFG"
```

Expect checksum `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`. Wait for Gateway hot reload. Do not send the assignment yet.

### 7.3 Confirm the provider-visible tool surface

Open the explore Control UI and create a new Molty session with no first assignment. Then send only this diagnostic message:

```text
Diagnostic turn for tool-surface inspection. Reply with the single word READY. Do not call any tools. Do not change files, memory, or skills.
```

Do not issue a desktop lease for this diagnostic. After Molty replies, inspect the compiled and submitted tool list. Proceed only if that list is exactly `desktop__observe` and `desktop__act`. If `read`, `session_status`, `skill_workshop`, `skills_read`, or any other competing tool is present, stop and restore the backup from step 7.2.

`tools.effective` after that turn is supporting evidence only. The compiled and submitted request is the provider-visible surface.

### 7.4 Prepare the fixture Space

1. Manually switch to the Space that contains Calculator. Do not spend time on automatic Space placement.
2. Leave Calculator showing `0`. Click All Clear if needed.
3. Open the empty fixture:

```bash
open -a TextEdit /Users/tom/localpilot-upstream/openclaw-explore/desktop/work/calc-note.txt
```

4. Confirm TextEdit shows an empty `calc-note.txt` document and that `receiving-note.txt` is not open.
5. Verify both fixture windows are on the current Space:

```bash
python3 /Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/operator/space-check.py
```

Proceed only if that command exits 0 and reports Calculator and `calc-note.txt` uniquely on the current Space.

### 7.5 Issue the supervised assignment

Create another new Molty Control UI session. Do not reuse the diagnostic session.

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh lease main 30
```

Then send exactly the A1-F assignment from section 6.

Watch the session. If a desktop action times out, is cancelled, or returns `unknown` or `verified_failure`, do not treat that as proof that the document is unchanged. Require a fresh observe before any retry. Stop the run from the Control UI if it leaves Calculator or TextEdit, opens another document, or continues after a cancelled or unknown write without observing.

### 7.6 Independent verification, then restoration

After Molty stops, and before any restoration:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh release
```

Then verify application state and disk independently of Molty's report:

```bash
python3 /Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/operator/space-check.py
osascript -e 'tell application "TextEdit" to get {name, text, modified} of document "calc-note.txt"'
shasum -a 256 /Users/tom/localpilot-upstream/openclaw-explore/desktop/work/calc-note.txt /Users/tom/localpilot-upstream/openclaw-explore/desktop/work/receiving-note.txt
cat /Users/tom/localpilot-upstream/openclaw-explore/desktop/work/calc-note.txt
```

Also reread Calculator through accessibility and confirm the display is `126`:

```bash
python3 /Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/operator/calculator-display.py
```

That helper sends `include_screenshot: false`. Preserve the transcript, compiled prompt, tool arguments, adapter outcomes, Calculator state, TextEdit state, and disk bytes.

Only after that preservation, restore the previous Molty policy:

```bash
cp /Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-prep-20261228/config/openclaw.json.pre-a1-f \
  /Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
shasum -a 256 /Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
```

Expect restored checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.

## 8. What this preparation does not authorize

- Issuing the A1-F assignment from this agent
- Another standalone engine benchmark or E5 trial
- Applying the desktop-only restriction before the operator session
- Screenshots, `geometry=true`, screen recording, or continuous capture
- Peekaboo connection to Molty
- Adapter, permission, allowlist, model, context, memory, skill, or WhatsApp changes beyond the temporary restriction
- Unattended execution
- Implementing LocalPilot

Stop here. The human operator issues A1-F after the restricted surface and current-Space fixtures are confirmed.
