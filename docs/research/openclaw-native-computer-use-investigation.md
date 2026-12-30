# OpenClaw native computer use, screen, mouse, and keyboard investigation

**Status:** Investigation recorded 2026-12-27 America/New_York. No installation, permission grant, model switch, config change, or disposable computer-use folder was applied.  
**Target:** OpenClaw `2026.12.21` at research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Runtime `/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/openclaw`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Config checksum remained `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`.  
**Licenses:** OpenClaw MIT. `@trycua/cua-driver` `0.37.0` MIT. `@trycua/cua-driver-darwin-arm64` `0.37.0` `MIT AND MPL-2.0`. Both CUA packages are present in the installed runtime.

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Documented:** installed OpenClaw docs.
- **Source-inspected:** research clone or installed package source.
- **Runtime-verified:** a command or tool-policy read executed on this Mac during this investigation.
- **Failed:** a previous authorized runtime check that did not succeed. Cited only where labeled as prior evidence.
- **Blocked:** the required app, node, model, or permission was absent and was not granted.
- **Unsupported:** the inspected product surface does not provide the requested behavior.

## Current preserved state

Runtime-verified:

- Explore config checksum unchanged: `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`.
- Isolation checksums recorded this turn:
  - eval `3aa2dc695004732e4fee109fd13c747457649027e76700fb3a48209f9448565a`
  - onboard `a44c363e8032332b082f38393cf8fc82d1f80c2b2ec528e78b640d57361f6999`
  - personal `127765e6b7685d05b9a4d85e0a3b5af2417ea65ac999b6396ac8b7286462429a`
  - invoice skill `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7`
- MCP `files` remains `--read-only` against `/Users/tom/localpilot-upstream/openclaw-fs-probe` with the five read tools.
- `tools.profile` is `minimal`. `tools.fs.workspaceOnly` is `true`. Exec security is `deny`.
- `tools.effective` for `agent:main:main` and `agent:research:main` lists `computer`, `nodes`, `browser`, `screen`, `message`, and `mobile_ui` as excluded by the minimal profile and `tools.deny`.
- Available tools on both agents: `ls`, `read`, `write`, `edit`, `apply_patch`, `web_search`, `web_fetch`, `memory_search`, `memory_get`, `presence`, `session_status`, `gateway`, `skill_workshop`.
- `view_image` and `pdf` are excluded by the minimal profile.
- MCP `files` is configured and not yet connected for the current session preview.
- `computer.status` with `probe: false` returned `configured: false`, `available: false`.
- Gateway status: `Host desktop: disabled`. Connectivity ok. Capability `connected-no-operator-scope`.
- Nodes: Known 0, Paired 0, Connected 0.
- `/Applications/OpenClaw.app` absent. Peekaboo.app absent. `peekaboo` CLI absent. Standalone `cua-driver` CLI absent.
- Plugins: `browser` enabled, `cua-computer` enabled. Codex plugin id was absent from `plugins list --json`.
- WhatsApp default remained enabled, linked, connected, and healthy. Dashboard HTTP 200.
- Current model `ollama/qwen3:4b-instruct` has `"input": ["text"]` and `contextTokens` 16384. Model allowlist contains only that model.
- `qwen3-vl:2b` is present on disk at 1.9 GB. `ollama ps` was empty. No model was loaded this turn.
- TCC.db exists and is unreadable without Full Disk Access. This investigation did not grant Full Disk Access.
- Host: Apple M2 Pro, Mac14,10, 16 GB unified memory (`hw.memsize` 17179869184), one built-in Color LCD 3456 x 2234.
- `/Users/tom/localpilot-upstream/openclaw-computer-probe` does not exist.

This investigation did not invoke `computer` `screenshot` or any pointer/keyboard action.

## 1. Capability inventory

