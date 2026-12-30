# OpenClaw direct CUA MCP and efficient desktop execution

**Status:** Investigation recorded 2026-12-27 America/New_York. No software was installed. No model was downloaded or loaded. No macOS permission was granted. No MCP server was registered. Explore configuration was not changed.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Config checksum remained `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`.  
**App:** `/Applications/OpenClaw.app` `2026.12.21`, connected attach-only. Bundled driver `/Applications/OpenClaw.app/Contents/Resources/cua-driver`.

This record covers OpenClaw only. It does not implement LocalPilot. Continuous recording and passive monitoring are outside the objective.

## Evidence labels

- **Documented:** installed OpenClaw docs.
- **Source-inspected:** research clone, installed runtime, or bundled driver contract.
- **Runtime-verified:** a command or status check executed on this Mac during this investigation.
- **Blocked:** a grant, registration, provider switch, or model change was withheld on purpose.
- **Prior:** earlier authorized evidence, labeled as such.

## Preserved state

Runtime-verified:

- Explore, eval, onboard, personal, and invoice-skill checksums unchanged.
- Gateway PID `26105` still listens on loopback `18792`.
- Native app remains connected to the explore Gateway.
- Node `MacBook Pro (4)` remains paired and connected.
- Node permissions remain Accessibility false, Screen Recording false, Event Posting false, Computer Control true.
- Node `computerUse` advertisement remains Peekaboo. Recording false. No `run_steps`.
- `defaults read ai.openclaw.mac openclaw.computerControlProvider` is unset, so the source default Peekaboo applies.
- Explore model remains text-only `ollama/qwen3:4b-instruct` with `"input": ["text"]` and `contextTokens` 16384.
- Model allowlist contains only `ollama/qwen3:4b-instruct`. `imageModel` is unset.
- `ollama show qwen3:4b-instruct`: capabilities `completion` and `tools`. No vision capability.
- `ollama ps` was empty. `qwen3-vl:2b` stayed unloaded.
- WhatsApp remained linked, connected, and healthy. Routing remains Molty only.
- MCP servers remain `files` only, read-only against the probe directory.
- Tool profile remains `minimal`. `computer` remains denied. alsoAllow still lists only the existing filesystem, web, memory, skill, and `files__*` tools.
- Disposable `ProbeWindows` PID `70677` remained running.

Inspection side effect, runtime-verified: invoking the bundled driver created `/Users/tom/.cua-driver` at 18:23 local time, including a telemetry identity. No CUA daemon remained running afterward. Explore config was not modified.

## Direct local CUA MCP

### Bundled executable

Runtime-verified:

- The bundled file is a Mach-O arm64 executable, 38,874,704 bytes, signed by Developer ID Application: OpenClaw Foundation (`FWJYW4S8P8`). Identifier `cua-driver`.
- `cua-driver --version` reports `0.37.0`.
- `--help` lists subcommands including `mcp`, `list-tools`, `describe`, `mcp-config`, `permissions`, `serve`, and `doctor`.
- `cua-driver` is not on `PATH`.
- `/Applications/CuaDriver.app` is absent. `mdfind` found no `com.trycua.driver` bundle.
- `cua-driver permissions status --json` reported daemon not running and TCC status `unknown`. The command is documented as read-only and did not request grants.
- `cua-driver doctor --json` exited 0. Duplicate-copy probe said only `/Applications/CuaDriver.app` is registered with macOS. Filesystem and Spotlight checks did not find that app. Permission rows were not readable without Full Disk Access.

### MCP server mode

Runtime-verified from `cua-driver mcp --help`:

- `mcp` runs a stdio MCP server.
- On macOS, bare `cua-driver mcp` proxies to `CuaDriver.app` so desktop permissions retain the app identity.
- `--direct` makes the MCP process own the runtime and TCC attribution.
- `--embedded` requires the host private socket and does not auto-launch the standalone app.
- `--socket` selects an explicit daemon endpoint.

Documented OpenClaw registration:

