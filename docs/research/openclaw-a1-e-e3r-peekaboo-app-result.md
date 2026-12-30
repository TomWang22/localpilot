# OpenClaw A1-E E3-R Peekaboo.app 4.11.1 permission-host and benchmark result

**Status:** E3-R approved and executed 2026-12-28 America/New_York.  
**Parent records:** `docs/research/openclaw-a1-e-e3-peekaboo-result.md`, `docs/research/openclaw-a1-e-e1e2-result.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-e-e3r-peekaboo-app-20261228/`  
**Isolated Peekaboo files:** `/Users/tom/localpilot-upstream/peekaboo-4.11.1-inspect/`  
**Accepted baseline:** desktop adapter v0.3, hash `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`

This record covers the approved dedicated Peekaboo.app investigation and the resumed no-model E3 benchmarks. It does not implement LocalPilot. Peekaboo was not attached to Molty. Models, prompts, memory, Workshop skills, WhatsApp routing, and adapter v0.3 were not changed. OpenClaw.app was not launched. Homebrew core was not used. Global `PATH` was not modified. Automatic login startup was not enabled. Spaces were not switched.

## Evidence labels

- **Runtime-verified:** observed on this Mac during E3-R.
- **Source-inspected:** read from the verified 4.11.1 CLI, app bundle, help text, and MCP schemas.
- **Documented:** stated in official Peekaboo pages retrieved 2026-12-28.
- **Unverified:** current-Space TextEdit and Calculator behavior. Every fixture window remained off-screen, and Spaces were not switched.

## 1. Dedicated permission host

Runtime-verified 2026-12-28 18:01–18:04 EST.

The official `Peekaboo-4.11.1.app.zip` was downloaded into the isolated inspect directory. The zip SHA-256 matched `checksums.txt`: `01bb2b6c7ecec784c146a7b832f24549235c6aa05397e1e24205b882add697ee`. The app was extracted to `/Users/tom/localpilot-upstream/peekaboo-4.11.1-inspect/Peekaboo.app` and was not copied to `/Applications`.

| Check | Result |
| --- | --- |
| Bundle identifier | `boo.peekaboo.mac` |
| Version | `4.11.1` (`4110199`) |
| Source commit | `587d099aebfad9b5b8764858f3b301d0fe800632` |
| Team | `FWJYW4S8P8` |
| Signature | Developer ID Application: OpenClaw Foundation (`FWJYW4S8P8`) |
| `codesign --verify --deep --strict` | valid on disk, Designated Requirement satisfied |
| Notarization requirement | `codesign --verify -R=notarized` satisfied |
| Stapled ticket | `stapler validate` succeeded |
| Gatekeeper | `spctl --assess --type execute` accepted, `source=Notarized Developer ID` |
| Architecture | universal `x86_64` + `arm64` |
| Isolated CLI compatibility | CLI `4.11.1`, identifier `boo.peekaboo.peekaboo`, same team and commit |

The app launched as PID `9281`, parent PID `1`, from the isolated bundle. It created `~/Library/Application Support/Peekaboo/bridge.sock` and held `bridge.sock.lock`. No Peekaboo daemon started. `peekaboo.launchAtLogin` remained `0`. Login items were unchanged. Sparkle recorded `SUEnableAutomaticChecks = 1` and checked for updates at launch; no update was installed.

Explicit routing:

```text
peekaboo ... --bridge-socket ~/Library/Application Support/Peekaboo/bridge.sock
```

`bridge status` authenticated host identity PID `9281`, bundle `boo.peekaboo.mac`, CDHash `e98e8a06badcd0f6171e975465d4f7404e01bd0c`. Debug logs reported `Runtime host: remote gui via .../bridge.sock`. A missing `--bridge-socket` failed with `BRIDGE_UNAVAILABLE` and did not fall back. An empty `--bridge-socket` failed with `INVALID_ARGUMENT`. `--no-remote` stayed on the local runtime and was not used for mutations.

Default `bridge status`, used only as a diagnostic, also selected Peekaboo.app and did not start a daemon.

Permission status after the host was verified:

| Source | Screen Recording | Accessibility | Event Synthesizing |
| --- | --- | --- | --- |
| Peekaboo Bridge, PID 9281 | Granted | Granted | Granted |
| Local CLI runtime | Granted | Not Granted | Not Granted |
| Agent-shell Python probe | `CGPreflightScreenCaptureAccess` True | `AXIsProcessTrusted` False | not probed |