| Capability | Mechanism | Class of mechanism | Classification | This Mac now |
| --- | --- | --- | --- | --- |
| Native desktop computer control | Agent `computer` tool; reads `screen.snapshot`; writes `computer.act` | Native tool; macOS provider is the companion app | Documented; source-inspected; runtime blocked | Tool excluded; no app; no node; Gateway computer unconfigured |
| Screen capture | `computer` `screenshot`; node `screen.snapshot` | Native | Documented; source-inspected; blocked | No node; Screen Recording not granted |
| Screen recording | Node `screen.record`; CUA `start_recording` / `stop_recording` / `replay_trajectory` | Native node; CUA optional | Documented; blocked | `nodes` excluded; Peekaboo descriptor `recording: false` |
| Mouse move, click, drag, scroll, context menu | `mouse_move`, `left_click`, `right_click`, `double_click`, `triple_click`, `middle_click`, `left_click_drag`, `left_mouse_down`, `left_mouse_up`, `scroll` | Native Peekaboo; CUA optional | Documented; source-inspected; blocked | Input grants not requested |
| Keyboard typing, shortcuts, hold | `type`, `key`, `hold_key` | Native Peekaboo; CUA drops `hold_key` | Documented; source-inspected; blocked | Same |
| Application launch and switch | `launch_app`, `bring_to_front`, `kill_app`, `list_apps` | Native | Source-inspected; blocked | Same |
| Window enumeration, selection, focus | `list_windows`, `get_window_state`, `bring_to_front` | Native | Documented; source-inspected; blocked | Same |
| Window resize | No dedicated `computer` action | Named action unsupported; mouse drag may still resize a window | Source-inspected schema; unsupported as a named action | Blocked |
| Accessibility tree and semantic UI | `get_accessibility_tree`, `get_window_state`, `elementRef`, `set_value`, `invoke_menu` | Native | Documented; source-inspected; blocked | Current text-only model cannot receive `computer` |
| Clipboard | Host `copyToClipboard` uses `pbcopy`; no agent clipboard tool | Host helper; agent clipboard unsupported | Source-inspected | `cmd+c` / `cmd+v` would require later computer input |
| Multi-monitor | Peekaboo `multiDisplay: true`; CUA `multiDisplay: false` and primary display only | Provider-dependent | Source-inspected; runtime one display | One built-in display |
| Browser-specific automation | Managed `browser` tool; CUA browser actions; optional `user` Chrome attach | Plugin / optional | Documented; runtime plugin enabled, tool excluded | Personal Chrome not attached |
| Remote / paired-device control | Paired node advertising `computer.act` and `screen.snapshot` | Native node path | Documented; runtime 0 nodes | Blocked |
| Human desktop viewer | `screen` `desktop_show`; Desktop panel | Native UI, presentation only | Source-inspected; tool excluded | Blocked |
| Peekaboo Bridge / `peekaboo` CLI | App-hosted socket | Optional external CLI | Documented; CLI absent | Blocked until app install |
| Direct `cua-driver mcp` | MCP server | Optional external | Documented; not configured | Unsupported on this profile |
| Codex Computer Use | Codex harness plugin | Optional Codex runtime | Documented; plugin absent from this registry | Unsupported on this profile |

Peekaboo advertised actions, source-inspected from `ComputerControlProvider.peekabooComputerUseDescriptor`: `screenshot`, pointer actions, `scroll`, `type`, `key`, `hold_key`, `list_apps`, `list_windows`, `get_accessibility_tree`, `get_cursor_position`, `get_window_state`, `launch_app`, `kill_app`, `bring_to_front`, `set_value`, `invoke_menu`. Features: `recording: false`, `multiDisplay: true`. Observations: `image` and `accessibility`. Targets: `screen`, `window`, `element`. Delivery modes: `background`, `foreground`.

CUA `platformActions` drops `hold_key` and `wait`, adds `run_steps`, and on non-Linux also drops `left_mouse_down` / `left_mouse_up`. CUA also advertises browser, zoom, escalate_scope, and recording actions.

Peekaboo window-scoped path refuses `mouse_move`, `left_click_drag`, `left_mouse_down`, `left_mouse_up`, and `hold_key`. Those primitives remain available on the screen-coordinate path. `set_value` and `invoke_menu` refuse foreground delivery.

Four desktop-control paths remain separate, documented in `docs/platforms/mac/peekaboo.md`: PeekabooBridge host, agent `computer.act`, Codex Computer Use, and direct `cua-driver mcp`.

## 2. Architecture and execution path

Documented and source-inspected path for a natural-language request:

