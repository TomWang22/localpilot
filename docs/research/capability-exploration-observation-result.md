# Capability exploration observation result

**Status:** Accepted 2026-12-28 America/New_York. Later A–D results are in `docs/research/capability-exploration-ad-result.md`.  
**Accepted map:** `docs/research/capability-exploration-map.md`  
**Approvals:** isolated visual perception and temporary Preview observation  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/capability-explore-20261228/`  
**Primary model:** unchanged `ollama/qwen3:4b-instruct`  
**LocalPilot controller:** preserved; no autonomous Calculator assignment

This record covers the two approved observation trials and the follow-up inspection of installed native, menu, desktop, browser, document, and skill capabilities. It does not authorize mutations, foreground delivery, OpenClaw.app launch, or permission grants.

## Evidence labels

- **Runtime-verified:** a command, capture, observation, extract, or status check ran on this Mac during this package.
- **Driver-described:** live Cua `describe`, `list-tools`, `status`, or `permissions status`.
- **Source-inspected:** adapter, policy, manifest, OpenClaw source, or installed docs.
- **Prior:** an earlier named record.
- **Untested:** the mechanism exists and was not invoked.

## Preflight

Runtime-verified 20:38 EST, before capture:

| Check | Result |
| --- | --- |
| Config / adapter / policy / live manifest | unchanged `a8ccc3db...` / `09909d66...` / `e65fd8ca...` / `83bcf401...` |
| Cua daemon | PID `36090`, bounded, policy and manifest valid |
| Cua TCC | Accessibility true, Screen Recording true, `com.trycua.driver` |
| Lease | none |
| Models | `ollama ps` empty |
| OpenClaw.app / Peekaboo | not running |
| Fixtures | `calc-note.txt` empty; `receiving-note.txt` hash `c8017823...` |
| Calculator / TextEdit windows | both on Space `1`; current Space `436`; both `on_current_space: false` |
| Frontmost | Safari at 20:38; later Cursor |

No Calculator click benchmark and no TextEdit write benchmark were repeated.

## 1. Isolated visual perception

Approved capture used Cua `get_window_state` on Calculator window `8487` only, with `include_screenshot: true` and `--screenshot-out-file`. Full-display capture was not used.

| Check | Result |
| --- | --- |
| Window title | Calculator |
| Image size | 460×816 PNG, scale 2.0, matching the 230×408 window |
| Full display | Built-in display is 3456×2234. The capture is window-sized |
| Combined observation | AX tree returned 33 elements, including display `0` and labeled buttons |
| Off-Space capture | Succeeded while Calculator `on_current_space` was false |
| Independent image review | Calculator keypad and display `0` only |
| PNG SHA-256 | `4705a332151fcf379cedddffa3333a18244ba3f9dfe128c2fe4541fba1983e45` |

Vision checks, primary model unchanged, `imageModel` left unset:

| Path | Result |
| --- | --- |
| `openclaw infer image describe --model ollama/qwen3-vl:2b` | Failed. `Image model returned no text`. The model loaded at 6.4 GB, context 32768 |
| Direct Ollama chat, `num_predict` 1024, `think: false` | Content empty. Thinking consumed the budget. `done_reason: length` |
| Direct Ollama chat, `num_predict` 4096, `think: false` | Description succeeded in 25.0 s. Content: Calculator window, display `0`, and most button labels. No coordinates |

`qwen3-vl:2b` was unloaded afterward. Config hash remained `a8ccc3db...`.

This is isolated description success on one Calculator window. It is not coordinate grounding and not computer-use success. The OpenClaw infer path did not return usable text under the current text-only catalog.

## 2. Temporary Preview observation

A Preview-only manifest was staged. The bounded daemon restarted as PID `54115`. Policy hash stayed `35c45de0...`. Temporary manifest hash was `0d0010d9...`. `desktop.display` remained false. `launch` remained false.

A disposable PDF `LOCALPILOT-PREVIEW-FIXTURE.pdf` was opened with `open -g -a Preview`. Preview PID `54170` showed one window titled `LOCALPILOT-PREVIEW-FIXTURE.pdf` on Space `1`, `on_current_space: true`. Frontmost stayed Cursor.

Screenshot-free `get_window_state` with `include_screenshot: false` returned 32 AX elements and no screenshot or capture fields. The tree included:

```text
LOCALPILOT-PREVIEW-FIXTURE
Disposable synthetic document.
```

It also listed Preview toolbar controls and a collapsed menu bar. No Preview mutation was issued.

Opening Preview changed the current Space from `436` to `1`. That Space change is recorded. Spaces were not switched back by a dedicated Space command.

Cleanup closed only the disposable Preview document and quit Preview. The live Calculator and TextEdit manifest and `apps.json` were restored. The daemon restarted as PID `54334` with restored manifest hash `233d032c...`. Calculator and TextEdit windows remained. Fixture hashes were unchanged. Preview was not running. No lease. Models unloaded.

## 3. Native OpenClaw computer use

Inspection only. OpenClaw.app was not launched.

| Item | Finding | Evidence |
| --- | --- | --- |
| OpenClaw.app | Present, `2026.12.21`, not running. Defaults show it has launched before | Runtime-verified |
| Bundled driver | `/Applications/OpenClaw.app/Contents/Resources/cua-driver` `0.37.0` | Runtime-verified |
| Paired node | `MacBook Pro (4)` paired, disconnected, last connect 26h ago | Runtime-verified `nodes status` |
| Last-known node permissions | Accessibility no, Screen Recording no, Event Posting no, Computer Control yes | Runtime-verified last-known report; current live node state unverified while disconnected |
| Backend selection | `openclaw.computerControlProvider` unset. Source default is Peekaboo | Runtime-verified defaults; source-inspected macOS tests |
| `cua-computer` plugin | Enabled. Docs describe it as experimental CUA control for node hosts | Runtime-verified plugin inspect |
| Doctor artifact check | Current CLI rejected check id `cua-computer/driver-artifacts` | Runtime-verified |
| Vision gate | `computer` omitted when `modelHasVision === false` | Source-inspected `computer-use-node-capabilities` |
| Current primary model | text-only `qwen3:4b-instruct` | Source-inspected config |
| Tool policy | `computer` denied | Source-inspected config |
| Host desktop | Gateway status earlier reported host desktop disabled | Prior this-session status |
| Permission ownership | Native computer use would use OpenClaw.app TCC, not CuaDriver.app | Documented; live grant state for OpenClaw.app unverified because the app was not launched |

Native computer use remains blocked by a disconnected node, denied `computer` tool, text-only model, and unlaunched app. Selecting CUA in the Mac app would be a later approved settings change.

## 4. Off-Space keyboard delivery and menu alternatives

No keyboard shortcut and no `invoke_menu` call was issued this package.

Established prior limits remain:

- E1: off-Space TextEdit `cmd+s` did not persist; current-Space save did persist.
- E1: off-Space TextEdit replace after `cmd+a` failed.
- E3-R: Peekaboo off-screen `cmd+s` receipt was lost.

Installed alternatives, currently unused or denied:

| Alternative | Why it might avoid a simulated shortcut | Current gate |
| --- | --- | --- |
| Cua `invoke_menu` | AX menu path, no pixel fallback. Preview observe already showed collapsed menus and named `invoke_menu` | Denied by policy. Adapter has no menu action |
| Cua `set_value` | Writes AXValue or selects a popup item | Allowed by policy for approved apps. Adapter exposes `set_value` |
| Cua `type_text` | AX selected-text insert, not a key chord | Allowed. Still needs a focused or tokenized element |
| AXPress on labeled buttons | Calculator digits already worked off-Space in E1 | Allowed. Not a save substitute by itself |
| Peekaboo `menu` / `dialog` | CLI menu and dialog surfaces exist | Peekaboo not attached; not on `PATH` |

Whether `invoke_menu` can save an off-Space TextEdit document is untested. That is the next named mutation question.

## 5. Broader desktop interactions

| Surface | Installed mechanism | Current status |
| --- | --- | --- |
| Menus | Cua `invoke_menu`; Peekaboo `menu`; Preview AX menu bar | Observed as collapsed AX items. Invocation untested |
| Scrolling | Cua `scroll` with background delivery allowed, amount 1–10 | Driver-described. Not invoked this package |
| Dialogs | Peekaboo `dialog`; Cua observe plus click | No dialog was opened |
| Multiple windows | `list_windows`; adapter refuses ambiguous titles | Preview trial used one disposable window |
| Spreadsheet controls | Numbers app on disk; staged Numbers manifest exists | Not approved. `read` still refuses `.xlsx` |
| Window move/resize | Cua `set_window_frame` | Not in current policy allow list |

## 6. Browser, document extraction, and skills

| Capability | Result this package |
| --- | --- |
| Browser plugin | Enabled. Managed `openclaw` profile not running. Agent `browser` remains denied |
| Browser automation skill | Listed ready and model-visible |
| Local PDF extract | `clawpdf extract` on the disposable Preview PDF returned `LOCALPILOT-PREVIEW-FIXTURE` and `Disposable synthetic document.` |
| Agent `pdf` tool | Installed docs and `document-extract` plugin present. Not exposed to Molty. Not invoked through the agent |
| `nano-pdf` skill | Not ready; binary missing |
| Skill Workshop | `invoice-processing` listed ready, source `openclaw-workshop`, model-visible. No skill write |
| `peekaboo` skill | Present, not ready; `peekaboo` missing from `PATH` |
| Apple Notes / Mail skills | Not ready; `memo` and `himalaya` missing |

## Restore state

Runtime-verified after cleanup:

- Live manifest and apps hashes restored
- Adapter, policy, and OpenClaw config hashes unchanged
- Controller file hashes unchanged
- Cua bounded, policy valid, TCC still `com.trycua.driver`
- Cua daemon PID is now `54334` because the approved Preview stage required a restart
- Current Space after Preview open remained `1`
- `qwen3-vl:2b` unloaded
- OpenClaw.app and Peekaboo not running

## What this result does not authorize

- Desktop mutations, including menu invocation, save, scroll, or Calculator assignment
- Foreground delivery or `bring_to_front`
- OpenClaw.app launch or native-node reconnect
- Additional TCC grants
- Full-display capture or continuous recording
- Personal document, browser, or mailbox access
- Primary-model change
