# OpenClaw A1-E E4 comparative completion result

**Status:** E3-R accepted. E4 approved and executed 2026-12-28 America/New_York. E4 later accepted. Standalone engine benchmarking concluded for now. E5 deferred.  
**Parent records:** `docs/research/openclaw-a1-e-e3r-peekaboo-app-result.md`, `docs/research/openclaw-a1-e-e1e2-result.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-e-e4-comparative-20261228/`  
**E5 review package:** `docs/research/openclaw-a1-e-e5-approval-package.md`  
**Accepted baseline:** desktop adapter v0.3, hash `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`

This record covers the approved E4 comparative completion. It does not implement LocalPilot. Adapter v0.3 was not modified. Application permissions were not expanded. Peekaboo was not connected to Molty. No model assignment was issued. OpenClaw.app was not launched. Spaces were not switched.

## Evidence labels

- **Runtime-verified:** observed on this Mac during E4.
- **Source-inspected:** read from the pinned Peekaboo 4.11.1 CLI/app and Cua 0.37.0 help or schemas.
- **Documented:** stated in earlier A1-E records.
- **Unverified:** current-Space Peekaboo and Cua mutation behavior on this session. Fixtures remained off the current Space.

## 1. Baseline, pinning, and exclusive engines

Runtime-verified 2026-12-28 18:18–18:29 EST.

Start state matched the restored E3-R baseline: adapter, policy, manifest, config, memory, skills, and `receiving-note.txt` hashes unchanged. Cua 0.37.0 bounded daemon PID `12773` was stopped before Peekaboo mutations. Peekaboo.app was launched from the isolated 4.11.1 bundle as PID `14044`. Bridge identity remained `boo.peekaboo.mac`, CDHash `e98e8a06badcd0f6171e975465d4f7404e01bd0c`. Mutations used `--bridge-socket` only.

Version pinning:

| Check | Result |
| --- | --- |
| Isolated app version | `4.11.1` (`4110199`) |
| App executable SHA-256 | `68ccf8d170d6fc0c22eff3fd84a2a754113fccc69592d7b0d51c8f47dd454bb2` |
| Info.plist Sparkle | `SUEnableAutomaticChecks = true`, feed `https://raw.githubusercontent.com/openclaw/Peekaboo/main/appcast.xml` |
| User defaults before E4 | `SUEnableAutomaticChecks = 1` |
| Pin written before launch | `SUEnableAutomaticChecks = 0`, `SUAutomaticallyUpdate = 0` |
| After launch | Peekaboo overwrote `SUEnableAutomaticChecks` back to `1` |
| Re-pin after launch | held at `0` for the session |
| `SULastCheckTime` | unchanged at `2026-12-28 23:02:16 +0000` |
| App hash after session | unchanged |
| Signed Info.plist | not modified |

The signed app still prefers automatic checks. The session pin is a user-default override, not a permanent bundle change. `peekaboo.launchAtLogin` remained `0`.

Established E3-R permission, install, and basic observation tests were not repeated beyond a Bridge `permissions status` confirmation after relaunch.

## 2. Current-Space placement

Runtime-verified. Current Space ID was `391` (`type: unknown`). The only listed user Space was `1`, inactive. Cua `list_windows` later confirmed current Space `391`. Disposable TextEdit fixtures and Calculator window `8487` were on Space `1`, `is_on_screen: false`, `on_current_space: false`.

Placement attempts:

| Method | Result |
| --- | --- |
| `open -g` disposable TextEdit file | Window opened off-screen. Frontmost unchanged |
| Peekaboo Bridge `space list` / `space move-window` | Refused. Remote Space support is not implemented |
| Local `--no-remote` `space move-window --to-current` | `Space move destination could not be established.` Window stayed off-screen |
| Space switch | not attempted |

Current-Space Calculator, TextEdit replacement/save, and current-Space keyboard trials were therefore blocked. Off-screen retries of the previously inconclusive Equals and save paths were executed and labeled as off-screen.

## 3. Benchmark results

Success is an independent oracle: Calculator display, TextEdit document text, disk bytes, selection readback, frontmost app, and pointer position. Driver `ok` or `effect: unverifiable` was not treated as success. Full observation-action-verification latency is reported where a complete path ran.

### 3.1 Peekaboo 4.11.1 via Peekaboo.app Bridge