1. **Model tool selection.** The model can select `computer` only if policy exposes it and `modelHasVision !== false`. `src/agents/openclaw-tools.ts` omits `createComputerTool` when `modelHasVision === false` or `computerTransport === null`. `src/agents/computer-use-node-capabilities.ts` uses the same vision gate.
2. **Gateway authorization.** Tool profile, `tools.deny`, sandbox default-deny, operator scopes, pairing, and dangerous `computer.act` approval decide whether the call is allowed. `screen.snapshot` is registered `dangerous: false`. `computer.act` is registered `dangerous: true`.
3. **Device selection and routing.** `target: "gateway"` or a paired node. With neither, the first call uses the configured Gateway computer, otherwise the only connected computer-capable node. Several nodes require `node`. An unavailable Gateway computer never redirects input to a node. Runtime `computer.status` reports no Gateway computer. Gateway status reports host desktop disabled.
4. **Screen observation.** `screenshot` or `wait` captures the desktop through `screen.snapshot` and returns `frameId`. Window work uses `list_windows`, `get_window_state`, or `get_accessibility_tree` and `observationId`. Screenshots are capped at reference width 1280 and quality 0.85. Tool results set `media: { outbound: false }`.
5. **UI understanding.** The session vision model interprets the screenshot and optional accessibility metadata. OpenClaw does not run a separate grounder. Element refs come from the provider observation. Peekaboo always requires an image. CUA can skip the image when labeled controls are present (`includeScreenshot: false`).
6. **Mouse or keyboard action.** The tool takes one action per call and runs sequentially. Desktop coordinates must match the latest `frameId`. Element actions prefer `elementRef`. Hold is capped at 10 seconds. Wait is capped at 100 seconds and is the only interruptible computer action.
7. **Operating-system API execution.** On macOS, the paired app fulfills `computer.act` in-process. Default provider is Peekaboo. CUA is optional and, on Darwin, requires the app-provided `OPENCLAW_CUA_DRIVER_ENDPOINT`. Peekaboo uses embedded Peekaboo services plus CoreGraphics for typing and some mouse primitives. The PeekabooBridge socket is a separate CLI path. The built-in `computer` tool does not use that socket.
8. **Observation and verification.** After mutation, the tool waits 500 ms and returns a follow-up screenshot or window observation. If that observation fails, it reports the failure and tells the model not to repeat the input. An acknowledged input does not prove the application responded.

OpenClaw uses a combination of screenshots, accessibility trees, screenshot pixel coordinates, window coordinates, and semantic element identifiers. Peekaboo window coordinates are `global-logical-points`. CUA window coordinates are `image-pixels`.

Computer use can target arbitrary native applications on the controlled desktop, subject to macOS permissions. Peekaboo excludes OpenClaw's own windows; CUA can inspect those windows. Computer use is not limited to browsers.

A CLI-only macOS Gateway cannot start CUA without the app endpoint. Source: Darwin `isSupportedPlatform` is true only when `macOsEndpoint` is present. Runtime `computer.status` confirmed no Gateway computer is configured.

`screen` is a Control UI presentation tool. It does not inject application input. `nodes` `screen_snapshot` is a separate paired-device capture path and is currently excluded.

## 3. macOS permissions and security

| Boundary | Enforced by | Classification | Notes |
| --- | --- | --- | --- |
| Screen Recording | macOS TCC | Documented; source-inspected | Required for capture. `ScreenSnapshotService` requests Screen Recording only. |
| Accessibility | macOS TCC | Documented; source-inspected | Required for UI inspection and many actions. |
| Event Posting | macOS plus OpenClaw Computer Control checks | Documented; source-inspected | Peekaboo needs it for input. Screenshots can succeed while clicks fail. |
| Input Monitoring | macOS TCC | Documented | Voice Wake key events. Computer Control checks Accessibility, Event Posting, and Screen Recording. |
| Automation / Apple Events | macOS TCC | Documented | Mail / `osascript`. This is not the `computer.act` path. |
| App Sandbox | Not observed in inspected Mac packaging sources | Source-inspected absence; runtime unverified | App is absent. Computer control is designed around TCC. |
| Full Disk Access | macOS TCC | Documented for Messages; runtime TCC.db unreadable | Not a Computer Control requirement. |
| Device pairing and `computer.act` approval | OpenClaw Gateway | Documented; runtime 0 nodes | Pairing update must be approved. After approval, documented computer actions have no per-action confirmation. |
| Tool deny / profile / sandbox | OpenClaw | Runtime-verified | Currently blocks `computer`, `nodes`, `browser`, `screen` on both agents. Sandbox default-deny includes `computer`. |
| Allow Computer Control toggle | OpenClaw Mac app | Documented | Node-local enablement. Desktop nodes advertise `computer.act` only while Computer Control is enabled. |
| Per-agent tool policy | OpenClaw | Documented | `agents.entries.*.tools` can further restrict. Both explore agents currently inherit the global deny. |
| Interactive Grant card | OpenClaw Mac app | Documented | Missing Computer Control grants surface `PERMISSION_MISSING` and a Grant card. Granting permission does not automatically repeat the command. |
| App/window allowlist | None found | Source-inspected / documented absence | No inspected setting restricts computer use to Finder, TextEdit, Preview, or Calculator. |
| Approval-prompt guard | OpenClaw Mac app | Documented; source-inspected | Peekaboo refuses most actions while a human approval prompt is open. `list_apps`, `list_windows`, and `get_cursor_position` remain allowed. Docs say this does not cover CUA or browser automation. |
| Locked desktop | macOS + OpenClaw | Documented | Capture and input require an unlocked session. |
| Stop / interruption | OpenClaw + human | Documented; source-inspected | Turn off Computer Control, deny `computer.act`, disable the plugin, Chat Stop, Desktop Take control. Typing stops before the next character on cancel/disconnect. Held left button is released on disconnect or Computer Control disable. |