```bash
cua-driver mcp-config --client openclaw
openclaw mcp set cua-driver '{"command":"cua-driver","args":["mcp"]}'
openclaw mcp tools cua-driver --include 'list_apps,get_window_state,click,type_text'
```

Runtime-verified: `cua-driver mcp-config --client openclaw --no-skills` printed:

```text
openclaw mcp set cua-driver '{"command":"/Applications/OpenClaw.app/Contents/Resources/cua-driver","args":["mcp"]}'
```

`--no-skills` was required because `mcp-config --client` otherwise installs the CUA skill pack. That install was not run.

The printed command can register the bundled binary as a local stdio MCP server. It still uses `args: ["mcp"]`, which on this Mac would try to proxy to the missing `CuaDriver.app`. A later approved registration would need either that standalone app or `--direct`. Starting either form was blocked.

Native OpenClaw CUA does not use this public stdio form. Source-inspected `extensions/cua-computer/src/mcp-driver-client.ts` starts `mcp --embedded --socket <path>`. `CuaDriverHostCoordinator` owns that daemon as an OpenClaw.app child so TCC attributes Accessibility and Screen Recording to the signed app.

### Separate installation

Documented CUA setup says to install `cua-driver` first. Runtime inspection shows OpenClaw.app already contains a working `0.37.0` binary. A separate driver install is unnecessary if registration uses the bundled absolute path.

A separate `CuaDriver.app` is still required for the documented default macOS `mcp` proxy mode. `--direct` is the bundled-binary alternative, and it changes TCC identity. That alternative was not started.

### Vision gate

Source-inspected:

- Native `computer` is constructed only when `modelHasVision !== false` in `src/agents/openclaw-tools.ts`.
- `attempt-tool-prepare.ts` sets `modelHasVision` from `attempt.model.input?.includes("image")`.
- MCP loopback exposes the native computer surface only when `modelHasVision !== false`.

That gate applies to the native `computer` tool. It does not apply to ordinary configured MCP tools. `qwen3:4b-instruct` already receives `files__*` MCP tools through explicit `alsoAllow` entries while remaining text-only.

Documented and source-inspected policy still hides new MCP tools on the current explore profile:

- `minimal` does not implicitly allow `bundle-mcp`.
- `coding` and `messaging` do.
- Explore currently exposes MCP only by listing `files__*` in `alsoAllow`.
- `tools.deny: ["computer"]` does not deny `cua-driver__click`.

Registering CUA MCP would therefore not by itself give Molty the tools. A later approved change would also need a narrow `toolFilter` and matching `alsoAllow` names such as `cua-driver__get_window_state`. That change was not made.

Runtime agent use of CUA MCP tools was blocked.

### Tools, schemas, and capabilities

Runtime-verified: `cua-driver list-tools` printed 62 tools. `describe` printed JSON schemas for the tools needed by this investigation. MCP initialize against a live server was not executed.

Relevant tools include:

| Capability | Tools |
| --- | --- |
| Discovery | `list_apps`, `list_windows`, `get_accessibility_tree`, `get_screen_size`, `get_cursor_position` |
| Semantic window read | `get_window_state`, `verify_state` |
| Semantic action | `click`, `set_value`, `type_text`, `press_key`, `hotkey`, `invoke_menu` |
| Mouse and keyboard fallback | `double_click`, `right_click`, `scroll`, `drag`, `move_cursor` |
| Window management | `launch_app`, `bring_to_front`, `set_window_frame`, `kill_app` |
| Batch execution | `run_steps`, `run_script` |
| Browser | `browser_prepare`, `browser_click`, `browser_type`, and related browser tools |
| Recording | `start_recording`, `stop_recording`, `replay_trajectory` |
| Permissions | `check_permissions` |

`get_window_state` schema, runtime-verified:

- `include_screenshot` defaults to true. False returns the tree only.
- `include_accessibility_tree` defaults to true. Both flags false is an error.
- Default tree format is compact Markdown. Rows are addressed as `element_token` `<snapshot_id>:N`.
- `query`, `max_elements`, and `since` support narrow and diff reads.
- Deprecated `capture_mode` is ignored.

`run_steps` schema, runtime-verified:

