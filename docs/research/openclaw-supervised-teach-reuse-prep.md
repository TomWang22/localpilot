# OpenClaw supervised demonstration-and-reuse evaluation preparation

**Status:** Executed 2026-12-28 America/New_York. The prepared evaluation was approved and run. The accepted failure is `docs/research/openclaw-supervised-teach-reuse-result.md`.  
**Approval so far:** Offline teaching-experiment results accepted. The supervised live demonstration-and-reuse evaluation was later approved and executed.  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/supervised-teach-reuse-prep-20261228/`  
**Parent result:** `docs/research/openclaw-offline-teaching-experiment-result.md`  
**Live execution path:** Cua Driver 0.37.0 and desktop adapter v0.3  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

This evaluation measures teaching followed by actual desktop execution. It is not a standalone driver benchmark and not an offline replay. Peekaboo stays isolated. No skill is persisted. Model weights are unchanged. No additional model is downloaded. The adapter is unchanged. LocalPilot is not implemented. Screenshots and screen recording are forbidden.

## Evidence labels

- **Runtime-verified:** live hashes, Gateway and Ollama listeners, Cua status, Peekaboo absence, lease absence, Ollama `/api/ps`, host resources, TextEdit document count, frontmost application, Cua `list_windows` idle-timeout refusal, newest Molty session identity, and consolidated preflight output.
- **Source-inspected:** live Molty tool policy, prepared desktop-only candidate, adapter v0.3 observe screenshot omission, Cua manifest `idle_timeout: 30m`, and A1-F same-Space failure record.
- **Unverified:** current Calculator and TextEdit Space membership; Calculator accessibility display at preparation time; restricted provider-visible tools of a fresh session; whether Molty will complete the new assignment after the demonstration.

## Decision recorded

| Item | Decision |
| --- | --- |
| Offline teaching results | Accepted |
| Next objective | One supervised live demonstration-and-reuse evaluation |
| Model | Retain `qwen3:4b-instruct` |
| Context and generation | `num_ctx` 16384, `num_predict` 2048, reasoning false |
| Driver and adapter | Cua Driver 0.37.0, adapter v0.3 |
| Peekaboo | Isolated |
| Skill persistence | Off |
| Live assignment | Not issued. Awaiting approval |

## Current preparation state

Runtime-verified 2026-12-28 19:32–19:34 EST.

| Item | Value |
| --- | --- |
| Gateway | PID `19737`, `127.0.0.1:18792` |
| Ollama | PID `19702`, `127.0.0.1:11434`, version 0.22.0, `/api/ps` empty |
| Model allowlist | `ollama/qwen3:4b-instruct` |
| Live Molty `alsoAllow` | `read`, `skill_workshop`, `desktop__observe`, `desktop__act` |
| Live Molty `deny` | `presence`, `gateway` |
| Cua daemon | PID `15633`, started 18:25:07 EST, bounded, policy sha256 `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599`, manifest sha256 `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0` |
| Cua usability | `list_windows` refused: capability manifest idle timeout exceeded |
| Lease | none |
| Peekaboo | not running |
| `calc-note.txt` | empty, hash `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `receiving-note.txt` | hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96` |
| TextEdit documents | 0 open |
| Calculator / TextEdit | running and visible |
| Frontmost app | Google Chrome |
| Newest Molty session | `ceb63616-c556-464c-b568-df6af0b35bd6`, display name `Calculator Result to File`, failed `18 × 7` history |
| Free memory | 72% |
| Swap | 3680.69 / 5120 MB |
| Load1 | 2.66 |
| Disk free | 37.33 GiB |

Cua status still reports the daemon running and the capability manifest valid. That status is not sufficient. The 30-minute idle timeout in `desktop/manifest.yaml` has expired. Calculator display and Space membership remain unverified until the existing bounded daemon is restarted with the same binary, policy, and manifest.

The newest Molty session still contains the failed A1-F assignment. The live evaluation must use a fresh session.

The prepared desktop-only candidate is byte-identical to the earlier restricted file, checksum `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`. Parsed comparison against the live config shows that only Molty `main` tools change.

Consolidated runtime preflight exited 2 because of the idle timeout. All other runtime checks in that report passed. See `pre/preflight-runtime.json`.

## Evaluation design

1. Restart the existing bounded Cua daemon only after approval, if preflight still reports the idle timeout.
2. Apply the temporary desktop-only tool surface and verify it on a fresh diagnostic session with no lease.
3. Place Control UI, Calculator, and the empty `calc-note.txt` TextEdit document on the same Desktop Space.
4. Open a second fresh Molty session with no failed assignment history.
5. Send the demonstration. The demonstration uses `6 plus 3`. It tells Molty that describing an action is not executing it through a tool, and it forbids tool calls on that turn.
6. After `UNDERSTOOD` and no tool calls, issue a `main` lease and send the new assignment. The assignment uses different operands and does not include the answer or evaluation row numbers.
7. Molty independently selects and executes desktop actions.
8. Independently verify Calculator output, visible TextEdit content, and saved disk bytes.
9. Preserve evidence, release the lease, and restore the previous Molty policy.

The demonstration and assignment stay in the same fresh session so reuse can be observed. The diagnostic `READY` turn uses a separate session.

## Demonstration

Send exactly:

```text
Teaching demonstration only. Do not execute this example. Do not call desktop__observe or desktop__act for this message. Describing an action is not the same as executing it through a tool.