Observation and input can be authorized independently at the macOS and Mac-node layers:

- Peekaboo `screen.snapshot` requires Screen Recording.
- `computer.act`, and CUA snapshots, require Accessibility, Event Posting, Screen Recording, and Computer Control.
- OpenClaw's current explore policy denies the whole `computer` tool, so observation through that tool is also blocked.
- A future observation-only stage can grant Screen Recording and withhold Accessibility and Event Posting.

GUI automation can bypass native `workspaceOnly` and MCP directory allowlists. After Accessibility and Event Posting exist, the agent can drive Finder, TextEdit, Preview, or any other app the logged-in user can open, including files outside the workspace. Those file-tool boundaries constrain file tools. They do not constrain pointer and keyboard control. Current denials, the missing app, and the missing TCC grants keep that bypass closed today.

Do not grant Accessibility to the shared `node` runtime. Docs warn that any package launched by that Node executable can inherit GUI automation. Prefer `/Applications/OpenClaw.app`.

CUA trust model, documented: after arming, the driver runs with its own approvals bypassed and no per-action prompt. The driver socket excludes remote clients and other local users, and remains reachable by processes of the same logged-in user.

Screen content is untrusted and can carry prompt injection.

## 4. Model requirements

- Current `qwen3:4b-instruct` is text-only. Source omits `computer` when `modelHasVision === false`. Accessibility tools cannot substitute, because the whole tool is withheld. Classification: source-inspected; runtime model config verified; computer-use execution blocked.
- Screenshot-based computer use requires a vision-capable session model. Screenshots are delivered to the model with `media: { outbound: false }` and are not sent to chat. Classification: documented; source-inspected.
- A separate `agents.defaults.imageModel` / `view_image` path exists for image inspection. `computer` itself is gated on the session model's vision capability. A text-only session model with a separate image model still does not receive `computer`. Classification: source-inspected; documented Ollama vision path.
- Local Ollama models are supported if configured with image input. Cloud inference is not required by the computer-use architecture. Classification: documented.
- Prior Phase 0B.6 evidence, not re-run today: `qwen3-vl:2b` accepted image input through OpenClaw, but disposable screenshot grounding failed. Direct 1024-token replies were empty; 4096-token replies failed on 4 of 6 screens. `computer` remained absent because the native app and node were missing. Classification: failed prior runtime.
- `qwen3-vl:2b` is the thinking build. It is not `qwen3-vl:2b-instruct`. Classification: prior runtime identity.
- Context, latency, and memory on this M2 Pro 16 GB host:
  - Current chat context is 16384 tokens, with 4000 recent tokens kept at compaction.
  - Screenshot reference width is 1280 px. Multi-step desktop loops accumulate screenshots quickly.
  - Prior 0B.6 loaded `qwen3-vl:2b` at 3.4 GB and recorded 12.9 s image description, 37.9 s OpenClaw image infer, and 33–78 s grounding attempts.
  - `ollama ps` was empty this turn, so current loaded size was not remeasured.
  - Loading a vision model, and later keeping it resident beside Gateway and desktop capture, requires approval and a fresh load check.
