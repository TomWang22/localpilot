# OpenClaw computer-use investigation

**Phase:** 0B.4 source, installed-release, and documentation research.  
**Pinned target:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Runtime in this phase:** none. Desktop permissions were not granted. No screenshot was captured. No model was loaded.  
**Classifications:** 1 documentation, 2 source, 3 installed availability, 4 runtime, 5 end-to-end, 6 failed, 7 blocked, 8 not investigated.

## Conclusion

OpenClaw documents and implements a real desktop-control stack. The stack is not the same thing as local multimodal execution.

Computer use needs a vision-capable model, tool-policy exposure, a platform provider, and operating-system permission. After authorization, documented computer actions do not ask for approval one by one. Model observation is on-demand screenshot and window inspection. A human Desktop panel can stream the screen. Continuous model awareness of the live desktop was not found.

The current evaluation host has OpenClaw CLI files for computer use, including the CUA plugin and `@trycua/cua-driver` 0.37.0. It does not have `/Applications/OpenClaw.app`. Phase 0B.3 models `llama3.2:1b` and `llama3.2:3b` were recorded as completion and tools models. Computer use with those text models is blocked by the vision gate in source.

## Separate desktop-control paths

Pinned `docs/platforms/mac/peekaboo.md` keeps four paths separate:

| Path | Role | Classification |
| --- | --- | --- |
| Peekaboo Bridge | OpenClaw.app hosts a local socket so the `peekaboo` CLI can reuse the app’s macOS permissions | 1, 2 |
| Agent `computer` / `computer.act` | Gateway agent sees and controls a desktop through one tool | 1, 2, 3 |
| Codex Computer Use | Codex-mode agent uses Codex’s own MCP plugin | 1, 2 |
| Direct `cua-driver mcp` | CUA driver registered as a normal MCP server | 1 |

These paths are not interchangeable. Peekaboo Bridge does not install Codex Computer Use. Agent `computer.act` on macOS uses in-process Peekaboo automation services, not the PeekabooBridge socket.

## Requirements and dependency class

| Requirement | Source | Classification | Cloud / local implication |
| --- | --- | --- | --- |
| Vision-capable agent model | `docs/nodes/computer-use.md`; `src/agents/openclaw-tools.ts` lines 522–528 omit `computer` when `modelHasVision === false` | 1, 2 | A text-only local model cannot drive this tool. A cloud vision model is sufficient for the gate and is not required if a local vision model is configured |
| Tool policy exposes `computer` | Computer-use docs; `coding` profile excludes it | 1 | Configuration, not a cloud service |
| macOS Allow Computer Control, Accessibility, Screen Recording, Event Posting | Computer-use and `docs/platforms/mac/permissions.md` | 1 | Native companion and OS permission |
| Windows/Linux `cua-computer` | Docs and plugin | 1, 2, 3 | Native driver; experimental on those platforms |
| Paired node advertising `computer.act` and `screen.snapshot` | Computer-use docs | 1 | Needed for remote/node desktops |
| Codex Computer Use | Codex docs | 1 | Codex runtime; OpenClaw does not proxy those actions |
| Browser CUA actions | Computer-use docs | 1 | Separate from the managed `browser` plugin |

A computer-control plugin on disk does not prove that the current local model can see the screen.

## Native `computer` tool

`src/agents/tools/computer-tool.ts` `createComputerTool` builds the agent tool. Documented actions include:

- `screenshot`
- pointer: click variants, `mouse_move`, `left_click_drag`, mouse down/up
- `scroll`
- keyboard: `type`, `key`, `hold_key`
- `wait`, then a screenshot
- optional window/element actions such as `list_windows`, `get_accessibility_tree`, `launch_app`, `set_value`
- optional CUA browser and recording actions

Classification: 1 and 2. Installed dist contains `computer-tool` artifacts and `plugin-sdk/computer-use`. Classification 3.

`src/agents/tools/computer-tool-schema.ts` sets `COMPUTER_TOOL_ACTIONS` to the V1 action list. Window, browser, recording, and `run_steps` actions appear only when the selected provider advertises them. Classification: 2.

The tool takes one action per call. Screen coordinates are pixels in the most recent screenshot and must include its `frameId`. A display change blocks the action. Classification: 1.

Computer screenshots are marked `media: { outbound: false }` in `src/agents/tools/computer-tool.ts`. Classification: 2.

`screen.snapshot` is registered as `dangerous: false` and `computer.act` as `dangerous: true` in `src/plugins/computer-use-registration.ts`. Classification: 2.

Sandbox default deny in `src/agents/sandbox/constants.ts` includes `computer`. Classification: 2.

## Screenshot size

`src/agents/tools/computer-tool-shared.ts`:

- `COMPUTER_REF_WIDTH = 1280`
- `SCREENSHOT_QUALITY = 0.85`

`createComputerTool` sets `referenceWidth` to `Math.min(COMPUTER_REF_WIDTH, configuredLimits.maxDimensionPx ?? DEFAULT_IMAGE_MAX_DIMENSION_PX)`. Classification: 2.