| # | Benchmark | Result | Latency |
| --- | --- | --- | --- |
| 1 | Current-Space Calculator | Blocked. Placement failed. Off-screen retry reached `6×7`. Label click and snapshot click of Equals both left `6×7`. `42` was not observed | Off-screen sequence e2e `16.585 s` |
| 2 | Current-Space TextEdit replacement and save | Current-Space blocked. Off-screen unique select `{5,10}` and type produced `Keep TOKEN-NEW here.` Off-screen `cmd+s` returned `success: true`, `state: dispatched_unverified`. Disk stayed `Keep TOKEN-HOLD here.` Modified remained true. Save was not retried | Replace e2e `4.413 s`. Save reconcile `3.461 s` |
| 3 | Current-Space versus off-Space keyboard | Current-Space blocked. Off-screen `type KEY-TYPED` inserted at the start: `KEY-TYPEDKEY-BASE`. Off-screen `cmd+s` left disk `KEY-BASE` | Off-screen keyboard e2e `4.506 s` |
| 4 | Multiple open windows | First window became `pixels_only` after the second opened. The second remained `combined_eligible`. Follow-up selected `TOKEN-B` on window `12342` and replaced it with `TOKEN-B2`. Window A stayed `Keep TOKEN-A here.` | Follow-up replace e2e `4.461 s` |
| 5 | Replacement latency | Fresh off-screen window: select + type + oracle. `Keep TOKEN-NEW here.` | e2e `4.312 s` |
| 6 | Pointer, frontmost, focus | Recorded mutation calls did not change frontmost or the sampled pointer. Session pointer moved between trials while the operator used the Mac | per call |
| 7 | Cancel and unresolved save | SIGINT stopped delayed `type` with exit `-2`. Fixture stayed `CANCEL-BASE`. Lost/unverified save receipt was reconciled from disk and modified flag. No retry | cancel observed after interrupt |

Harness duplicate suppression: replay of action id `dup-intentional-1a` was refused and the display stayed `1`. A second intentional `1` click produced `11`. Raw Peekaboo still applies intentional repeats.

Peekaboo Calculator restore later required a snapshot-targeted `Clear` click. A label-only `Clear` click was refused because the window was off-screen and coordinate targeting was rejected.

### 3.2 Cua 0.37.0 matched trials

Cua ran only after Peekaboo.app was quit. Daemon PID for this session: `15633`. Policy and manifest hashes unchanged.

| Trial | Result | Latency |
| --- | --- | --- |
| `cmd+a` then `type_text` replacement | Fail off-screen. `cmd+a` reported pressed. Visible text became `Keep TOKEN-NEW here.\nKeep TOKEN-HOLD here.` | e2e `6.313 s` |
| `set_value` whole-document replacement | Pass after Accessibility settled. Visible text `Keep TOKEN-NEW here.` This path replaces the whole field. It does not select a unique span | settle wait `1.856 s`, then observe-set-verify `2.239 s` |
| Off-screen `cmd+s` | Type inserted `TOKEN-SAVEDSAVE NOTE`. Disk stayed `SAVE NOTE`. Modified true. Not retried | e2e `4.945 s` |
| Cancel | Immediate SIGINT left `CANCEL-BASE`. A 50 ms delayed SIGINT arrived after Cua had already inserted the cancel text | immediate cancel observed unchanged |
| Duplicate harness | Replay refused. Display stayed `1`. Second intentional click produced `11`. Calculator restored to `0` | — |
| Pointer / frontmost | No recorded mutation changed frontmost or pointer | — |

Cua `get_cursor_position` remains denied by the current YAML policy. Pointer samples used an independent CoreGraphics read.

## 4. Comparative table