The agent process did not grant these permissions. Accessibility and Event Synthesizing became true on the Bridge between 18:03:04 and 18:03:46 EST, after Peekaboo.app had become frontmost and System Settings had briefly become frontmost. TCC databases remained unreadable. The dedicated-owner check for mutations is the Bridge report: Accessibility and Event Synthesizing were granted to Peekaboo.app and not to the local CLI or the agent probe. Screen Recording remains present on both the Bridge and the local/agent path.

Cua 0.37.0 stayed stopped during the Peekaboo mutation session.

## 2. Allowlist

An independent wrapper refused Safari, frontmost targeting, screenshots, `--no-remote`, Space switching, clipboard, `space` commands, `receiving-note.txt`, and mutations without an exact window or snapshot. Live `permissions status`, TextEdit window list, and Calculator window list all routed through the Peekaboo.app Bridge and did not change frontmost from Cursor.

`receiving-note.txt` stayed closed. Disk hash remained `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`. A leftover CG window titled `receiving-note.txt` remained visible to `window list` and was not opened or mutated.

## 3. Benchmark results

All fixture windows and Calculator were `is_on_screen: false`. Current-Space comparison was not executed because that would have required a Space switch or moving windows onto the current Space.

The first run opened six TextEdit documents at once. Only some windows were Accessibility-eligible. Later follow-ups used one fresh TextEdit window at a time. Those later results are the ones used for selection, replacement, and save.

Text-only observation used `peekaboo see --tree --no-screenshot`, the CLI equivalent of `inspect_ui`. Returned `screenshot_raw` was empty. No screenshot file was written.

| # | Benchmark | Result | Actions / notes | Latency |
| --- | --- | --- | --- | --- |
| 1 | Text-only observation | Pass on a fresh off-screen TextEdit key window and on Calculator. TextEdit inspect returned `Keep TOKEN-HOLD here.` and `selected_text_range {location:0,length:0}`. Calculator inspect returned display `0`. No image. | 2 inspects in the first run; later fresh-window inspect confirmed the TextEdit text | First-run inspects 1.073 s and 0.879 s |
| 2 | Direct `select_text` with independent readback | Pass on a fresh window. Select returned matched range location 5, length 10. A later inspect read back `selected_text_range {location:5,length:10}`. Document text stayed `Keep TOKEN-HOLD here.` AppleScript could not read TextEdit selection. | 1 select | Peekaboo reported 0.093 s execution |
| 3 | Unique, missing, repeated | Pass. Missing `NO-SUCH-TOKEN` refused. Repeated `TOKEN` refused as ambiguous. Both oracles unchanged. | 1 missing + 1 repeated | refused, retry-safe |
| 4 | Targeted replacement without keyboard navigation | Pass on a fresh window. After unique select, background `type TOKEN-NEW` produced `Keep TOKEN-NEW here.` No `cmd+a` or arrow keys. An earlier multi-window type inserted at the start instead. | 1 select + 1 type | type confirmed by AX value |
| 5 | Calculator `6*7` | Partial. Off-screen background clicks changed the display `0` → `6` → `6×` → `6×7`. Equals was accepted and left the display at `6×7`. Final `42` was not observed. | 5 intended actions after clear | first successful 6/Multiply/7 clicks about 0.87–0.93 s each |
| 6 | Keyboard shortcuts and save | Partial. Fresh-window `set-value` wrote `TOKEN-SAVED` in the document. Background `cmd+s` returned an indeterminate lost Bridge receipt. Disk stayed `SAVE NOTE`. Modified remained true. The save was not retried. | 1 set-value + 1 press | press failed after dispatch |
| 7 | Background input | Pass for focus. Frontmost stayed Cursor on the recorded mutation calls. Delivery mode was background. | recorded calls | — |
| 8 | Cross-application targeting | Pass for isolation. TextEdit type left Calculator at `6×7`. A later Calculator `9` click changed Calculator to `9` and left TextEdit at `B4-TYPEDB4-START`. | 1 type + 1 click | click 0.91 s |
| 9 | Cancellation | Partial. SIGINT stopped the delayed `type` process with exit `-2`. The fixture stayed `CANCEL-BASE`. No stdout receipt was returned. | 1 cancelled type | — |
| 10 | Duplicate-action prevention | Fail for the raw engine. Two background `1` clicks produced `1` then `11`. | 2 clicks | about 0.9 s each |

Logical action counts above are the successful or attempted fixture actions, not every inspect. The first harness recorded 59 Peekaboo RPCs. Follow-up RPCs were additional and are stored in the follow-up JSON files.

Pointer position was not sampled. Click receipts included window-relative coordinates. Focus changes were recorded from the frontmost app name.

## 4. Current-Space versus off-Space