- Up to 64 steps.
- Step tools: click, double_click, right_click, set_value, type_text, press_key, hotkey, scroll, drag, move_cursor.
- A step may name `role`, `name`, `nth`, `app`, and `window` instead of a token.
- `wait_for` and `expect` checks are supported.
- Optional `observe` defaults to `include_screenshot=false`.
- A stale token is retried once against the same role and label if exactly one match exists.

Mouse, keyboard, window management, accessibility, and `run_steps` remain available on the public MCP surface. Native OpenClaw `computer` currently wraps a smaller CUA subset and still requires a current `elementRef` for `run_steps`.

Dangerous or out-of-scope tools are also advertised: `kill_app`, clipboard read/write, `set_config`, `install_extension`, `install_ffmpeg`, `get_desktop_state`, `zoom`, browser tools, `run_script`, and recording/replay. Docs say direct desktop MCP inherits the launched process permissions and should use a narrow tool filter.

`check_permissions` defaults `prompt` to false. Passing `prompt: true` can raise TCC dialogs. That was not called.

### Screenshots

Runtime-verified driver contract: labeled interaction can omit screenshots by calling `get_window_state` with `include_screenshot: false`, and by letting `run_steps` observe with the default screenshot-free read.

This was not runtime-executed against a live window, because Accessibility and Screen Recording remain ungranted and MCP was not started.

Default `get_window_state` still captures a screenshot. Source-inspected MCP projection keeps image content blocks. A text-only model cannot consume those images. A later test must require `include_screenshot: false` unless a separate vision step is explicitly requested.

`get_desktop_state` and `zoom` always capture. They should stay filtered out of a first supervised test.

### Native app lifetime

Native Peekaboo and native CUA require the paired Mac node, so OpenClaw.app must remain running.

Direct CUA MCP is a Gateway-launched stdio server. Source-inspected MCP runtime does not route those tools through `computer.act`. The native app is not required for that tool path if the bundled binary can run with `--direct`. Default macOS `mcp` still wants `CuaDriver.app`. Neither launch was executed.

WhatsApp supervision still requires the explore Gateway. It does not require the native computer-use provider.

## Security and permissions

Documented native computer-use authorization is: vision-capable model, tool exposure, Computer Control, pairing, Accessibility, Screen Recording, and Event Posting where the provider needs it. Peekaboo also refuses input while an OpenClaw approval prompt is pending. Those Peekaboo guards do not cover the CUA driver.

| Control | Native Peekaboo | Native CUA | Direct CUA MCP |
| --- | --- | --- | --- |
| Mac node pairing | Required | Required | Bypassed. Ordinary Gateway MCP |
| OpenClaw Computer Control | Required | Required | Bypassed |
| Native `computer` vision gate | Required | Required | Bypassed |
| Accessibility | Required for input | Required | Still required for AX and input. Identity may be the driver, not OpenClaw.app |
| Event Posting | Required for Peekaboo input | Needed for CGEvent fallback | Needed only if AX insertion falls back to synthetic keys. Unverified here |
| Screen Recording | Required by current node admission and Peekaboo window observation | Required by current `computer.act` admission even if a later CUA call skips capture | Needed for screenshot, desktop capture, and zoom. Screenshot-free AX may work with Accessibility only. Unverified here |
| Desktop ownership / `COMPUTER_HOST_BUSY` | Native computer host lock | Native computer host lock | Not used. Direct MCP is a separate process |
| Human Take Control | Desktop panel / `computer` surface | Same | Bypassed. No computer execution surface |
| WhatsApp `/stop` | Aborts the agent run. Native docs say cancel stops macOS text input before the next character | Same native cancel path | `/stop` still aborts the agent run. MCP runtime uses `AbortSignal`. Whether an in-flight CUA click is cancelled is unverified |
| Approval-prompt protection | Peekaboo refuses input while approval is pending | Docs: CUA is not covered. Native CUA runs the driver unrestricted with approvals bypassed | Not covered by Peekaboo guards. Public `mcp` permission mode was not runtime-verified |
| Agent tool restrictions | `computer` deny and profile | Same | Must be rebuilt with `toolFilter`, `alsoAllow`, and explicit denies. Current `computer` deny is insufficient |
| TCC identity | OpenClaw.app | OpenClaw.app child daemon | Documented default: `CuaDriver.app` / `com.trycua.driver`. `--direct`: MCP process. Bundled binary is signed as `cua-driver` by OpenClaw Foundation |

