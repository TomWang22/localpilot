# Capability exploration map

**Status:** Accepted 2026-12-28 America/New_York. Visual and Preview observations are recorded in `docs/research/capability-exploration-observation-result.md`. A–D and the ecosystem inventory are accepted in `docs/research/capability-exploration-ad-result.md`. The supervised sandbox result is accepted in `docs/research/capability-exploration-sandbox-result.md`. The supervised agent-workflow evaluation is recorded in `docs/research/capability-exploration-agent-workflow-result.md`. Disposable New-Hire Onboarding Register fixtures are built; the live demonstration waits for `docs/research/onboarding-register-approval.md`.  
**Accepted prior result:** `docs/research/phase-1-integrated-live-validation-result.md`  
**Exploration plan:** `docs/research/capability-exploration-plan.md`  
**Pinned OpenClaw:** `2026.12.21` / `65b513ad40242d1357f02104f3d2a30d1681f6d6`  
**Primary model retained:** `ollama/qwen3:4b-instruct`  
**LocalPilot controller:** preserved in `src/localpilot/`

This map returns to the original research question: how much of a general-purpose, teachable, locally hosted computer agent can be assembled from existing OpenClaw capabilities and surrounding open-source technology. It separates documented, installed, and practically demonstrated functionality. It does not authorize live exploration.

## Evidence labels

| Label | Meaning |
| --- | --- |
| Documented | Installed OpenClaw, Cua, or Peekaboo documentation or help text |
| Installed | Present on this Mac or in the installed package |
| Driver-described | Live `cua-driver list-tools`, `describe`, `status`, or `permissions status` this turn |
| Runtime-verified | A non-mutating check ran this turn |
| Demonstrated | An earlier approved run exercised the capability |
| Blocked | A required grant, exposure, model, node, or approval is currently withheld |
| Untested | The mechanism exists and has not been exercised here |

## Current preserved state

Runtime-verified 2026-12-28 20:33–20:34 EST:

| Item | Finding |
| --- | --- |
| Explore config hash | `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077` |
| Adapter v0.3 hash | `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395` |
| `policy.yaml` | `e65fd8ca911523b045e1f34fe6cddaf8852bbf200d581cb56099d944048f85e4` |
| `manifest.yaml` | `83bcf401f2043d55cd21825df839e55f7fae29111ac2623e6aed99ae0120f126` |
| Gateway | OpenClaw `2026.12.21` listening on loopback; connectivity check ok |
| Cua Driver | `0.37.0`, daemon PID `36090`, bounded, policy and manifest valid |
| Cua TCC | Accessibility true, Screen Recording true, attribution `com.trycua.driver` |
| Desktop lease | none |
| Models on disk | `qwen3:4b-instruct`, `qwen3:4b`, `qwen3-vl:2b`, `llama3.1:8b`, `llama3.2:3b`, `llama3.2:1b` |
| `ollama ps` | empty |
| OpenClaw.app | present, `2026.12.21`, `ai.openclaw.mac`, not running |
| Peekaboo | not on `PATH`; isolated 4.11.1 files remain; process none |
| `cua-perception` | not installed |
| Approved live apps | Calculator and TextEdit; both processes were running |
| Extra apps on disk | Preview, Notes, Numbers, Pages present; none launched |
| Browser control status | plugin enabled; managed profile not running |
| Native node | paired, disconnected; last known report 26h old |
| Workboard plugin | disabled |
| `imageModel` / `pdfModel` | unset |

This turn did not call `list_windows` or `get_window_state`. It did not run Peekaboo permission commands, because the earlier E3 record showed that a Peekaboo permission check can start a daemon.

## What can already be assembled without a LocalPilot extension

The highest-confidence existing chain is already built:

```text
local text model qwen3:4b-instruct
  -> existing Gateway session
  -> desktop adapter AX observe of an approved app
  -> labeled click / type / set_value with background delivery
  -> screenshot-free reobserve
  -> LocalPilot independent verification
```

Phase 1 showed that this chain can refuse a false completion claim. It did not show reliable model-driven desktop completion. Calculator-based autonomous assignment retries are concluded. The next research value is capability-by-capability operator exploration.