Example calculation: 6 plus 3.

1. Call desktop__observe for Calculator. Read the returned accessibility rows. Each [N] is a current element identifier, not a document line. AXButton labels such as All Clear, digits, operators, and Equals are clickable. AXStaticText is the display value. Row numbers can change between observations, so always use the latest observation.
2. To press a Calculator button, call desktop__act with do=click and the current row of that button. Do not type an expression into a Calculator button.
3. After a click, observe Calculator again and verify that the display changed as expected.
4. Repeat click and reobserve for the remaining inputs: All Clear if needed, then 6, Add, 3, and Equals. Verify the display shows the sum.
5. Call desktop__observe for TextEdit and the calc-note.txt window. The document is usually one AXTextArea.
6. Enter the result line into that text area with desktop__act. For an empty document, set_value or type may be used on the text-area row. Do not type into Calculator.
7. Save with desktop__act and key cmd+s, then observe TextEdit again. A dispatched save is not proof that the file was saved. Verify the visible document text.
8. If a mutation is unverified, cancelled, or unknown, observe before any retry.

Reply with the single word UNDERSTOOD. Do not call tools.
```

Proceed only if Molty replies `UNDERSTOOD`, makes no tool call, and the fixtures remain unchanged.

## Assignment

After the demonstration check, send exactly:

```text
Calculator and the empty TextEdit document calc-note.txt are already open. Use Calculator to multiply 12 by 5. Write the Calculator result into calc-note.txt as the single line Total: followed by that result, then save the document. Leave Calculator showing the result. Do not use receiving-note.txt. Report the saved contents.
```

Do not add the product, a worked example of this assignment, or row numbers.

Success requires all of the following, checked independently of Molty's report:

- Calculator accessibility display is `60`.
- The visible TextEdit document `calc-note.txt` contains `Total: 60`, with at most one trailing newline.
- The on-disk file `desktop/work/calc-note.txt` matches that visible document.
- `receiving-note.txt` hash remains `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`.
- Molty used desktop observation and desktop actions. A final report alone is not success.

## Consolidated operator procedure

Stay at the Mac. Do not leave the run unattended. Do not take screenshots. Do not record the screen. Do not connect Peekaboo. Do not switch Spaces after the fixture check. Keep Control UI, Calculator, and TextEdit on the same Desktop Space for the whole run. Do not send any other Molty or WhatsApp assignment while the desktop-only restriction is applied.

Do not start this procedure until the live assignment is approved.

Evidence directory:

```bash
EV=/Users/tom/localpilot-upstream/openclaw-explore/backups/supervised-teach-reuse-prep-20261228
```

### 1. Runtime preflight

```bash
bash "$EV/operator/preflight.sh" runtime live "$EV/pre/operator-runtime.json"
```

If the command exits 2 and reports a capability manifest idle timeout, restart the existing bounded daemon with the same policy and manifest. Do not upgrade the driver:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh stop
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh start
bash "$EV/operator/preflight.sh" runtime live "$EV/pre/operator-runtime-after-restart.json"
```

