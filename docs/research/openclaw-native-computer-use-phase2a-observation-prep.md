# OpenClaw native computer use — Phase 2A observation preparation

**Status:** Phase 2A preparation recorded 2026-12-27 America/New_York. Screen Recording, Accessibility, and Event Posting remain ungranted. Agent `computer` tools remain denied. `qwen3-vl:2b` remains unloaded. No agent screenshot or visual assignment was executed.  
**Target:** OpenClaw `2026.12.21`, research clone and app commit `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Config checksum remained `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`.  
**App:** `/Applications/OpenClaw.app`, PID `67876`, `--attach-only`.

This record covers OpenClaw only. It does not implement LocalPilot. It does not complete Molty or Clawrence assignments.

## Evidence labels

- **Documented:** installed OpenClaw docs.
- **Source-inspected:** research clone or installed app source.
- **Runtime-verified:** a command or UI inspection executed on this Mac during this phase.
- **Blocked:** a required grant, policy change, or model switch was withheld on purpose.

## Gateway, node, and capabilities

Runtime-verified:

- Explore Gateway PID `26105` still listens on `127.0.0.1:18792`. Nothing listens on `18789`.
- `openclaw-mac status --json`: primary `local`, connection `connected`, URL `ws://127.0.0.1:18792`.
- Dashboard identity: **Owner: This Mac, primary, Connected**.
- Settings → Gateway: **Connected · 127.0.0.1:18792 · Token**.
- Nodes: Known 1, Paired 1, Connected 1. Name `MacBook Pro (4)`. Device ID `e7cf290eb170c7dd1651c16e7fa5604ce60ba38fd7907bef9605d27e8cb79da2`. Status `paired · connected`. Approval `approved`, UI text `auto-paired`.
- Devices CLI still lists two paired devices: `MacBook Pro (4)` and `openclaw-control-ui`. The Devices page also shows a connected **Computer running OpenClaw** row labeled `Mac-208.lan`. Current hostnames are `MacBook-Pro-4` and `Mac-282.lan`.
- Node caps include `computer` and `screen`. Commands include `computer.act` and `screen.snapshot`.
- Node perms: `accessibility=no`, `screenRecording=no`, `eventPosting=no`, `computerControl=yes`, `canvas=yes`.
- `computer.status` with `probe: false`: `configured: false`, `available: false`. Host desktop remains disabled.
- WhatsApp default remained enabled, linked, connected, and healthy.
- Both agents remain Molty (`main`) and Clawrence (`research`). Model remains `ollama/qwen3:4b-instruct`.
- Isolation checksums stayed unchanged for explore, eval, onboard, personal, and the invoice skill.

## Native Computer Control settings

Runtime-verified from Settings → This Mac:

| Control | Observed state |
| --- | --- |
| Allow computer control | On |
| Computer control provider | Peekaboo |
| Enable Peekaboo Bridge | On |
| Desktop sharing | On |
| Launch at login | Off |
| Keep OpenClaw running when the app is closed | Off, disabled |
| Allow camera | Off |
| Allow Canvas | On |

`defaults read ai.openclaw.mac openclaw.computerControlProvider` was unset. Source default is Peekaboo. Peekaboo `bridge.sock` is present.

Runtime-verified from Settings → Permissions. No **Grant…** button was clicked.

| Permission | UI status |
| --- | --- |
| Accessibility | Not granted |
| Screen Recording | Not granted |
| Event Posting | Not granted |
| Notifications, Microphone, Camera, Speech Recognition, Location | Not determined |
| Location access | Off |

## Observation versus input

Source-inspected:

- The agent `computer` tool takes screenshots with node command `screen.snapshot` in `computer-tool-node.ts` `captureScreenshot`.
- `wait` sleeps locally, then captures a screenshot.
- Pointer, keyboard, and window actions go through `computer.act`.
- A node is computer-capable only when it is connected and advertises both `computer.act` and `screen.snapshot` (`isEligibleComputerNode`).
- Peekaboo `screen.snapshot` requires Screen Recording only (`MacNodeRuntime.swift`). `computer.act` also requires Accessibility, Event Posting, and Computer Control.
- If the provider were CUA, screenshot admission would also require Accessibility and Event Posting. Keep Peekaboo for observation-only.
- The exposed V1 `computer` actions still include click, type, and key. Tool policy cannot expose `screenshot` alone.
- The current text-only model omits `computer` when `modelHasVision === false`.

Documented: `gateway.nodes.commands.deny` always wins. Denying `computer.act` would make the node ineligible for the `computer` tool, so that deny is not part of the observation-only proposal.

