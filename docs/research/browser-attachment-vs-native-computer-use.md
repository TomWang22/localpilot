# Browser attachment versus native computer use

**Status:** Phase 0B.7 comparison. Browser-native managed control was runtime-tested on disposable EvalMail. Existing-browser attach and native computer use were not executed.  
**Pinned OpenClaw:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Native app:** `/Applications/OpenClaw.app` remained absent. No desktop permission was granted.

These remain separate benchmark conditions. Success on one path is not success on the other.

## Why the product needs both questions

The intended operator already has Google Chrome open with Yahoo Mail signed in. Two different OpenClaw surfaces might later operate that window:

1. Browser-native control, through managed Chrome, Chrome MCP attach, or the Chrome extension.
2. Native visual desktop control, through the macOS companion and the `computer` tool.

The operator should not have to launch a second browser or sign in again. That requirement is not met by Track A's isolated managed profile.

## Browser-native paths

| Condition | How it sees the page | Existing Chrome window? | Phase 0B.7 status |
| --- | --- | --- | --- |
| Managed `openclaw` profile | Snapshots, refs, screenshots, CDP | No. Separate Chrome and user-data directory | CLI infrastructure executed against EvalMail |
| `user` Chrome MCP attach | Live tabs in the signed-in profile | Documented yes | Docs and package inspected; attach not executed |
| `chrome` extension | Eligible signed-in tabs through the extension relay | Documented yes | Docs, manifest, and tab-access source inspected; extension not installed |
| Cookie import into managed Chrome | Copied cookies in a different profile | No | Inspected and prohibited |

Track A runtime facts that matter for later Yahoo work:

- Isolated managed Chrome started headless against EvalMail.
- Search, message open, back navigation, and pagination succeeded through CLI refs.
- A default snapshot included the synthetic rejection sentence. An efficient snapshot omitted the body.
- The managed screenshot viewport truncated that same sentence.
- `llama3.2:3b` received the `browser` tool, called it with profile `default`, and failed. Available profiles were `openclaw`, `user`, and `chrome`. The model then printed a second tool call as text. No inbox listing was produced.

Existing-session browser control can keep an authenticated tab signed in, according to docs. It also inherits that profile's reach. One-origin Yahoo authorization is not documented for Chrome MCP attach. Extension Selected tabs can limit control to a tab group. Neither path was runtime-tested.

## Native macOS computer-use path

Pinned computer-use docs say the `computer` tool can see and control the Gateway desktop or a paired node desktop. On macOS the companion app provides Peekaboo or CUA. Requirements include a vision-capable model, Allow Computer Control, Accessibility, and Screen Recording. Peekaboo also needs Event Posting.

Documented observation and control loop:

- Identify windows with `list_windows` and `list_apps`
- Observe with `screenshot`, which returns a `frameId`
- Optionally read accessibility trees, window state, and cursor position
- Act with click, type, key, scroll, and related input
- Re-observe after input
- Treat stale frames as a hard block

For a browser, CUA docs add `get_browser_state` after `list_windows`, then page actions that need both `browserRef` and `pageRef`. That CUA browser surface is still native computer use. It is not the OpenClaw `browser` plugin, and it was not runtime-inspected on this host because the companion is absent.

Documented interruption:

- Take control in the Desktop panel pauses ordinary agent input
- Deny `computer.act` or `screen.snapshot` on the Gateway
- Turn off Allow Computer Control
- Lock, logout, or an unknown desktop state ends macOS computer use
- Interrupted actions are not replayed

CLI-only Gateway operation in earlier phases did not expose `computer`. Phase 0B.6 loaded `qwen3-vl:2b`, confirmed image input, and still did not expose the tool. Coordinate grounding failed on disposable screenshots.

## Can native computer use operate the already-open Chrome window without CDP, extension, profile import, or browser restart?

Documented possibility: yes, if the companion app is installed, permissions are granted, a vision model can ground the window, and the Chrome window is visible on the controlled desktop. That path does not require Chrome remote debugging or the OpenClaw extension.

Current host status: unverified and blocked. The app is not installed, permissions were not granted, `computer` was not exposed, and `qwen3-vl:2b` did not reliably ground disposable screens.

Native computer use also does not automatically protect unrelated windows, tabs, or on-screen secrets. Screen contents are untrusted. A visible Yahoo inbox is readable only if the model and permissions can see that desktop.

## Comparison against the product requirement

| Requirement | Browser attach | Native computer use |
| --- | --- | --- |
| Use the already-open Chrome window | Documented for `user` and `chrome`; untested | Documented in principle; untested |
| Avoid a second login | Documented for live-session paths | Possible if the signed-in window stays visible |
| Avoid CDP, extension, or restart | `user` still needs remote debugging; extension needs install and usually a Chrome reopen | Documented no CDP or extension; companion and TCC grants required |
| Restrict to one tab or origin | Extension Selected tabs is the strongest documented browser ACL. Chrome MCP origin lock not found | Window targeting exists; tab-origin ACL not documented |
| Keep unrelated tabs and cookies inaccessible | Not established | Not established; screenshots can include whatever is visible |
| Immediate revoke | Documented detach, pause, or disconnect | Documented Take control, command deny, or permission revoke |
| Local-only inference | Possible if the model provider stays local | Required, and currently blocked by vision-model evidence |
| Nontechnical setup | Not demonstrated | Not demonstrated |

## Separate later conditions

A later approval must keep these conditions apart:

1. Managed-browser EvalMail, already started in 0B.7 for infrastructure
2. Existing-session disposable EvalMail attach
3. Native visual desktop control of a visible disposable browser window
4. Personal Yahoo Mail, only after its own approval

Track A agent failure is not evidence that attach or computer use will fail in the same way. It is evidence that current local 3B orchestration is not ready for an unattended mail review.

## What this comparison does not authorize

- Existing personal-session interaction
- Native companion installation
- Desktop permission grants
- Extension installation
- Yahoo Mail access
- LocalPilot implementation