Every TextEdit fixture and the Calculator window reported `is_on_screen: false`. Calculator background AX clicks still changed the display while off-screen. TextEdit Accessibility inspection worked only when the target was a fresh key window with `observation_capability: combined_eligible`. Reopening an earlier fixture reused a CG window that had become `pixels_only` and `application_partial`. Current-Space trials were not run. Spaces were not switched.

## 5. Comparative table

Cua 0.37.0 figures are the E1 engine results. Peekaboo figures are from this E3-R session. Off-screen Peekaboo results are labeled as such.

| Task | Cua 0.37.0 engine | Peekaboo 4.11.1 via Peekaboo.app | Notes |
| --- | --- | --- | --- |
| Text-only observation | `get_window_state` with `include_screenshot: false` | Demonstrated. `see --tree --no-screenshot` returned AX text and empty `screenshot_raw` | Fresh TextEdit window and Calculator |
| Direct range selection | Not available | Demonstrated. `select-text` set range `{5,10}` and a later inspect read it back | AppleScript selection oracle unavailable |
| Unique / missing / repeated | Harness refused repeats; engine had no unique-match selector | Unique select succeeded. Missing and repeated matches refused | Fresh off-screen windows |
| Targeted replacement without keyboard navigation | Whole-document replace needed `cmd+a` then type | After unique select, background type replaced `TOKEN-HOLD` with `TOKEN-NEW` | Earlier multi-window type inserted at the start |
| Calculator `6*7` | Pass. Display `42`. 5 actions, 17 RPCs, 12.211 s | Partial. Display reached `6×7`. Equals did not produce `42` | Calculator off-screen |
| Keyboard save | Current-Space `cmd+s` persisted `TOKEN-SAVED`. Off-Space save did not | `set-value` wrote `TOKEN-SAVED`. `cmd+s` receipt was lost. Disk unchanged | Off-screen; save not retried |
| Background input | Calculator AX clicks succeeded off-Space. TextEdit keyboard save needed current Space | Calculator and TextEdit mutations ran in background. Frontmost stayed Cursor | Current-Space Peekaboo path unverified |
| Cross-app targeting | Pass for isolation. TextEdit type reported a frontmost change | Pass for isolation. Frontmost stayed Cursor | TextEdit type inserted rather than replacing |
| Cancel | Engine CLI has no cancel flag. Adapter cancel stopped a wrap replace | SIGINT stopped a delayed type. Fixture unchanged | No cancel receipt returned |
| Duplicate prevention | Raw engine applied Calculator click twice | Raw engine applied Calculator click twice (`1` then `11`) | No harness duplicate guard |
| Screenshot requirement | E1 observes omitted screenshots | Text-only inspect required no screenshot | `see` without `--no-screenshot` was not used |
| Permission / policy | Current Cua grants belong to `CuaDriver.app` | Bridge grants belong to Peekaboo.app PID 9281. Local CLI Accessibility remained not granted | Explicit `--bridge-socket` required |

## 6. Restore state

Runtime-verified 18:14 EST:

- Peekaboo.app quit. No Peekaboo control process remained.
- Isolated Peekaboo files were retained.
- Peekaboo was not on `PATH` and was not in `/Applications`.
- Bounded Cua 0.37.0 daemon restored as PID `12773`.
- Policy hash `35c45de0...`, manifest hash `233d032c...`, adapter hash `09909d66...`.
- No lease. TextEdit documents empty. `receiving-note.txt` hash unchanged.
- Login items unchanged. `peekaboo.launchAtLogin` `0`.

Peekaboo.app Screen Recording, Accessibility, and Event Synthesizing grants were left in place. They were not added to Cursor, Terminal, Node, or OpenClaw.app.

## 7. Limitations

- Current-Space Peekaboo behavior is unverified.
- Calculator Equals did not complete `6*7=42` while Calculator was off-screen.
- Off-screen TextEdit `cmd+s` did not persist, and the Bridge marked the save receipt indeterminate.
- TCC ownership could not be read from the protected databases.
- Local CLI and the agent host still report Screen Recording access. Mutations used only the explicit Peekaboo.app Bridge socket.
- First-run and some follow-up failures were caused by multi-window Accessibility loss, combined `--snapshot` plus `--app` selectors, or Calculator clear-label changes. Those harness errors are recorded separately from the later fresh-window results.

## Sources

- [Peekaboo 4.11.1](https://github.com/openclaw/Peekaboo/releases/tag/v4.11.1)
- [Peekaboo install](https://peekaboo.sh/install.html)
- [Peekaboo permissions](https://peekaboo.sh/permissions.html)
- [Peekaboo bridge](https://peekaboo.sh/commands/bridge.html)