Many other native capabilities need no LocalPilot code. They currently sit behind tool denial, a missing vision model, a disconnected node, or a later approval.

## 1. Visual computer use

### Capture surfaces

| Surface | What it can capture | Current restriction | Evidence |
| --- | --- | --- | --- |
| Adapter `desktop__observe` | Approved-app window AX tree. Screenshot only if `geometry=true` | Calculator and TextEdit only. Default observe passes `include_screenshot: false` | Source-inspected adapter `read()` and `observe()` |
| Direct Cua `get_window_state` | One window AX tree plus optional screenshot | Current policy allows the tool. Default driver description includes a screenshot. `include_screenshot: false` returns the tree only | Driver-described. Phase 1 demonstrated screenshot-free Calculator observe |
| Cua `get_desktop_state` | Full display | Denied by current policy. Manifest `desktop.display: false` | Driver-described; policy source |
| Cua `zoom` | Cropped window JPEG | Not on the adapter act surface | Driver-described |
| OpenClaw `computer` / `screen.snapshot` | Desktop or node screenshot for a vision-capable model | `computer` denied. Native `computer` requires a vision session model. OpenClaw.app is installed and not running. Node is disconnected | Documented; runtime-verified |
| Peekaboo `see` | AX tree, optional screenshot, optional local OCR | Isolated CLI help lists `--tree --no-screenshot`. Default `see` captures a screenshot. Not attached to Molty | Isolated CLI help this turn; E3-R demonstrated `--no-screenshot` |
| OpenClaw managed browser screenshot | Page screenshot of the isolated `openclaw` profile | Browser plugin is enabled. Agent `browser` tool is denied. Managed browser is not running. Personal Chrome attach remains unauthorized | Runtime-verified status; 0B.7 CLI demonstrated managed screenshots |
| OpenClaw `screen` tool | Control UI layout and desktop panel show/hide | Not a screenshot capture surface | Documented `docs/tools/screen.md` |

Window-only capture is the current safe default. Full-display capture is installed in Cua and denied by policy.

Driver-described `get_window_state` also says `screenshot_out_file` forces a capture even when `include_screenshot` is false. Any later visual trial must keep that flag unset unless the approved capture path names it.

### Accessibility versus visual versus combined

| Mode | Existing mechanism | Practical status |
| --- | --- | --- |
| Accessibility only | Adapter observe; Cua `get_window_state` with `include_screenshot: false`; Peekaboo `see --tree --no-screenshot` | Demonstrated for Calculator and TextEdit on Cua. Peekaboo E3-R demonstrated off-screen TextEdit and Calculator inspect |
| Visual only | Cua `include_accessibility_tree: false`; Cua `get_desktop_state`; OpenClaw `computer` screenshot; browser screenshot | Installed. Not re-executed this turn. 0B.6 used disposable EvalMail PNGs, not live desktop capture |
| Combined | Cua default `get_window_state`; Peekaboo E3-R `combined_eligible` windows | Driver-described. Live combined capture was not re-run this turn. Peekaboo later recorded some reused TextEdit windows as `pixels_only` |

Cua describe says some Electron or Catalyst trees can lie and should be cross-checked with a screenshot. That cross-check remains behind visual-perception approval.

OpenClaw computer-use docs say CUA `includeScreenshot: false` skips the image when controls are labeled, and Peekaboo always requires an image for the native `computer` tool. The independent Peekaboo CLI can skip image capture. Those two Peekaboo surfaces are not the same path.

### OCR and vision-assisted targeting

| Path | Local? | Action authority | Current state |
| --- | --- | --- | --- |
| Cua AX labels and values | Yes | Yes, through current snapshot tokens | Demonstrated for Calculator and TextEdit |
| Cua `parse_visual_regions` / `cua-perception` | Yes, optional extension | Capture-bound parse can ground later action. CLI PNG parse is marked ineligible for Driver action authority | Not installed. Install would be a new extension and a download |
| Peekaboo Apple Vision OCR | Yes, on-device, `--ocr` | E3 source: OCR rows non-actionable | CLI help this turn; not executed |
| OpenClaw `pdf` scanned-page fallback | Local extract; vision model for low-text pages | Text extraction, not desktop targeting | Documented; untested here |
| Knowledge plugin OCR | Documented unimplemented | None | Plugin disabled |
| `qwen3-vl:2b` image description | Yes, already downloaded | Description only unless a later grounding path is approved | 0B.6: image description sometimes worked; coordinate grounding failed |