| Operation | Cua 0.37.0 | Peekaboo 4.11.1 via Peekaboo.app | E4 Space condition |
| --- | --- | --- | --- |
| Unique text selection and readback | Not available | Pass. Range read back after select | Off-screen fresh or exact eligible window |
| Unique-span replacement | Not available | Pass on a fresh window and on the eligible window of a two-window pair | Off-screen |
| Whole-document replacement | `set_value` pass off-screen. `cmd+a` + type failed off-screen; E1 current-Space `cmd+a` path previously passed | `set-value` previously demonstrated. Unique-span type is the preferred Peekaboo path | Current-Space E4 unverified |
| Calculator `6*7=42` | E1 pass, including off-Space AX clicks | Digits and Multiply work off-screen. Equals did not produce `42` | Current-Space blocked this session |
| `cmd+s` save | E1 current-Space pass. E4 off-screen fail | Off-screen fail. Receipt unverified | Current-Space blocked this session |
| Multi-window exact targeting | Not re-run as a new E4 Cua trial | Pass when the target window remains `combined_eligible` | Off-screen |
| Background focus / pointer | No change on recorded E4 mutations | No change on recorded E4 mutations | — |
| Cancel | Immediate process interrupt can prevent the write. A late interrupt does not | SIGINT stopped delayed type. No cancel receipt | Off-screen |
| Duplicate suppression | Raw engine applies repeats. Harness action-id guard worked | Raw engine applies repeats. Harness action-id guard worked | Off-screen |
| Space move to current | Not available under current policy | Bridge Space APIs unimplemented. Local move failed | Current Space `391` |

## 5. Capability-routing recommendation

These routes are for a later exclusive harness. They are not an approved mixed runtime, adapter change, or model assignment.

| Operation | Route | Reason |
| --- | --- | --- |
| Unique TextEdit selection, readback, and span replacement | Peekaboo | Only Peekaboo demonstrated `select-text` and later `selected_text_range` readback |
| Whole-document TextEdit write | Cua `set_value` | Confirmed AX write, shorter settled e2e time, no unique-span requirement |
| Repeated-token or missing-token refusal | Harness, either engine | Peekaboo refuses ambiguous engine selects. Cua needs harness matching before any write |
| Calculator arithmetic through Equals | Cua | E1 completed `42`. Peekaboo off-screen Equals still fails |
| Calculator digit / operator clicks that do not need Equals | Either, Cua preferred until Peekaboo current-Space Equals is shown | Both can change the display off-screen |
| `cmd+s` save | Cua, and only after the window is on the current Space | E1 current-Space Cua save passed. Both engines failed off-screen in this session |
| Keyboard typing that must land at a known caret | Peekaboo after `select-text`, or Cua only with a verified selection/caret | Background type without a selection inserted at the start |
| Multi-window TextEdit edit | Peekaboo against the exact `combined_eligible` window id | Demonstrated. Re-observe after every additional window |
| Background mutation with unchanged frontmost app and pointer | Either | E4 recorded mutations did not move the pointer or frontmost app |
| Cancel | Harness interrupt plus observe-before-retry | Neither engine exposed a durable cancel receipt |
| Duplicate prevention | Harness action identity | Both raw engines apply intentional repeats |
| Space inventory or move | Neither current mutation host | Peekaboo Bridge cannot list or move Spaces. Cua policy does not expose Space moves |
| Menus, other apps, visual-only targets | Unassigned | E5, not executed |

Until a current-Space Peekaboo trial is possible, do not route Calculator Equals or TextEdit save to Peekaboo.

## 6. Restore state

Runtime-verified 18:29 EST:

- Peekaboo.app quit. No Peekaboo control process remained.
- Isolated Peekaboo 4.11.1 files retained. Not on `PATH`. Not in `/Applications`.
- Bounded Cua 0.37.0 restored with the same policy and manifest. New daemon PID `15633`.
- No lease. TextEdit documents empty. Calculator display `0`. `receiving-note.txt` hash unchanged.
- Adapter, policy, manifest, config, AGENTS, MEMORY, and invoice skill hashes unchanged.
- Login items unchanged.
- Sparkle user defaults left at automatic checks `0` and automatic update `0`. The signed app Info.plist still enables automatic checks.
- E3-R `SHA256SUMS`: 50 OK. E4 `SHA256SUMS`: 53 OK.

## 7. Limitations

- Current-Space E4 trials did not run. Placement onto Space `391` failed, and Spaces were not switched.
- Peekaboo Calculator Equals remains failed off-screen after both label and snapshot clicks.
- Off-screen `cmd+s` still does not persist for Peekaboo or Cua.
- Peekaboo.app launch re-enabled Sparkle automatic checks until the user default was rewritten.
- Cua `set_value` success required an Accessibility settle wait and a live element token.
- Pointer position changed between trials because the operator continued to use the Mac. Per-action samples did not change.

## Sources

- E3-R result and E1/E2 baseline records named above
- Peekaboo 4.11.1 Bridge and local CLI output stored in the E4 evidence directory
- Cua 0.37.0 bounded daemon calls stored in the E4 evidence directory