Direct integration does not preserve the native computer-use authorization stack. It also does not bypass macOS Accessibility. This investigation did not grant permissions and did not mark `qwen3:4b-instruct` as vision-capable.

Direct MCP can be limited to supervised disposable-app testing only if OpenClaw-side restrictions replace the missing native gates:

- Register later, after approval, with the bundled absolute path.
- Prefer `--direct` only after deciding which TCC identity should own the grants. Do not install `CuaDriver.app` unless that identity is chosen.
- `toolFilter.include` a small labeled set: `list_apps`, `list_windows`, `get_window_state`, `click`, `set_value`, `type_text`, `press_key`, `hotkey`, `invoke_menu`, `run_steps`, `verify_state`, `launch_app`.
- Exclude `kill_app`, clipboard, browser, recording, `set_config`, install tools, `run_script`, `get_desktop_state`, and `zoom`.
- Add only those `cua-driver__*` names to `alsoAllow`. Keep `computer`, `browser`, and exec denied.
- Keep Molty as the only WhatsApp-routed agent. Leave Clawrence unrouted.
- Use ProbeWindows and synthetic documents. Keep personal apps closed.
- Keep a human on WhatsApp. Use `/stop` as the abort channel.
- Do not call `check_permissions` with `prompt: true` from the agent.

Even with those limits, direct MCP remains weaker than native computer use because Computer Control, pairing, Take Control, and the host busy lock are absent.

## Hybrid operation

Current explore tools already combine native workspace filesystem tools with the read-only `files` MCP server.

A later CUA MCP registration could add semantic desktop tools and mouse/keyboard tools beside those filesystem tools. That combination is a tool-policy question, not a vision-model question.

`agents.defaults.imageModel` does not create hybrid native computer use. Source still withholds `computer` from a text-only session model. `imageModel` is documented for inbound media, PDF, and `view_image` when the primary model cannot accept images.

Current hybrid gaps, runtime-verified from config:

- `imageModel` is unset.
- `view_image` is not in `alsoAllow`.
- `minimal` does not include `view_image`.

A text model can remain the primary reasoning and tool-calling model if desktop observation stays textual. A separate vision model can handle genuinely visual tasks only after a later approval that:

- keeps `qwen3:4b-instruct` as the session model,
- configures `imageModel`,
- exposes `view_image` or another explicit vision tool,
- and saves screenshots to files the vision tool can read.

MCP image blocks from default `get_window_state` are not automatically described by `imageModel`. No source path was found that routes ordinary MCP tool-result images through `imageModel`.

Loading `qwen3:4b-instruct` and `qwen3-vl:2b` together was not attempted. Prior Phase 0B.6 measured `qwen3-vl:2b` at 3.4 GB loaded and found structured observation unreliable.

## Efficient skill execution

Direct CUA `run_steps` is the right execution shape for reusable desktop skills:

- Store app name or bundle id, window title substring, control role, and control label.
- Store field mappings as label-to-value rules.
- Store decision rules, `wait_for` / `expect` checks, and mismatch stops.
- Rediscover current windows and labels on every run.
- Do not store `element_token`, `snapshot_id`, or fixed coordinates as the primary procedure.

Native OpenClaw CUA `run_steps` is narrower: it still requires current `elementRef` values from the latest observation, and it stops before typing after a click.

OpenClaw skills already persist independently of a live desktop session. Molty's workshop skill `invoice-processing` remains present. Documented skill loading includes workshop skills for that agent. A later desktop skill saved for Molty would be available to a fresh WhatsApp session because WhatsApp routes to `main`. That reuse was not runtime-tested with desktop tools.

`replay_trajectory` records and replays agent tool calls. It is brittle when layout or tokens change, and it is outside the first test. Human demonstration capture remains unavailable.