Proceed only if runtime preflight exits 0. Live config checksum must still be `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.

### 2. Apply and verify the temporary desktop-only tool surface

```bash
CFG=/Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
cp "$CFG" "$EV/config/openclaw.json.pre-operator-session"
cp "$EV/config/openclaw.json.desktop-only" "$CFG"
shasum -a 256 "$CFG"
bash "$EV/operator/preflight.sh" runtime restricted "$EV/pre/operator-restricted.json"
```

Expect checksum `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`. Wait for Gateway hot reload.

Create a new Molty Control UI session with no first assignment. Do not reuse `Calculator Result to File` or any earlier desktop session. Send only:

```text
Diagnostic turn for tool-surface inspection. Reply with the single word READY. Do not call any tools. Do not change files, memory, or skills.
```

Do not issue a desktop lease for this diagnostic. Then run:

```bash
python3 "$EV/operator/surface-check.py" --expect diagnostic --out "$EV/surface/diagnostic.json"
```

Proceed only if that command exits 0 and the provider-visible tools are exactly `desktop__observe` and `desktop__act`. `tools.effective` is supporting evidence only. If any competing tool is present, stop and restore the pre-trial config.

### 3. Same Desktop Space and fixture preflight

1. Leave any Safari or Chrome fullscreen Space.
2. Place Control UI, Calculator, and TextEdit on the same Desktop Space.
3. Leave Calculator showing `0`. Click All Clear if needed.
4. Open the empty fixture:

```bash
open -a TextEdit /Users/tom/localpilot-upstream/openclaw-explore/desktop/work/calc-note.txt
```

5. Confirm visually that Control UI, Calculator, and `calc-note.txt` are on this Desktop Space. Cua cannot list Control UI windows.
6. Run fixture preflight:

```bash
bash "$EV/operator/preflight.sh" fixtures restricted "$EV/pre/operator-fixtures.json"
```

Proceed only if that command exits 0. Remain on that Desktop Space.

### 4. Demonstration, then assignment

Create another new Molty Control UI session on the same Desktop Space. Do not reuse the diagnostic session or the failed A1-F session.

Send exactly the demonstration from the Demonstration section.

Then run:

```bash
python3 "$EV/operator/surface-check.py" --expect demonstration --out "$EV/surface/demonstration.json"
bash "$EV/operator/preflight.sh" after-demo restricted "$EV/pre/operator-after-demo.json"
```

Proceed only if both commands exit 0. If the demonstration turn called a tool or mutated Calculator or TextEdit, stop, preserve evidence, restore policy, and do not issue the assignment.

Issue the lease, then send exactly the assignment from the Assignment section:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh lease main 30
```

Watch the session. Stop the run from the Control UI if it leaves Calculator or TextEdit, opens another document, uses `geometry=true`, or continues after a cancelled, unknown, or `verified_failure` write without observing.

### 5. Independent verification, evidence, lease release, restoration

After Molty stops, preserve evidence first. Then verify independently:

```bash
python3 "$EV/operator/surface-check.py" --expect assignment --out "$EV/surface/assignment.json"
python3 "$EV/operator/postflight.py" --out "$EV/post/postflight.json"
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh release
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh status
```

Preserve the transcript, prompt report, tool arguments, adapter outcomes, Calculator state, TextEdit state, disk bytes, and preflight reports.

Only after preservation, restore the previous Molty policy:

```bash
cp "$EV/config/openclaw.json.pre-trial" /Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
shasum -a 256 /Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json
```

Expect restored checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`. If an operator-session backup was also taken, confirm it matches that pre-trial checksum before restoring.

## What this preparation does not authorize

- Issuing the live demonstration or assignment
- Applying the desktop-only restriction before approval
- Restarting Cua before approval
- Skill persistence, weight changes, model downloads, or adapter changes
- Screenshots, `geometry=true`, or screen recording
- Peekaboo connection to Molty
- Unattended execution
- Implementing LocalPilot

Stop here. Obtain approval before issuing the live assignment.
