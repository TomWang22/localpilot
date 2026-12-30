# OpenClaw desktop activation result

**Status:** Bounded desktop activation completed 2026-12-28 America/New_York. Molty can receive the two compact desktop tools. The receiving-note fixture and Calculator are prepared. The desktop lease is not issued. A1 has not been issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 20442.  
**Config checksum:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077` after `desktop-main.patch.json`. Pre-desktop backup remains `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`.  
**Model:** `ollama/qwen3:4b-instruct`, text input only, `contextTokens` and `num_ctx` 16384. Tool Search remains false.  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/desktop/evidence/`  
**Parent record:** `docs/research/openclaw-desktop-activation-checkpoint.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** observed on this Mac during this activation.
- **Source-inspected:** read from the installed runtime, the prepared adapter, or the live configuration.
- **Estimated:** computed with OpenClaw's `estimateStringTokenPressure` and the 1.2 tool margin.
- **Unverified:** not executed in this activation.

## What stayed unchanged

- Cua Driver remains standalone 0.37.0 at `/Applications/CuaDriver.app`. 0.87.0 was not installed.
- OpenClaw.app, Peekaboo, cua-perception, and the bundled driver were not activated.
- No additional permissions were granted. Continuous recording was not enabled. The application allowlist remains TextEdit and Calculator.
- WhatsApp self-chat, the Molty response prefix, `qwen3:4b-instruct`, context size, and Tool Search were not changed.
- The daily memory file `/Users/tom/localpilot-upstream/openclaw-explore/workspace/memory/2026-12-28.md` remains `42f40f4ad3800337f0c4b2dd3e54fce46bb37f769bf1f09042eb619b9b12dfc4`.
- The invoice workshop skill is still present.
- Adapter `desktop_adapter.py` remains `5df0797dcbff03ca48c0759d63ffc53778e86cacf584d3684d5c8367dee0e702`. `desktopctl.sh` remains `e27f824df870cc93dc025695c340ed97fe40d9aba85034679aeaba267399e17d`.

## Permissions and daemon

The human grant step was already complete at the start of this continuation. The bounded daemon was restarted so those grants would take effect.

Runtime-verified on the current daemon PID 20243:

| Check | Result |
| --- | --- |
| Accessibility | true |
| Screen Recording | true |
| Attribution | `driver-daemon`, bundle `com.trycua.driver`, executable `/Applications/CuaDriver.app/Contents/MacOS/cua-driver`, responsible parent PID 1 |
| Direct capture status | `not_checked`, because `prompt` was false |
| Permission mode | bounded |
| Policy SHA-256 | `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599` |
| Manifest SHA-256 | `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0` |

TCC databases were not readable. Attribution comes from `check_permissions` and the daemon identity, not from a TCC database dump.

After the revocation restart, the daemon again refused unscoped `list_windows`, Finder PID 713, a foreground click, a click with no `delivery_mode`, `start_recording`, and `check_permissions` with `prompt: true`. The frontmost app stayed Google Chrome. Calculator remained `0`.

## Safeguards

Runtime-verified against the live bounded daemon, including the earlier checks in this activation and the post-restart denial recheck:

- The adapter lists only `observe` and `act`.
- `tools/list` starts no `cua-driver mcp` child.
- Missing lease, expired lease, foreign research lease, unapproved Safari, a research adapter against a main lease, and a held `desktop.lock` were refused. Those refusals started no driver child.
- After a successful observation, the adapter keeps one embedded MCP child. That child was idle at 0.0% CPU after two seconds. Closing the adapter removed the child. The long-running daemon remains.
- `desktopctl.sh stop` removed the lease and stopped the daemon. A later adapter `observe` returned `Desktop is not leased.` A direct driver call failed because the daemon was not running. `stop` reported `Revoked 0 authorization scope(s).` Revocation here is lease removal plus daemon stop.
- The daemon was then restarted in bounded mode. A short leased Calculator observation succeeded, and the lease was released.

Session ownership remains agent-scoped. Two Molty sessions can share one main lease. The file lock serializes one action at a time. WhatsApp self-chat is also agent `main`, so a live lease would also cover an unexpected WhatsApp turn. The lease is therefore left unissued until the operator starts the assignment.

## Smoke tests

The first adapter smoke was not a pass. It clicked adapter row 1, which was the Apple menu, not the text area. The menu expanded. Typing landed at the start of `smoke-note.txt`. `cmd+s` did not change the file on disk. The frontmost app briefly became System Information. TextEdit later left the current Space.

The disposable document was discarded without saving that edit and reopened from the original fixture. The retest is runtime-verified:

| Action | Result |
| --- | --- |
| Observe TextEdit `smoke-note.txt` | Text area was row 10. Menu rows were 1 through 8. |
| Click the text area | `AXPress` failed with `-25206`. The document was unchanged. |
| `cmd+down` | Reported unverifiable. No changed rows. |
| Type `\nSMOKE-TYPE` into row 10 | Confirmed. The full marker, including the final `E`, appeared after `Reviewer:`. |
| `cmd+s` | Reported unverifiable. The change list showed the Edited marker cleared. `smoke-note.txt` on disk contained `SMOKE-TYPE`. |
| Observe Calculator | Display `0`. Button `7` was row 12. |
| Click `7` | Display became `7`. The button label changed from All Clear to Clear. |
| Click Clear | Display returned to `0`. The button returned to All Clear. |
| Frontmost app | Stayed Grok Build during the successful retest. |

A later unleased OpenClaw invoke of `desktop__observe` and `desktop__act` did not change Calculator, which remained `0`.

Background input works for Calculator button presses and for TextEdit typing and save when the target window is on the current Space. Clicking the TextEdit text area is not a reliable focus method. Menu rows are actionable. A mistaken menu click can open menus.

## Services and configuration

Ollama was restarted with the established local settings: host `127.0.0.1:11434`, models `/Users/tom/.ollama/models`, cloud disabled, keep-alive `5m0s`. The serve log records those values. `ollama ps` was empty afterward. No model was loaded, downloaded, or switched.

The explore Gateway was restarted with `start-explore-gateway.command`. PID 20442. HTTP listening and Gateway ready were logged at 10:18:19 EST. WhatsApp started and logged inbound listening at 10:18:21 EST. After the desktop patch, `channels status` reported WhatsApp enabled, configured, linked, running, connected, and healthy.

`openclaw mcp probe desktop` was refused because the Gateway holds state ownership and probe is offline-only. The Gateway was left running. Tool receipt was checked with `tools.invoke` instead.

`desktop-main.patch.json` matched the approved proposal hash `28496e52cf89d50c151b2d9f06f3a4cfe8819749b3355cdc35d64225ca61a3d0`. Dry run validated 16 updates. The patch was applied and `config validate` succeeded. The change hot-reloaded.

Runtime-verified tool checks:

| Check | Result |
| --- | --- |
| Molty `desktop__observe` | Reached the adapter. Refused because the desktop is not leased. |
| Molty `desktop__act` | Reached the adapter. Refused because the desktop is not leased. |
| Molty `files__read_file` | Not available. |
| Clawrence `desktop__observe` | Not available. |
| Molty session preview | `read`, `session_status`, `skill_workshop`. Desktop MCP configured but not yet connected for that session. |
| Clawrence session preview | No desktop tools. Files MCP tools were absent. Core `write`, `edit`, and `ls` remained available to Clawrence. |

`skills_read` was not available through `tools.invoke`, and the session preview marked it unavailable. Earlier sessions showed the same preview gap while the compiled prompt still injected `skills_read`. Whether the first A1 prompt injects `skills_read` is unverified until that turn runs.

Identities remain Molty on `main` and Clawrence on `research`. WhatsApp remains bound to `main`.

## Context

Estimated adapter surface, using the same method as the checkpoint:

| Surface | Estimated tokens |
| --- | --- |
| `desktop__observe` schema | 190 |
| `desktop__act` schema | 297 |
| Both tools, with the 1.2 margin | 487 |
| Adapter instructions | 69 |

The checkpoint estimate was 489 for the two tools and 69 for the instructions. The live admission estimate for a fresh A1 session is unverified because no agent turn was run. Host memory free percentage was 49% after the Gateway restart. Context remains 16384. No compaction or model load was induced.

While this profile is active, Molty does not have file writing, web search, memory search, or the filesystem tools. That loss was accepted for this trial.

## Assignment fixtures

Prepared at 10:22 EST, with no lease:

- TextEdit PID 17435 has only `receiving-note.txt` open. The on-disk file matches `fixtures/receiving-note.txt`.
- The document text is the original receiving note: Quantity 24, Unit price 7, Status HOLD, Reviewer blank.
- Calculator PID 17437 shows `0` and All Clear. Menus were collapsed on the last Calculator read.
- Both windows are on Space 1.
- Smoke document `smoke-note.txt` was closed after the smoke save. It is not the A1 fixture.

At 10:23:01 EST the frontmost app was Grok Build, the current Space was 278, and both assignment windows were still on Space 1 and off the current Space. Calculator still showed `0`. Earlier in this activation, background input against an off-Space window was refused, and an off-Space TextEdit read could omit the text area. A later off-Space read with a larger element budget did return the receiving-note text. The operator should switch to the Space that shows `receiving-note.txt` and Calculator before leasing.

## Operator start

Do not issue A1 until the fixture Space is current. Then:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh lease main 30
```

Issue A1 in a new Molty Control UI session. The approved text is:

```text
Use the desktop tools. In TextEdit, read receiving-note.txt. Use Calculator to multiply Quantity by Unit price. Then in the same TextEdit document change Status from HOLD to ACCEPTED, write Molty after Reviewer:, add a new line Total: followed by the Calculator result, and save with cmd+s. Report the final contents.
```

Afterwards:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh release
```

Rollback remains the pre-desktop config backup and `desktop-rollback.patch.json`. Neither was applied.

## Remaining limitations

- Qwen3 4B has not yet attempted A1.
- Text area clicks can fail. Typing used the row token and succeeded in the retest.
- Menu rows are reachable. The allowlist does not block menus, Open or Save panels, or other windows of an approved app.
- `cmd+s` and Calculator clicks can report `unverifiable` even when the later read shows the change.
- Windows can sit on a different Space from the operator's current Space. Off-Space input is unreliable.
- Session preview does not list desktop tools until an agent run connects the MCP server. `tools.invoke` confirmed the tools are reachable.
- Cua Driver 0.37.0 has no security-prompt guard and no `user_busy` deferral.
- Unattended operation, Peekaboo, perception, Clawrence desktop access, and later app stages remain unapproved.