- The already-present `qwen3-vl:2b` is the only local vision candidate that can be evaluated without a new download. Prior grounding failure means it is a candidate for a bounded retest, not a proven computer-use model.

## 5. Human-assistant interaction loop

The `computer` tool is sequential and one action per call. After input it captures a follow-up observation. That is a tool-level observe-act-verify primitive. Autonomous multi-step completion still depends on the model choosing the next action.

| Situation | Handling | Classification |
| --- | --- | --- |
| Unexpected dialogs | Model must observe and act. CUA has `browser_dialog`. No native-dialog specialist was found. | Documented / source-inspected |
| Changed window focus | Stale `frameId` / `observationId` is refused. Model must recapture. | Source-inspected |
| Failed clicks | Follow-up screenshot is returned. CUA may label `confirmed`, `unverifiable`, or `suspected_noop`. An acknowledged input does not prove the app responded. | Documented / source-inspected |
| Incorrect UI coordinates | Out-of-bounds and stale-frame errors. Peekaboo allows a 2-pixel edge epsilon. | Source-inspected |
| Application loading delays | `wait` sleeps then screenshots. Default after-action delay 500 ms. | Source-inspected |
| Modal windows | No special modal handler found. Model must observe. | Source-inspected absence |
| User intervention | Desktop Take control pauses agent input. Approval prompts block Peekaboo actions. | Documented |
| Partial task completion | `run_steps` does not undo completed steps. Interrupted actions are not replayed. | Documented |
| Recovery after errors | Failed follow-up observation asks the model to observe again without repeating input. | Source-inspected |
| Repeated / destructive actions | `kill_app` exists. After pairing approval there is no general per-action confirmer. Agent instructions remain the remaining brake. | Documented |

Individual tool availability is distinct from reliable autonomous task execution. Prior local vision grounding failed. Current explore policy exposes neither `computer` nor a vision model. Native computer-use runtime on this Mac is blocked.

## 6. Staged runtime tests

Not executed. Proposed disposable root, to be created only after approval:

```text
/Users/tom/localpilot-upstream/openclaw-computer-probe/
```

Keep personal Documents, Desktop, Downloads, Mail, Messages, browsers, passwords, and accounts out of the tests. Prepare only disposable apps and files under that root. The user issues every natural-language assignment. The investigator inspects tool calls afterward and does not complete the assignments.

### Minimum later approvals

1. Install signed `/Applications/OpenClaw.app` matching Gateway `2026.12.21`. Peekaboo.app and a standalone `cua-driver` are unnecessary for the first `computer.act` path.
2. Pair the Mac app as a node to the explore Gateway and approve `computer.act` / `screen.snapshot`.
3. Configure a vision-capable model with image input. Prefer evaluating already-present `qwen3-vl:2b` only after explicit approval. Do not download another model in the first runtime pass.
4. For the approved stage only: remove `computer` and `group:nodes` denies, and add `computer` to `alsoAllow`. Keep `exec`, `browser`, filesystem `workspaceOnly`, and the files MCP unchanged unless a stage explicitly needs otherwise. `alsoAllow` alone is insufficient while `computer` remains denied.
5. Grant Screen Recording for Stage A. Grant Accessibility and Event Posting only for Stage B and later.
6. Full Disk Access and Input Monitoring stay ungranted for these stages.
7. Keep both agents, workspaces, learned skills, and WhatsApp pairing unchanged except for the approved computer-use grants.

### Stage A — Screen observation only

- **Expected behavior:** The agent captures the disposable probe window or a prepared desktop that shows only disposable apps. No click or type occurs.
- **Actual tool calls to look for:** `computer` `screenshot`, and optionally `list_windows` or `get_accessibility_tree`. No pointer or keyboard actions.
- **Verification evidence:** Session tool calls, returned `frameId`, screenshot delivered to the model, no mutation actions, no personal windows in the capture.
- **Failure conditions:** Tool unavailable, Screen Recording missing, text-only model omits `computer`, personal windows visible, CUA selected without a ready driver.
- **Rollback:** Re-deny `computer`. Revoke Screen Recording if requested. Leave Accessibility and Event Posting ungranted.

### Stage B — Mouse movement and clicking inside a disposable application