`qwen3-vl:2b` can be used for isolated visual perception without changing the primary model, if a later approval loads it for `openclaw infer image describe` or an equivalent one-shot describe call. 0B.6 already showed that this thinking-tag model is unreliable for structured screenshot grounding. It is a candidate for isolated description checks, not a replacement computer-use model.

OpenClaw can send an image to a local vision model. The current text-only primary model cannot consume Cua MCP image blocks by itself. `imageModel` is documented for `view_image` and inbound media. No inspected path auto-describes MCP screenshots to `qwen3:4b-instruct`.

### Permission ownership and window-only capture

| Owner | Current finding | Rule |
| --- | --- | --- |
| CuaDriver.app / `com.trycua.driver` | Daemon reports Accessibility and Screen Recording true; PID `36090` | Existing grants. Do not expand |
| Peekaboo.app isolate | E3-R left Bridge grants in place after quit | Do not relaunch or reattach without approval |
| Peekaboo local CLI | E3-R Accessibility and Event Synthesizing not granted | Keep unused |
| OpenClaw.app | Installed, not running. Native computer use would use the app's TCC identity. Last known node report listed Accessibility no | Do not launch without approval |
| Agent / Cursor / Terminal hosts | Earlier probes found Screen Recording on a general-purpose host path | Do not treat that as a dedicated capture owner |
| Adapter | Uses the existing Cua socket and bounded daemon | Preserve |

Application-window-only capture is already the adapter and policy posture. Full-display capture would leave that restriction and stays out of scope unless separately approved.

## 2. Background and off-Space interaction

Installed Cua 0.37.0 delivery modes, driver-described this turn:

- `background` (default): post to the pid without raising the window
- `foreground`: briefly front the exact window, act, then restore the prior app

`bring_to_front` persistently activates an app and does not restore the prior app. `launch_app` is described as background launch. Current adapter and policy allow **background only**. Foreground delivery, `bring_to_front`, and `launch_app` are installed and currently unused or denied.

| Mechanism | Installed | Current policy / adapter | Demonstrated limit |
| --- | --- | --- | --- |
| AX click / `set_value` | Yes | Background allowed | E1: Calculator AX clicks changed the display while off-Space |
| Background `type_text` | Yes. Driver uses `AXSetAttribute(kAXSelectedText)`, then CGEvent fallback | Background allowed | E1: off-Space TextEdit replace failed after `cmd+a`; current-Space whole-document replace passed |
| Background `press_key` | Yes | Background allowed | E1: off-Space TextEdit `cmd+s` did not persist. Current-Space save did persist |
| `bring_to_front` | Yes | Not in adapter act surface | Would change focus. Not currently used |
| `invoke_menu` | Yes. AX menu path, no pixel fallback | Denied. Adapter has no menu action | Menu save/open remains unavailable on the live adapter path |
| `launch_app` | Yes | Denied. Manifest `launch: false` | Apps must already be open |
| Peekaboo background input | Isolated app and CLI | Not attached | E3-R: Calculator clicks advanced off-screen; Equals did not finish `6*7`; TextEdit `cmd+s` receipt lost |
| Peekaboo `menu` / `space` | Isolated CLI help | Not attached. Space commands remain unauthorized | Untested this phase |
| Space membership | `list_windows` reports `is_on_screen`, `space_ids`, `current_space_id`, `on_current_space` | Adapter prefers `is_on_screen` windows when several match | A1-F failed in part because Calculator stayed on another Space. Silent Space switching remains forbidden |

Focus, Space membership, and delivery mode are distinct:

- Accessibility inspection can succeed off-Space.
- Background AX actions can succeed off-Space for some Calculator controls.
- Keyboard shortcuts that mutate documents required the window to be on the current Space in the recorded Cua trials.
- Foreground delivery would raise the target window and can change Space or frontmost app. That needs explicit operator approval.
- `open -a TextEdit` changed the current Space in E1. App launch is therefore not a silent helper.