Public issue [#205064](https://github.com/openclaw/openclaw/issues/205064) reports that raising general image settings does not lift this 1280 px cap. That issue is a public report plus later source confirmation by reviewers. LocalPilot did not runtime-verify the delivered bitmap size.

## CUA Computer plugin

`extensions/cua-computer/openclaw.plugin.json`:

- id `cua-computer`
- `enabledByDefault: true`
- experimental CUA Driver control for macOS, Windows, and Linux node hosts

Classification: 2 and 3. Installed `dist/extensions/cua-computer` is present. Phase 0B.1 Control UI listed CUA Computer as Enabled. Classification 4 for plugin presence only.

Source `extensions/cua-computer/index.ts` returns early on non-Darwin platforms unless `plugins.entries["cua-computer"].enabled === true`. The plugin manifest still says `enabledByDefault: true`. Windows/Linux registration therefore needs an explicit enable even though the manifest default looks on. Classification: 2.

On Darwin, `extensions/cua-computer/src/commands.ts` requires the app-provided `OPENCLAW_CUA_DRIVER_ENDPOINT`. A CLI-only macOS Gateway without that endpoint cannot start the CUA driver. Classification: 2.

CUA source advertises `features: { recording: true, agentCursor: false, multiDisplay: false }`, rejects non-primary `screenIndex`, and rejects `hold_key`. Classification: 2.

`platformActions` in `extensions/cua-computer/src/driver-result.ts` also drops `wait`, exposes `left_mouse_down` and `left_mouse_up` only on Linux, and adds `run_steps`. Classification: 2.

On Darwin, CUA driver artifact verification is `not-applicable`. macOS uses the app-owned driver rather than the Linux/Windows artifact files. Installed `@trycua/cua-driver-darwin-arm64` native libraries are present. Classification: 2 and 3.

CUA maps driver effects to labels including `confirmed`, `unverifiable`, and `suspected_noop`. Classification: 2.

`computer.act` is registered as a dangerous node command in `src/plugins/computer-use-registration.ts`. Classification: 2.

Windows/Linux CUA docs limit control to the primary display and omit some hold/modifier actions. Classification: 1.

Installed `@trycua/cua-driver` version 0.37.0 declares MIT. Classification: 3 for package presence. Driver execution 8.

## Peekaboo and the macOS companion

Peekaboo Bridge requires the macOS app and Computer Control. Classification: 1.

Source `PeekabooBridgeHostCoordinator` allowlists client bundle id `boo.peekaboo.peekaboo`, keeps snapshots for 600 seconds, and caps stored snapshots at 50. Classification: 2.

`ComputerControlProvider.current` returns Peekaboo unless CUA is selected and available. The Peekaboo descriptor advertises `multiDisplay: true`. Classification: 2.

`ApprovalPromptState.checkComputerAction` refuses computer actions while a human approval prompt is open. Lock detection reads `CGSSessionScreenIsLocked`. Classification: 2. Runtime confirmation that captures omit the approval panel is 8.

`apps/macos` exists in the pinned checkout. Classification: 2. The npm package does not include `apps/`. Classification: 3.

This host has no `/Applications/OpenClaw.app`. Native companion runtime is 8, and permission grants are 7 under the current authorization boundary.

Pinned permissions docs state that TCC grants bind to signature, bundle identifier, and path. Ad-hoc signed builds do not persist permissions. Classification: 1.

Public issue [#940](https://github.com/openclaw/openclaw/issues/940) is an old Clawdbot-era report that a background Gateway could not inherit interactive Peekaboo permissions. It is historical context, not a pinned-release runtime result.

## Codex-native computer use

`docs/plugins/codex-computer-use.md` describes a Codex-native macOS MCP plugin. OpenClaw finds or installs it; Codex owns the tool calls. Classification: 1 and 2 for in-tree `extensions/codex`.

The installed core package has no `dist/extensions/codex` directory. Classification: 3 absent.

Codex docs list `autoInstall` default `false`. Classification: 1.

This path depends on a Codex runtime. It is outside the current local-text evaluation.

## Browser automation

`extensions/browser/openclaw.plugin.json` enables the browser plugin by default and registers the `browser` tool. Classification: 2 and 3.

Docs describe a dedicated Chromium profile isolated from the personal browser, plus an optional attach path to a signed-in Chrome session. Classification: 1.

Installed Playwright-core is 1.66.0, Apache-2.0. Installed `chrome-devtools-mcp` is 1.12.0. Classification: 3.

Browser source `extensions/browser/src/browser/vision.ts` can describe a screenshot through media understanding so a text-only assistant can reason about the page. That fallback still depends on a configured image-understanding model. Classification: 2. Runtime 8.

Phase 0B.1 observed the Browser plugin as Disabled in the evaluation Control UI. Browser runtime remains 8. Personal profiles were not used.

CUA also documents its own browser actions and a separate Chromium profile. That is a second browser path.

## Observation frequency and streaming

Model screenshots are taken when the agent calls `screenshot` or after some input actions. Classification: 1 and 2.

Human observation uses Gateway desktop streaming under `src/gateway/desktop/`. Computer-use docs describe a Desktop panel and mobile `desktop_show`. Classification: 1 and 2.

Human desktop observation uses `/desktop/observe` in `src/gateway/desktop/observe-bridge.ts`. The observe token TTL is 60 seconds. RPC methods `desktop.observe` and `worker.desktop.observe` require `operator.admin`. Classification: 2.

Logbook is an optional plugin, `enabledByDefault: false`, that periodically snapshots a paired node into a work journal. Default capture interval in `extensions/logbook/src/config.ts` is 30 seconds. Classification: 1, 2, 3.

Logbook docs and source require a Codex structured vision provider for analysis. `extensions/logbook/src/service.ts` sets `STRUCTURED_MEDIA_PROVIDER = "codex"`. Classification: 1 and 2. The installed core package has no `dist/extensions/codex` directory, so Logbook analysis is not available from the core install alone.

No source or doc inspected here described a continuous screenshot stream into the model context.

## Accessibility, monitors, and scaling

Docs prefer `elementRef` for accessibility elements and distinguish CUA image pixels from Peekaboo global logical points. Classification: 1.

Docs require a fresh screenshot after a display change and reject a mismatched `screenIndex`. Classification: 1.

Windows/Linux CUA primary-display limit is documented and source-verified. Peekaboo is documented and implemented as multi-display capable. Classification: 1 and 2.

After a mutating computer action, the tool waits `AFTER_ACTION_SCREENSHOT_DELAY_MS = 500` and recaptures. Classification: 2.

Retina scaling behavior was not runtime-tested. Classification: 8. The npm package does not include the macOS companion sources.

## Native applications versus web applications

Native applications are the computer-use path. Web applications can use the managed browser, CUA browser actions, or desktop control of a visible browser window. Classification: 1.

The managed browser is isolated from the user’s personal profile unless the operator chooses an existing-session attach. Classification: 1.

## Locking, permission revocation, and interruption

Computer-use safety docs: on macOS, capture and input require an unlocked desktop. Lock, logout, or unknown lock state ends the execution. Classification: 1.

Permissions docs: missing permission stops with `PERMISSION_MISSING`. Classification: 1.

Take control pauses ordinary agent input. The agent can still observe. Interrupted actions are not replayed. Classification: 1.

These interruption and lock behaviors are 8 at runtime.

## Approval model

Computer-use authorization docs: once approved, `computer.act` stays available with no expiry and no per-action confirmation. The same page says no `gateway.nodes.commands.allow` entry is needed. Classification: 1.

Pinned `docs/nodes/command-policy.md` lists `computer.act` in the macOS, Windows, and Linux default tables, and says `screen.snapshot` is not in that short default table. `screen.snapshot` becomes available after a pairing approval that declares it. Classification: 1. Source places both `computer.act` and `screen.snapshot` in desktop command groups. Classification: 2.

CUA trust-model docs: the driver runs unrestricted after the operator enables computer use. Classification: 1.

Exec approvals are a separate host-command guardrail. Combining ask-mode exec with unrestricted computer use is warned against. Classification: 1.

This differs from LocalPilot requirement PR-017 / SR-002, which keep consequential-action approval outside the model.

## Visual action verification

Docs say an acknowledged input does not prove the application responded, and the agent should check the visible change. Input can return a new observation or “screen unchanged since previous frame.” Classification: 1.

Source recaptures after 500 ms. CUA effect labels can report `unverifiable` or `suspected_noop`. Classification: 2.

Public issue [#211219](https://github.com/openclaw/openclaw/issues/211219) reports unreliable targeting with a local Gemma 4 E4B model on Windows. A maintainer closed it after a coordinate-mixing fix and attributed remaining misses to the small local model. LocalPilot did not reproduce that report. Classification: public issue, not 4 or 5.

## Public issue on text-only models

Issue [#202433](https://github.com/openclaw/openclaw/issues/202433) reports that a text-only model silently omitted `computer`. Later comments say preview filtering was partly repaired and the missing image-input explanation remained open. Pinned source already omits the tool when `modelHasVision === false`. LocalPilot did not runtime-verify the current diagnostic text.

## Packaged documentation gap

The installed package includes `docs/nodes/computer-use.md`, `docs/platforms/mac/peekaboo.md`, `docs/plugins/codex-computer-use.md`, `docs/plugins/logbook.md`, and `docs/tools/browser.md`. It does not include generated `docs/plugins/reference/cua-computer.md` or `docs/plugins/reference/browser.md`. Classification: 3.

## What this phase did not do

- No Screen Recording or Accessibility grant
- No OpenClaw.app install
- No screenshot
- No mouse or keyboard action
- No browser launch
- No vision-model download or load
- No Codex runtime

Computer use runtime classifications are therefore 7 or 8, not 4, 5, or 6.

## Unresolved questions

- Does the pinned macOS CLI-only Gateway expose any computer provider without OpenClaw.app?
- After a vision model is approved, does the 1280 px JPEG cap leave office UI text readable on this display?
- Can LocalPilot wrap OpenClaw computer use and still enforce per-action approval outside the model?
- Do Windows Hub and Linux companion apps meet the same observation contract as the macOS app?