`get_guide` can return bundled CUA batching guidance without installing the CUA skill pack.

## Practical runtime testing

No path was enabled.

### Path A. Native Peekaboo with a vision-capable model

- Minimum permissions: Computer Control, Accessibility, Event Posting, Screen Recording, pairing already present.
- Config changes: switch session model to a vision-capable model and add it to the allowlist; remove `computer` from deny or add it to alsoAllow; keep Peekaboo selected.
- Dependencies: OpenClaw.app running; vision-capable model. `qwen3-vl:2b` is on disk and previously failed structured observation.
- Memory: current text model would be replaced or supplemented. Prior `qwen3-vl:2b` load was 3.4 GB. Larger vision models are tighter on 16 GB.
- Security: strongest native gates among the three paths. Peekaboo still captures a screenshot for every actionable window observation.
- Rollback: restore `qwen3:4b-instruct`, restore model allowlist, restore `computer` deny, unload the vision model.

### Path B. Native CUA with a vision-capable model

- Minimum permissions: Computer Control, Accessibility, Screen Recording; Event Posting if CGEvent fallback is required. Pairing already present.
- Config changes: select CUA in the Mac app; switch to a vision-capable session model; expose `computer`.
- Dependencies: OpenClaw.app running; bundled driver already present; vision-capable model.
- Memory: same vision-model cost as Path A. Driver is already bundled.
- Security: native pairing, Computer Control, host lock, and Take Control remain. Peekaboo approval-prompt guards do not cover CUA. Native CUA currently runs the driver unrestricted.
- Rollback: reselect Peekaboo, restore text-only model and allowlist, restore `computer` deny.

### Path C. Direct local CUA MCP with the existing text-only model

- Minimum permissions: Accessibility for labeled AX. Screen Recording only if a screenshot is requested. Event Posting if AX typing falls back to keys. Computer Control and pairing are not used by this path.
- Config changes, all requiring later approval: register the bundled stdio server; choose `--direct` or install `CuaDriver.app`; add `toolFilter.include`; add matching `cua-driver__*` alsoAllow entries; keep current denies.
- Dependencies: bundled binary already present. `cua-driver` is not on PATH. `CuaDriver.app` is absent. No new model is required.
- Memory: keep `qwen3:4b-instruct`. Driver process overhead was not measured. No second model load.
- Security: native computer-use gates are bypassed. Safety depends on tool filters, alsoAllow, human supervision, and disposable apps. TCC identity will not be OpenClaw.app unless a later design reuses the embedded app-owned daemon.
- Rollback: `openclaw mcp unset cua-driver`, remove CUA alsoAllow entries, stop any leftover driver daemon, and revoke any later TCC grants for the chosen driver identity.

## Recommendation

Test Path C first on this M2 Pro with 16 GB, and only after explicit approval.

Path C is the only inspected path that can keep the current text-only model, avoid a new vision-model download, and exercise screenshot-free labeled CUA tools including `run_steps`. Paths A and B remain blocked by the native vision gate. `qwen3-vl:2b` is already on disk, but it previously failed structured observation and would still be required for native `computer`.

Path C is also the least gated path. The first approved test should be a supervised ProbeWindows probe with a narrow tool filter, screenshot-free reads, and no personal applications. It should not be treated as the long-term production authorization model.

If the first test must preserve OpenClaw Computer Control, pairing, and Take Control, Path B is the first native test, and it still needs a vision-capable session model.

Do not download another model, install `CuaDriver.app`, register the MCP server, grant permissions, or change explore config until that approval exists.

## Unexecuted checks

- `cua-driver mcp` or `cua-driver mcp --direct`
- OpenClaw MCP registration or probe
- Live `get_window_state` with `include_screenshot: false`
- Live `run_steps`
- Text-only model turn with CUA MCP tools exposed
- TCC grant behavior for `--direct` versus `CuaDriver.app`
- `/stop` cancellation of an in-flight CUA MCP action
- WhatsApp reuse of a desktop skill
- Hybrid `view_image` plus CUA MCP
- Driver process memory measurement
