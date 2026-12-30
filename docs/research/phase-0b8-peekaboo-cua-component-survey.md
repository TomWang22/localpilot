# Phase 0B.8 Peekaboo and CUA component survey

**Status:** official documentation, licenses, OpenClaw integration docs, and installed CUA package files were inspected. No driver command was executed. No software was installed. No desktop permission was granted.  
**Acquisition date:** 2026-12-26.  
**OpenClaw companion:** `/Applications/OpenClaw.app` remained absent.

## Components

| Component | Identity | License | Installed here? |
| --- | --- | --- | --- |
| Peekaboo | Independent macOS CLI, MCP server, and app. Docs: [peekaboo.sh](https://peekaboo.sh/). Source: [openclaw/Peekaboo](https://github.com/openclaw/Peekaboo) | MIT, [LICENSE](https://raw.githubusercontent.com/openclaw/Peekaboo/main/LICENSE) | No. `peekaboo` was absent from `PATH`. `Peekaboo.app` was absent |
| CUA Driver | Independent desktop driver. Docs: [Cua Driver](https://cua.ai/docs/cua-driver). Package `@trycua/cua-driver` `0.37.0` | Driver package MIT. Darwin native package `MIT AND MPL-2.0` | SDK and darwin-arm64 native library are present under the evaluation OpenClaw `node_modules`. `cua-driver` was absent from `PATH`. `CuaDriver.app` was not used |

OpenClaw documents four separate desktop paths: PeekabooBridge hosted by OpenClaw.app, the agent `computer` tool, Codex Computer Use, and direct `cua-driver mcp`. This survey treats Peekaboo and CUA as independent components.

## OpenClaw vision gate

Pinned computer-use docs require a vision-capable agent model before the `computer` tool is useful, and they omit `computer` when the model cannot receive images. That is an agent-tool exposure policy.

The drivers do not require a vision model for every operation:

- Peekaboo `see` returns an accessibility map and optional local Apple Vision OCR. OCR rows are non-actionable. Recognition stays on the Mac and does not call an AI provider. Source: [peekaboo see](https://peekaboo.sh/commands/see.html).
- CUA `get_window_state` can return the accessibility tree with `include_screenshot: false`. Pixel actions need a screenshot. Optional `cua-perception` OCR is a separate extension and is not part of the default install. Source: [All tools](https://cua.ai/docs/cua-driver/reference/mcp-tools) and [Parse visual regions](https://cua.ai/docs/cua-driver/guides/visual-regions).

OpenClaw's CUA provider docs also say the Gateway runs the driver in unrestricted mode and bypasses the driver's own approvals. That is an OpenClaw integration choice, not a requirement of the independent driver.

## Capability matrix

Legend: D = documented, S = source or package inspected, I = installed, R = runtime-verified, U = untested, B = blocked.

### Peekaboo

| Operation | Vision model | AX or structured observation | Needs OpenClaw companion | Independent of OpenClaw | macOS permission | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Application and window discovery | No | Yes | No | Yes | Accessibility; Screen Recording for capture enumeration | D, U |
| Window focusing | No | Yes | No | Yes | Accessibility | D, U |
| Accessibility-tree inspection | No | Yes | No | Yes | Accessibility | D, U |
| Semantic UI element identification | No for AX IDs; optional for visual QA | Yes, `see` element IDs | No | Yes | Accessibility, Screen Recording | D, U |
| Mouse and keyboard input | No | Element click can use AX; background keys need Event Synthesizing | No | Yes | Accessibility; Event Synthesizing for some input | D, U |
| Screen capture | No | Optional | No | Yes | Screen Recording | D, U |
| OCR or structured text | No. Local Apple Vision | Yes, additive to AX | No | Yes | Screen Recording for the screenshot | D, U |
| Post-action observation | No | `see` again; docs say element IDs can change | No | Yes | Same as observation | D, U |
| Human interruption | Not applicable | Visualizer and permission state | No | Yes | None beyond existing grants | D, U |
| Permission revocation | Not applicable | `permissions status` reports grants; macOS Settings revokes TCC | No | Yes | User-controlled TCC | D, U |
| Recording and replay | No for capture | `capture live`, `capture action`, `capture video` | No | Yes | Screen Recording for live/action capture | D, U |

Peekaboo requires macOS 15 or later. It does not require Apple Events Automation. Distribution is Homebrew, npm/MCP, or the signed app. OpenClaw.app can host PeekabooBridge and lend its TCC grants. That host is optional for the independent CLI.

### CUA Driver

| Operation | Vision model | AX or structured observation | Needs OpenClaw companion | Independent of OpenClaw | macOS permission | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Application and window discovery | No | `list_apps`, `list_windows` | No | Yes | Accessibility and Screen Recording for full desktop use | D, S, I, U |
| Window focusing | No | `bring_to_front` | No | Yes | Accessibility | D, U |
| Accessibility-tree inspection | No | `get_window_state` | No | Yes | Accessibility | D, S, U |
| Semantic UI element identification | No for AX tokens; optional perception for unlabeled surfaces | Element tokens from the latest window state | No | Yes | Accessibility | D, U |
| Mouse and keyboard input | No for AX or verified input; pixel path uses a screenshot | `click`, `type_text`, `press_key`, `scroll`, `set_value` | No | Yes | Accessibility | D, S, U |
| Screen capture | No | `get_window_state`, `get_desktop_state` | No | Yes | Screen Recording | D, U |
| OCR or structured text | No local model required for AX text. Perception extension uses local OCR models | AX values; optional `parse_visual_regions` | No | Yes | Screen Recording for capture | D, U. Extension not installed |
| Post-action observation | No | Action results include `verified` and `effect`; callers re-read window state | No | Yes | Same as observation | D, U |
| Human interruption | Not applicable | Session end and revoke | No | Yes | None beyond existing grants | D, U |
| Permission revocation | Not applicable | `cua-driver revoke --session` or `--all` | No | Yes | Driver authorization plus macOS TCC | D, U |
| Recording and replay | No | `start_recording`, `stop_recording`, `recording render` | No | Yes | Screen Recording if video is captured | D, U |

CUA docs require macOS 14 or later for the product. The installed SDK README says the macOS native package requires macOS 13 or newer. That version difference was not resolved by runtime.

Independent CUA permission modes are `standard`, `bounded`, and `unrestricted`. `standard` allows observation and input without prompts, and attaching to a logged-in browser profile needs a grant. A capability manifest can restrict apps, files, and browser origins. Those controls were not executed.

OpenClaw's macOS CUA browser prepare path is documented to launch a separate Chromium profile and not to attach to an existing profile. That is an OpenClaw provider limit. Independent CUA docs describe existing-profile attach as a granted operation.

## What remains unverified

- Any Peekaboo or CUA command on this host
- TCC grant or denial behavior
- Whether Chrome accessibility trees expose EvalMail controls well enough for mail review
- Human interruption timing
- Recording replay fidelity

No upstream security control was bypassed. No driver was invoked, because invocation can raise permission prompts.