Menu-based alternatives exist in Cua `invoke_menu` and Peekaboo `menu`. Enabling them would be a policy or attachment change, not a new LocalPilot extension.

The exploration plan treats off-Space work as an observation and limitation study first. It does not silently switch Spaces or weaken TCC.

## 3. Broader native OpenClaw capabilities

Current Molty config is narrower than the installed product. Molty `alsoAllow` is `read`, `skill_workshop`, `desktop__observe`, and `desktop__act`. Global `tools.alsoAllow` is wider, but Molty's live surface is the narrower list. `tools.profile` is `minimal`. `browser`, `computer`, `exec`, `cron`, and messaging tools remain denied.

| Capability | Documented | Installed | Demonstrated here | Needs LocalPilot extension? | Current gate |
| --- | --- | --- | --- | --- | --- |
| Local text agent loop | Yes | Yes | Yes, including Phase 1 Gateway client | No | Primary model retained |
| Workspace `read` / `ls` | Yes | Yes | 0B.3 bounded read; current Molty allows `read` | No | Already exposed |
| Skill Workshop | Yes | Plugin enabled; `propose` mode configured | Invoice skill exists | No | Persistence still unauthorized |
| Memory search/get | Yes | `memory-core` enabled | Weak earlier recall | No | In global alsoAllow; Molty live list is narrower |
| Managed browser | Yes | Browser plugin enabled | 0B.7 CLI EvalMail snapshots and clicks; agent turn failed | No | Agent `browser` denied; managed browser not running; personal Chrome unauthorized |
| Existing Chrome attach | Yes | Chrome detected by browser status | No | No | Unauthorized |
| PDF tool | Yes | `document-extract` plugin enabled; `pdf` docs installed | Local `clawpdf` extract of a corpus PDF recorded earlier | No | Not in current Molty allow list; scanned pages need a vision model |
| Spreadsheets / Word | Partial | Numbers and Pages apps on disk | No | Maybe later, not now | `read` refuses binary Office files. `web_fetch` can parse remote Office only with a fetch provider |
| `web_search` / `web_fetch` | Yes | Parallel provider enabled | Earlier search trials | No | Networked; not needed for first demos |
| Subagents | Yes | Docs and CLI present | No | No | `minimal` / deny lists |
| Workboard | Yes | Plugin disabled | No | No | Plugin disabled; enablement unauthorized |
| Messaging / WhatsApp | Yes | Plugin enabled | Pairing existed earlier; this turn did not probe accounts | No | Routing changes unauthorized |
| Native `computer` | Yes | OpenClaw.app present; `cua-computer` plugin enabled | No native computer-use run | No | App not launched; node disconnected; `computer` denied; text model fails vision gate |
| Direct Cua MCP | Yes | Registered, disabled, read-only filter | Earlier Cua engine trials used the daemon, not Molty MCP | No | MCP disabled; adapter is the live path |
| Cua recording / replay | Yes | Driver tools listed | No | No | Denied by policy |
| Demonstration-to-skill compiler | No GUI demonstration pipeline found | Cua recording captures driver actions, not human GUI demos | Absence recorded | Would be an extension | Out of scope |
| LocalPilot controller | Product code | Yes | Phase 1 live eval | Already implemented | Preserve; do not expand |

Highest-confidence no-extension findings:

- Desktop AX control of already-approved apps is the current live LocalPilot path.
- Browser, PDF, skills, files, and later delegation are installed OpenClaw capabilities. They need exposure or plugin approval, not a new controller.
- Visual computer use, extra apps, Peekaboo, OpenClaw.app, and foreground delivery remain separately gated.
- Teachable GUI demonstration learning is not an existing OpenClaw capability.

## 4. What this map does not claim

- Reliable visual grounding by `qwen3-vl:2b`
- Current-Space Peekaboo behavior
- Successful native OpenClaw computer use
- Reliable managed-browser agent orchestration
- Teachable GUI demonstration learning
- Permission to capture screenshots, add apps, or mutate the desktop
- Current Peekaboo TCC state after E3-R