## Disposable visual environment

Runtime-verified. Native windows are open from `/Users/tom/localpilot-upstream/openclaw-computer-probe/visual/ProbeWindows` PID `70677`.

Window `OpenClaw Computer Probe` shows:

- Banner `OPENCLAW COMPUTER PROBE`
- `Status: READY`
- `Clicks: 0`
- Shapes `CIRCLE-RED`, `SQUARE-BLUE`, `TRIANGLE-GOLD`
- Receipt ID `WR-4419`
- Invoice total `$186.40`
- Empty observer note
- Buttons `Confirm receipt`, `Match invoice`, `Reset probe`
- Footer `PROBE-VISUAL-01`

Window `PROBE-WINDOW-02` shows:

- Banner `OPENCLAW WINDOW CONTENTS`
- `Color word: MAGENTA`
- `Count: THREE BOXES`
- Boxes `ONE`, `TWO`, `THREE`
- Footer `WINDOW-CONTENTS-02`

Ground truth remains in `EXPECTED.md`. System Tk 8.5 rendered a blank probe window, so the native AppKit windows replaced that attempt. The HTML fixtures remain in `visual/`.

Personal Chrome, Safari, and Grok Build windows were still open. Hide those before a later screenshot test.

## Memory and vision model

Runtime-verified. `qwen3-vl:2b` is on disk as `0635d9d857d4`, 1.9 GB, architecture `qwen3vl`, Q4_K_M. `ollama ps` was empty. The model was not loaded.

| Sample | Memory free | Swap used |
| --- | --- | --- |
| First Phase 2A check | 70% | 1996.75 MB / 3072 MB |
| Second check about 10 s later | 70% | 1996.75 MB / 3072 MB |
| After probe windows | 65% | 1972.75 MB / 3072 MB |

Existing abort rules from Phase 0B.3 remain: free memory below 15% twice, or swap above 6800 MB with free memory below 20%. Those rules did not trip. Loading the existing 1.9 GB vision model is eligible to propose. Prior Phase 0B.6 loaded size was 3.4 GB. Do not load or switch until approved.

The current explore model is text-only with `contextTokens` 16384. Phase 0B.6 used an 8192 cap and did not produce reliable screenshot understanding. A later approved vision configuration should keep at least the current 16384 cap and `input: ["text", "image"]`.

## Narrowest tool-policy proposal

Not applied. Checksum remained `d9ef67e9…`.

`computer` is in `group:nodes`. A remaining `group:nodes` deny would still exclude `computer` after an explicit allow. The `nodes` tool is a separate surface and can invoke `screen.snapshot` plus other node commands, so it stays denied.

Proposed change, only after approval:

1. Remove `computer` and `group:nodes` from `tools.deny`.
2. Keep `nodes` denied. Add `mobile_ui` to `tools.deny` so that group member stays blocked after the group deny is removed.
3. Add `computer` to `tools.alsoAllow`.
4. Leave `tools.profile: "minimal"`, `tools.fs.workspaceOnly: true`, the files MCP, exec deny, browser deny, `group:ui` deny, agents, skills, and WhatsApp unchanged.
5. Do not alsoAllow `nodes`, `screen`, `browser`, or `view_image`.
6. Do not deny `computer.act` for this stage.

Even after that change, the current text-only model still cannot receive `computer`. The observation test also needs an approved vision-model switch.

## What remains blocked

- Screen Recording is still required before OpenClaw can capture the display.
- Accessibility and Event Posting stay ungranted so `computer.act` input fails closed.
- Agent `computer` remains excluded by the minimal profile and `tools.deny`.
- The visual assignment has not been issued.

## Operator controls for Screen Recording

Use only these controls. Leave every other Grant button untouched.

1. Hide personal windows. Keep the two ProbeWindows windows visible.
2. In OpenClaw, open **Settings → This Mac → Permissions**.
3. Click **Grant…** on the **Screen Recording** row only.
4. If macOS asks to allow OpenClaw, allow it. If System Settings opens, enable **OpenClaw** under Screen Recording, then return to OpenClaw.
5. If OpenClaw asks to relaunch, relaunch it with the existing explore attach-only helper. Do not open the app from Finder.
6. Confirm Screen Recording changes away from **Not granted**.
7. Leave **Accessibility** and **Event Posting** at **Not granted**.
8. Do not change Computer Control, the Peekaboo provider, models, or tool policy.

Granting Screen Recording does not by itself start the observation test. The agent still lacks the `computer` tool and a vision model.