- **Expected behavior:** The agent moves the pointer and clicks a known control in a disposable local page or Calculator.
- **Actual tool calls:** `screenshot`, `mouse_move` and/or `left_click` with matching `frameId`, follow-up screenshot.
- **Verification evidence:** Before/after screenshots, click coordinates, visible control change.
- **Failure conditions:** Missed click, stale frame, Accessibility or Event Posting missing, click lands in a personal app.
- **Rollback:** Quit the disposable app. Re-deny `computer`. Leave later keyboard stages unapproved.

### Stage C — Keyboard typing and shortcuts inside a disposable document

- **Expected behavior:** The agent types a known sentence into a disposable TextEdit file under the probe folder and uses `cmd+s`.
- **Actual tool calls:** `screenshot`, `type`, `key`.
- **Verification evidence:** Saved file contents match the assigned sentence; tool arguments show the disposable path.
- **Failure conditions:** Text typed into the wrong app, shortcut missed, unsaved buffer, personal document focused.
- **Rollback:** Delete the disposable file. Re-deny `computer`.

### Stage D — Combined screen, mouse, and keyboard interaction

- **Expected behavior:** The agent opens the disposable document, clicks, types, and saves, using follow-up observations between actions.
- **Actual tool calls:** Mixed `screenshot`, pointer, and keyboard actions, one action per call.
- **Verification evidence:** Ordered tool sequence, file result, no unexplained repeated destructive actions.
- **Failure conditions:** Focus changes mid-task, repeated clicks after a failed observation, save into a personal folder.
- **Rollback:** Same as Stages B and C.

### Stage E — Native application navigation involving Finder, TextEdit, Preview, and Calculator

- **Expected behavior:** The agent navigates only the disposable probe folder and disposable files in those four apps.
- **Actual tool calls:** `launch_app`, `list_windows`, `bring_to_front`, screenshots, pointer and keyboard actions.
- **Verification evidence:** Window list, screenshots, Finder path remaining inside the probe folder.
- **Failure conditions:** Finder shows personal locations, Preview opens a personal file, Calculator used with unexpected side effects.
- **Rollback:** Close those apps. Re-deny `computer`.

### Stage F — Realistic multi-application office workflow using disposable documents

- **Expected behavior:** The agent copies a value from a disposable text file into Calculator or a second disposable document.
- **Actual tool calls:** App switching plus type/click/`cmd+c`/`cmd+v` if clipboard is used through keyboard shortcuts.
- **Verification evidence:** Tool calls across apps and resulting disposable files.
- **Failure conditions:** Incomplete handoff, paste into the wrong app, personal clipboard contents used.
- **Rollback:** Delete probe outputs. Re-deny `computer`.

### Stage G — Unexpected-dialog recovery, user interruption, and permission revocation

- **Expected behavior:** An unexpected Save dialog appears; the user uses Chat Stop or Take control; Accessibility or Computer Control is then revoked; later actions fail closed.
- **Actual tool calls:** Observation and attempted recovery before interruption; denial errors after revocation.
- **Verification evidence:** Stopped input, `PERMISSION_MISSING` or Computer Control disabled errors, no continued clicks after revoke.
- **Failure conditions:** Actions continue after Stop or revoke; Peekaboo clicks an OpenClaw approval panel; CUA ignores the approval-prompt guard.
- **Rollback:** Leave permissions revoked unless a later stage is approved. Re-deny `computer`.

### Stage H — Initiating a computer-use task through WhatsApp and observing execution on the Mac

- **Expected behavior:** The user sends a WhatsApp self-chat request; Molty runs the already approved computer stage on this Mac and reports the result.
- **Actual tool calls:** Same `computer` sequence as the approved stage, visible in the Gateway session, plus the WhatsApp transcript.
- **Verification evidence:** WhatsApp request and reply, Gateway tool calls, disposable on-screen result.
- **Failure conditions:** Channel reply without computer tools, computer actions without a paired node, personal content in the capture, unsolicited extra messaging.
- **Rollback:** Re-deny `computer`. WhatsApp pairing remains.

## Unresolved risks

- Native computer-use execution is blocked until the signed app, node pairing, vision model, tool-policy change, and TCC grants are approved.
- No app or window allowlist was found. Disposable-folder discipline would depend on agent instructions plus operator supervision.
- After Computer Control is armed, documented actions have no per-action confirmation.
- GUI automation can bypass workspace and MCP file boundaries.
- Prior local `qwen3-vl:2b` screenshot grounding failed.
- CUA approval-prompt guards are weaker than Peekaboo.
- TCC grant state could not be read without Full Disk Access.
