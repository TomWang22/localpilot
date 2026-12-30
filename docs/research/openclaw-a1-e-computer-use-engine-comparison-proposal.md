# OpenClaw A1-E desktop computer-use engine comparison proposal

**Status:** Research proposal recorded 2026-12-28 America/New_York. Stopped for human review.  
**Parent records:** `docs/research/openclaw-a1-d-reliability-implementation-result.md`, `docs/research/openclaw-desktop-activation-checkpoint.md`, `docs/research/openclaw-desktop-activation-result.md`  
**Accepted baseline:** desktop adapter v0.3, hash `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-e-computer-use-engines-20261228/`  
**Preserved reliability evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-reliability-20261228/`  
**A1-D archive:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-20261228/a1-d-run/`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Model:** `ollama/qwen3:4b-instruct`, text only, 16384 context. Tool Search remains false.

This record prepares the next research phase. It does not implement LocalPilot. It does not install or upgrade software, expand permissions, change allowlists, issue a desktop lease, or assign Molty. Adapter v0.3 is frozen as the validated experimental baseline. Per-character and word-based TextEdit navigation will not be optimized further. The objective is general-purpose computer use.

## Evidence labels

- **Runtime-verified:** observed on this Mac during this investigation, or reused from a named earlier runtime record.
- **Source-inspected:** read from installed binaries, schemas, help text, policy, manifest, adapter source, or OpenClaw.app strings.
- **Documented:** stated in official documentation or a named release note. Public pages describe newer releases than those installed.
- **Prior:** earlier authorized evidence, labeled as such.
- **Unverified:** not executed. Isolated plans below are not results.

No Peekaboo command was executed. No Cua 0.87.0 binary was installed. No desktop mutation was issued for this proposal. `cua-driver list-tools` and `describe` were run against the already-running bounded 0.37.0 daemon. Those calls did not start a lease and did not change policy.

## 1. Accepted baseline

Runtime-verified 2026-12-28 17:23 EST, and rechecked before this report:

| Item | Hash or value |
| --- | --- |
| Live adapter v0.3 | `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395` |
| Preserved post-change copy | same hash, `backups/a1-d-reliability-20261228/post/desktop_adapter.py` |
| Pre-change adapter | `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325` |
| `policy.yaml` | `e65fd8ca911523b045e1f34fe6cddaf8852bbf200d581cb56099d944048f85e4` |
| `manifest.yaml` | `83bcf401f2043d55cd21825df839e55f7fae29111ac2623e6aed99ae0120f126` |
| `apps.json` | `8853f4d07600233989a52488092dd9c27c5a589a87a551a4b3bf27e2a24a5ca5` |
| `openclaw.json` | `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077` |
| `AGENTS.md` | `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e` |
| `MEMORY.md` | `811823825c06f5194f9467ad23e3c39cc4054be4e2b20ff758aed9822cf793f2` |
| invoice skill | `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7` |
| receiving-note.txt | `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96` |
| Cua Driver | `0.37.0` |
| Bounded daemon | PID `90605`, permission mode bounded, no lease |
| Capability manifest | `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0` |
| User policy | `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599` |
| A1-D `SHA256SUMS` | 58 OK |

Copies of the accepted adapter, policy, manifest, and OpenClaw config are in `backups/a1-e-computer-use-engines-20261228/preservation/`. Rollback remains the pre-change adapter in `backups/a1-d-reliability-20261228/pre/`.

Reliability features demonstrated on fake-driver tests and disposable TextEdit fixtures remain the accepted baseline: cancel-aware serve loop, continuous lease checks, 5 s RPC deadline, 36 s action deadline, `operation_id` and outcome, observe-before-retry, write lock, and separate content / edited / save reporting. Direct Cua range selection remains unavailable through authorized 0.37.0 tools. The TextEdit `replace_text` path remains a bounded workaround, not the research objective.

## 2. Installed inventory

| Component | Installed | Latest reviewed | License / identity | This Mac |
| --- | --- | --- | --- | --- |
| Cua Driver app | 0.37.0 at `/Applications/CuaDriver.app` | 0.87.0 published 2026-12-27 | MIT driver. Bundle version read from Info.plist | Runtime-verified |
| OpenClaw bundled driver | 0.37.0 at `/Applications/OpenClaw.app/Contents/Resources/cua-driver` | same family | OpenClaw.app `2026.12.21`, `ai.openclaw.mac` | Runtime-verified version. App not launched |
| Peekaboo CLI | absent from `PATH` | 4.11.1 published 2026-12-23, commit `587d099aebfad9b5b8764858f3b301d0fe800632` | MIT, [openclaw/Peekaboo](https://github.com/openclaw/Peekaboo) | Runtime-verified absence |
| Peekaboo.app | absent | 4.11.1 | same | Runtime-verified absence |
| OpenClaw.app Peekaboo host | binary contains Peekaboo strings including `textSelection`, `select-text`, and `compositeTypeDelivery` | current docs 4.11.1 | Embedded host, not a separately installed CLI | Source-inspected strings. Version `4.9.6` / commit `e08807d08c956471012b595a4d2bddb4dc8031ea` is a prior checkpoint claim and was not re-found as a version string in this pass. App not launched. Bridge not started |
| cua-perception | not installed | frozen | OmniParser AGPL-3.0-only | Prior |

Acquisition date for public docs and releases: 2026-12-28.

GitHub labels `cua-driver-rs-v0.87.0` as a pre-release only to keep the monorepo Latest pointer from switching products. The same note says a plain Cua Driver SemVer is a stable release on npm and PyPI. This proposal treats 0.87.0 as the latest documented driver and does not install it.

Sources:

- [Cua Driver docs](https://cua.ai/docs/cua-driver)
- [How Cua Driver works](https://cua.ai/docs/cua-driver/concepts/how-cua-driver-works)
- [Serve and configure](https://cua.ai/docs/cua-driver/reference/cli/serve-and-configure)
- [All tools](https://cua.ai/docs/cua-driver/reference/mcp-tools)
- [Local models](https://cua.ai/docs/cua-driver/guides/local-models)
- [0.87.0 release](https://github.com/trycua/cua/releases/tag/cua-driver-rs-v0.87.0)
- [Peekaboo](https://peekaboo.sh/)
- [Peekaboo MCP](https://peekaboo.sh/MCP.html)
- [Peekaboo permissions](https://peekaboo.sh/permissions.html)
- [Peekaboo command index](https://peekaboo.sh/commands/)
- [Peekaboo 4.11.1](https://github.com/openclaw/Peekaboo/releases/tag/v4.11.1)
- [OpenClaw Peekaboo bridge](https://docs.openclaw.ai/platforms/mac/peekaboo)
- [OpenClaw computer use](https://docs.openclaw.ai/nodes/computer-use)

## 3. Existing Cua Driver 0.37.0

### 3.1 Capabilities currently enabled

Source-inspected `policy.yaml`, `manifest.yaml`, and adapter v0.3. Runtime-verified earlier for Calculator clicks, TextEdit typing, observe, and the A1-D / reliability fixtures.

Enabled through the current bounded daemon and adapter:

| Layer | Enabled |
| --- | --- |
| Manifest tools | `list_windows`, `get_window_state`, `click`, `double_click`, `right_click`, `set_value`, `type_text`, `press_key`, `scroll`, `drag`, `check_permissions` with `prompt` false |
| Policy delivery | background only for click, type, key, scroll, drag |
| Apps | TextEdit and Calculator. `desktop.display: false` |
| Adapter tools | `desktop__observe`, `desktop__act` with click, double_click, right_click, type, set_value, key, scroll, drag, replace_text |
| Observation | AX tree as text. Adapter may capture internally for geometry and discard the image |
| Input | semantic AX click, `type_text` via `AXSelectedText`, `set_value`, `press_key` including modifier chords already mapped by the adapter `key` action |

Prior runtime evidence, still valid as demonstrated capability of this installation:

- Calculator background button clicks.
- TextEdit typing and `cmd+s` when the window is on the current Space.
- Adapter observe median about 0.186 s.
- Isolated `press_key` p95 0.587 s and `type_text` p95 0.691 s on the reliability host samples.
- Word and character selection on disposable fixtures, with the 12 s replace target missed on mid and wrapped documents.

### 3.2 Capabilities available in 0.37.0 but excluded by policy

Source-inspected `list-tools` against PID 90605. The installed driver lists 62 tools. The current policy and manifest expose 11 of them.

Present in the driver, excluded by current policy, manifest, or adapter:

| Tool | Why excluded | Evidence |
| --- | --- | --- |
| `hotkey` | not on allowlist. Adapter maps some chords through `press_key` | listed and described |
| `run_steps` | omitted so one verified action is issued per call | listed and described. Schema allows 64 steps, 60 s batch, wait/expect, role/name targeting |
| `verify_state` | not on allowlist | listed and described. Predicates return satisfied, unsatisfied, or unknown |
| `invoke_menu` | explicitly denied | listed and described. Prior checkpoint: with allow, reached execution outside listed apps |
| `launch_app` | explicitly denied. Manifest `launch: false` | listed. Prior checkpoint: `launch` was parsed and unused on 0.37.0 |
| `bring_to_front` | not allowed. Adapter forbids foreground | listed |
| `list_apps` | not on current desktop allowlist | listed |
| `get_desktop_state`, `get_screen_size`, `get_cursor_position` | desktop display false / not allowed | listed |
| `clipboard_read`, `clipboard_write` | denied | listed |
| `start_recording`, `stop_recording`, `replay_trajectory` | denied | listed |
| `run_script` | denied | listed |
| `kill_app` | denied | listed |
| browser tools | outside current desktop scope | listed |
| `parse_visual_regions` | perception not installed | listed. Returns not installed when absent |
| `move_cursor`, `zoom`, session and cursor tools | omitted from adapter | listed |
| `scope: desktop` and `delivery_mode: foreground` | policy and adapter refuse | source-inspected schemas |

These exclusions are policy choices. They are not missing driver features.

### 3.3 Limitations inherent to the installed driver

Source-inspected 0.37.0 schemas, help, and binary strings. Some items also have earlier runtime evidence.

- Default MCP surface is the individual tool registry. `mcp --help` has no `--text-only`, no `--legacy-mcp`, no packed `apps` / `browser` / `computer` surface, and no `--foreground` MCP flag.
- `get_window_state` can omit the screenshot, but the adapter still has to compact the tree for the 16k model.
- `type_text` inserts through `AXSelectedText`. It does not set a selected range.
- The binary contains `AXSelectedText` and `AXSelectedTextRange` strings. The MCP registry has no range-setter tool. Runtime probe on a disposable TextEdit document found no selected-range field in `get_window_state`. Direct range selection through authorized tools is unavailable.
- `press_key` can name `home` and `end`. Earlier runtime checks found those keys unreliable on TextEdit. `down`, `cmd+left`, and `cmd+right` were wrap-unsafe.
- Hotkeys and many key actions report `effect: unverifiable`. Delivery is not an applied change.
- `verify_state` cannot prove element absence. Unknown never implies success.
- 0.37.0 has no `user_busy` deferral. The operator must leave the target alone.
- Manifest `launch` is unused. App allowlisting is weaker for `launch_app` and `invoke_menu` than the later documented driver.
- Perception is absent. Canvas and custom-drawn surfaces without AX have no local region parser.
- Driver recording records agent tool turns. It is not a human HID demonstration recorder.

### 3.4 Limitations introduced by the custom adapter

Source-inspected adapter v0.3 and earlier runtime records.

- Two compact tools, last-observed-window targeting, 120 AX nodes, 6000 character output.
- One action per call. `run_steps` is not exposed.
- Foreground delivery is refused.
- Dangerous chords are refused: `cmd+q`, `cmd+tab`, `cmd+space`, clipboard chords, lock-screen and force-quit chords.
- `list_windows` without a pid is refused because desktop display is false.
- `replace_text` is TextEdit-only, unique-match only, and uses navigation keys because range selection is unavailable.
- `set_value` is refused for a nonempty TextEdit document.
- Save is reported `unknown` because the adapter does not read disk bytes.
- OpenClaw still classifies `desktop__act` as `mutatingAction: false`.
- Adapter schema cost is small. Prior estimate: observe + act about 489 tokens, versus tens of thousands for the raw 62-tool list.

The adapter is an evaluation harness. The daemon policy and manifest remain the enforcement boundary.

### 3.5 Background versus foreground

Documented and source-inspected for 0.37.0:

- Default `delivery_mode` is background: no raise, no real-pointer move, no frontmost switch.
- Foreground briefly fronts the window, acts, and restores the previous app.
- Desktop-scope typing and desktop screenshots are foreground or display operations and are outside the current manifest.
- Background key events do not always reach native menus. `hotkey` can route a background menu equivalent through accessibility, or refuse with `background_unavailable`.

Runtime-verified earlier:

- Background Calculator clicks and TextEdit typing work when the window is on the current Space.
- Off-Space background input was refused.
- Current policy allows only background delivery. Foreground was refused by the daemon during activation.

## 4. Latest available Cua Driver

Documented 0.87.0. Not installed. No runtime claim is made.

### 4.1 Version differences from 0.37.0

| Area | Installed 0.37.0 | Documented 0.87.0 |
| --- | --- | --- |
| Default MCP | 62 individual tools | packed `apps`, `browser`, `computer` |
| Full registry | default | `--legacy-mcp` |
| Text-only images | adapter or `include_screenshot: false` | `mcp --text-only` suppresses images, and current docs say `--text-only` also advertises the full individual tool surface |
| Socket MCP | individual tools | packed surface on `--socket` unless `--legacy-mcp` |
| Hover / `browser_cdp` | absent. Typed browser tools exist | `hover` and `browser_cdp` documented |
| Double / right click | separate tools | `click` with `count: 2` or `button: "right"` |
| Shortcuts | `hotkey` plus `press_key` | current all-tools page lists `press_key` with modifiers. `hotkey` remains in 0.37.0; 0.87.0 presence was not source-inspected |
| Packed `--pid` session | absent | one `computer` tool, single-use view, up to 12 actions |
| Security prompt guard and `user_busy` | absent on this install | prior checkpoint: added by 0.87.0 |
| Manifest launch scoping | `launch` unused | later docs describe tighter launch scoping. Not runtime-checked here |

0.87.0 release notes emphasize Linux Wayland, browser grants, packed browser steps, and many macOS click, capture, and type_text fixes. They do not announce a macOS `select_text` or `AXSelectedTextRange` setter.

### 4.2 Compact tool interfaces

Documented:

- Default MCP is three packed tools.
- `--text-only`, `--legacy-mcp`, and embedded hosts switch back to individual tools.
- `--pid` serves only `computer` and refuses `--socket` and `--text-only`.

Consequence for this host: upgrading would not by itself give a compact text-only surface on the current bounded daemon. The current adapter, or an equivalent filter, would still be required for `qwen3:4b-instruct`.

Official local-models guidance still recommends a small allowlist, `include_screenshot` control, and at least a 64K context. That tested setup used a 30B model. It does not demonstrate 4B success.

### 4.3 Batched actions

Documented and, for 0.37.0, source-inspected:

- `run_steps` runs up to 64 actions, stops at the first failure, and can observe once at the end.
- 0.37.0 `describe run_steps` already includes role/name targeting, `wait_for`, `expect`, and a 60 s batch budget.
- OpenClaw's native CUA `computer` tool documents a narrower `run_steps` of up to 64 steps and says a batch stops before typing that follows a click.
- Packed `--pid` computer sessions document up to 12 ordered actions.

Current evaluation omitted batching on purpose. A later comparison should measure whether batching reduces round trips without weakening observe-before-retry.

### 4.4 Screenshot and accessibility integration

Documented for current Cua:

- `get_window_state` returns tree and screenshot together. `include_screenshot: false` returns the tree only.
- Element tokens are snapshot-bound. Stale tokens refuse.
- Pixel actions need a screenshot from the same window and session.
- Optional `parse_visual_regions` binds a later click to one `capture_id`. The extension is not MIT and is not installed.

0.37.0 already demonstrated tree-only observation through the adapter. Screenshot-to-action with a vision model is out of the current text-only configuration.

### 4.5 Selection and text editing

Documented latest `type_text`: insert at the token or focused element with `AXSelectedText`.

No current Cua all-tools entry sets `AXSelectedTextRange` or exposes a `select_text` tool. Latest docs still describe selection as a consequence of typing, clicking, or `set_value` on combo boxes, not as literal range selection.

This remains a candidate inherent Cua limitation unless a later source inspection of 0.87.0 finds an undocumented setter. That inspection requires an approved install.

### 4.6 Cancellation and verification

Documented current Cua:

- Action results include `effect`, optional `escalation`, and `verified` only for accessibility read-back.
- A delivered event is not an applied change.
- The MCP proxy never replays an interrupted call after daemon restart.
- `run_steps` reports the failing step and phase. Completed steps are not undone.

0.37.0 already reports similar effect fields. Current adapter cancellation is harness-level, because A1-D showed OpenClaw timeout did not stop in-flight adapter mutations. Latest driver docs do not remove the need for that harness.

`verify_state` exists on installed 0.37.0 and is excluded. The current 0.87.0 all-tools page does not list `verify_state`. Later isolated inspection must confirm whether 0.87.0 still serves it under `--legacy-mcp`.

### 4.7 Local text and vision models

Documented:

- Text-only models need `--text-only` or screenshot omission, then work from AX tokens.
- Apps with no usable AX need a vision model.
- Official local-model examples hide unused tools with a filter and keep context large.

Current host:

- `qwen3:4b-instruct` has completion and tools, no vision.
- Prior `qwen3-vl:2b` screenshot checks were slow and failed structured observation.
- Compatibility of 0.87.0 packed MCP with this 4B model is unverified.

## 5. Peekaboo

Peekaboo is not installed as a CLI or app. Nothing in this section is runtime-verified on this Mac. OpenClaw.app was not launched.

### 5.1 CLI, MCP, and OpenClaw bridge

Documented surfaces:

| Surface | Entry | Notes |
| --- | --- | --- |
| CLI | `peekaboo <command>` | 33 current root commands |
| MCP stdio | `peekaboo mcp` | default background-only unless `--allow-foreground` |
| MCP HTTP | loopback `POST /mcp` with bearer token | opt-in, 127.0.0.1 / ::1 only |
| OpenClaw bridge | `peekaboo mcp serve --bridge-socket` against OpenClaw.app | requires Peekaboo Bridge and Computer Control. Official signed CLI only. Requests time out after 10 s |
| Peekaboo.app host | same socket form against Peekaboo.app | app not installed |
| Direct MCP | `peekaboo mcp` with no socket | attributes TCC to the launching host. Prior checkpoint excluded this for Gateway `node` |

OpenClaw documents four separate desktop paths: PeekabooBridge, native `computer`, Codex Computer Use, and direct `cua-driver mcp`. Native `computer` requires a vision-capable model. A failed CUA action is never retried through Peekaboo.

Prior checkpoint: a 4.11.1 CLI attached to an older embedded host would be limited by that host. Embedded OpenClaw strings now include `textSelection` and `select-text`, so the older claim that selection is absent from the host must be rechecked after an approved launch. The host was not started here.

### 5.2 Screenshot and accessibility perception

Documented:

- `see` captures pixels, AX metadata, optional annotation, and a producer-bound `ps1_` snapshot.
- `inspect_ui` reads AX without a screenshot.
- `see --tree --no-screenshot` is the text-tree path.
- `see` MCP responses include an inline image. Text-only models cannot consume that `see` path as currently documented.
- `ocr: true` adds local Apple Vision text. OCR rows are non-actionable.
- Observation does not activate the target by default.
- Pixels and AX are not one atomic snapshot.
- Fresh complete exact-window observations can include `selected_text_range` for the uniquely focused field.

### 5.3 Coordinate and element interaction

Documented:

- `click` accepts an element ID, query, or coordinates.
- Background element clicks can use Accessibility. Background coordinate clicks need a fresh exact-window snapshot.
- Coordinate space is global logical points by default, with `image_pixels` and `normalized` options. This differs from Cua window screenshot pixels.
- Element IDs are snapshot-local and change after UI updates.
- OpenClaw CUA refs and Peekaboo refs are incompatible.

### 5.4 Mouse, keyboard, menu, and application control

Documented CLI/MCP:

- Mouse: click, double, triple, right, middle, scroll, drag, move. Long-press and modifier-click require foreground.
- Keyboard: `type` and `press`. Background typing on MCP requires a fresh exact non-dialog snapshot.
- Menus: `menu list` and `menu click` by item or path, background AX by default. Window-targeted menus need foreground.
- Apps: `app list`, launch, quit, hide, switch, focus. Launch, switch, and focus require foreground. Background launch is a verified no-op if the app is already running.
- Windows: list, focus, close, move, resize.
- Dialogs, Dock, Spaces, and clipboard exist on the CLI. Clipboard MCP is not required for the first comparison.

### 5.5 Text selection and editing

Documented latest Peekaboo, not demonstrated here:

- `select-text` / MCP `select_text` writes only `AXSelectedTextRange`.
- It does not focus, type, or use the clipboard.
- The element must expose readable nonsecure text, a readable selection, and a settable range.
- Missing or ambiguous literal matches refuse. Success requires the requested range and unchanged text.
- Unconfirmed writes are indeterminate and retry-unsafe.
- There is no keyboard fallback.
- `type --clear` prefers AX replacement on native fields. 4.11.1 added confirmation so agents do not type twice.
- Background `press` Cmd+A can use focused-field AX selection and still reports unverified effect.

If a later isolated test confirms this on a disposable TextEdit fixture, Peekaboo would close the selection gap that Cua 0.37.0 left open. That result is not claimed now.

### 5.6 Permission boundaries and isolation

Documented Peekaboo:

- macOS 15+.
- Screen Recording and Accessibility required.
- Event Synthesizing optional, needed for background keyboard, some scrolls, background drag, and foreground synthetic pointer input.
- Apple Events Automation is not required.
- Bridge grants belong to the host process, not necessarily the CLI.
- MCP can filter tools with `PEEKABOO_ALLOW_TOOLS` and `PEEKABOO_DISABLE_TOOLS`.
- Prior checkpoint found no Peekaboo application allowlist comparable to the Cua bounded manifest.
- Peekaboo cannot see OpenClaw approval panels. That guard does not cover CUA.

Current host grants belong to `CuaDriver.app`. A Peekaboo evaluation would need its own approved permission owner. This proposal does not grant any.

### 5.7 Procedural demonstration and replay

Documented:

- `capture live`, `capture action`, and `capture video` save frames, a contact sheet, and metadata. `capture action` records a child command, not a human mouse and keyboard performance.
- Peekaboo `learn` prints the Agent guide. It is not a demonstration recorder.
- Peekaboo `agent` is a model loop with resumable sessions. Replay after a failed final turn is documented as unsafe.
- Cua recording and `replay_trajectory` replay agent tool turns. They are denied here.

Human demonstration capture and compiled replay remain unimplemented. Neither engine currently supplies that product capability in the installed or documented form.

## 6. Integration architecture

### 6.1 Is the custom adapter still necessary?

Yes, for the current text-only 4B evaluation, and probably for any later driver until a compact text-only surface is proven.

Reasons:

1. Raw Cua 0.37.0 schemas do not fit the 16k context. Prior estimate: 62 tools about 46k tokens.
2. Documented 0.87.0 packed MCP becomes the full individual registry under `--text-only`.
3. Peekaboo MCP is also a multi-tool catalog, and `see` always returns an image.
4. Native OpenClaw `computer` requires vision and has no current per-app allowlist.
5. Lease, cancel, deadlines, outcomes, and observe-before-retry are not provided by OpenClaw's current `desktop__act` classification.

The adapter should stay a thin reliability and policy harness. It should not grow into a TextEdit-specific editor.

### 6.2 Reliability features that should remain engine-independent

These belong above Cua, Peekaboo, or a future driver:

- Human lease, owner, expiry, and unlock checks.
- Application allowlist and desktop-display refusal.
- One in-flight mutation, file lock, and cancel admission.
- Per-call and per-action deadlines inside the OpenClaw timeout.
- `operation_id` and outcomes: `not_started`, `verified_success`, `verified_failure`, `cancelled`, `unknown`.
- Observe-before-retry after cancel, timeout, or unverified dispatch.
- Duplicate-action prevention after verified success.
- Separate reporting of visible content, edited indicators, and save evidence.
- Refusal of foreground escalation unless a later approval explicitly allows it.
- Exact postcondition checks owned by the harness, not by a driver's `ok`.

Engine-specific features that should stay below that harness: snapshot IDs, delivery mode, AX versus pixel routing, and native verification predicates.

### 6.3 Can Peekaboo and Cua complement each other?

They can complement a later architecture. They should not share one live action session.

Documented reasons they are not drop-in substitutes:

- Different coordinate spaces and element-reference formats.
- OpenClaw native computer use treats them as alternative providers and never retries CUA through Peekaboo.
- Cua 0.37.0 has a bounded manifest and policy. Peekaboo documents tool filters and no equivalent app allowlist.
- Peekaboo documents `select_text`. Cua currently documents typing into the existing selection.
- Cua can omit screenshots. Peekaboo `see` cannot. Peekaboo `inspect_ui` can.

A safe complementary design is sequential and exclusive:

1. One engine owns the desktop for one isolated trial.
2. The harness keeps lease, allowlist, outcomes, and verification.
3. A later capability matrix can assign selection, menus, OCR, or batching to the engine that actually demonstrates them.
4. Mixed in-flight control of the same window is refused.

Complementarity is a hypothesis for isolated comparison. It is not an approved mixed runtime.

## 7. Comparative benchmark design

No benchmark was run for this proposal. The plans below are isolated, operator-started, and require later approval before any new app, permission, install, or Molty assignment.

### 7.1 Shared rules

- Disposable fixtures only. Do not use receiving-note.txt, personal documents, mail, or production data.
- One engine per trial. Stop the other engine's mutation path.
- Background delivery first. Foreground only if a later approval allows it.
- Record documented expectation, then demonstrated result, then limitation class: inherent, policy, or harness.
- Success is an independent postcondition, not a tool `ok`.
- After any unverified, cancelled, or timed-out action, observe before retry.
- Keep Cua 0.37.0, adapter v0.3, model, timeout, and current allowlists unchanged until a named stage is approved.
- Do not load extra models. Do not attach the personal Chrome session. Do not connect messaging accounts.

### 7.2 Fixture set

| ID | Fixture | Current allowlist | Purpose |
| --- | --- | --- | --- |
| B1 | Calculator already running, display `0` | yes | Calculator operation |
| B2 | Disposable TextEdit document with unique token and repeated token | yes | Text selection and replacement |
| B3 | Same TextEdit fixture, `cmd+s` after a known edit | yes | Keyboard shortcuts |
| B4 | TextEdit and Calculator both open | yes, limited | Application switching among already approved apps |
| B5 | Disposable spreadsheet | no. Needs later app approval | Spreadsheet editing |
| B6 | Disposable form window | no. Needs later fixture app | Form completion |
| B7 | TextEdit or Calculator menu path that does not quit or save-as over personal files | current apps, but `invoke_menu` is denied | Menu interaction |
| B8 | Disposable window whose target is unlabeled in AX and visible in pixels | later approval. Perception stays uninstalled unless approved | Visual-only target identification |
| B9 | Any B1 or B2 action with cancel or duplicate retry | yes, with lease | Cancellation and duplicate-action prevention |

B5 through B8 cannot run under the current allowlist. They are design rows, not a request to expand apps now.

### 7.3 Per-task protocol

For each engine under test:

1. Snapshot hashes, daemon or host identity, permissions owner, and frontmost app.
2. Observe with the engine's text path if the model would be text-only. Record whether an image was required.
3. Perform the minimum action sequence.
4. Reobserve. Compare the independent oracle: Calculator display, TextEdit document text and selection if readable, saved fixture bytes, frontmost app, and whether the operator's cursor or frontmost app changed.
5. Repeat the same successful write once. The harness must not apply it twice.
6. On a separate run, cancel during the action. The oracle must show either no change or an `unknown` outcome that blocks retry until observe.
7. Restore the fixture. Leave receiving-note.txt untouched.

### 7.4 Task oracles

| Task | Pass condition | Fail or block |
| --- | --- | --- |
| Calculator | Display shows the expected value. Frontmost app unchanged on background trial | Wrong value, focus steal, or unverified click treated as success |
| Text selection and replacement | Exact expected document. Repeated token refused. Selection either read back or independently marked by the operator | Partial replace, duplicate insert, or assumed selection |
| Keyboard shortcuts | Shortcut effect observed. `cmd+s` followed by operator disk read | Shortcut reported delivered with no effect, or save inferred from a title mismatch |
| Application switching | Requested approved app becomes the action target without acting on the previous app | Input lands in the wrong app. `cmd+tab` remains refused unless later approved |
| Spreadsheet | Edited cell value matches. Adjacent cells unchanged | Needs Numbers or another approved app |
| Form completion | Each field has the expected value. Submit only if the fixture is disposable | Needs a later fixture app |
| Menu interaction | Named menu command effect observed. Disabled item refused | Pixel fallback, wrong item, or silent success |
| Visual-only target | Target identified without a usable AX row, then acted, then verified | Requires screenshot path and likely a later vision or OCR approval |
| Cancel and duplicates | Cancel stops further mutation. Identical retry after verified success does not write again | A1-D class failure: timeout reported, mutation continues |

### 7.5 Isolated stages requiring separate approval

| Stage | What would be approved | What stays forbidden |
| --- | --- | --- |
| E0 | This proposal only | Any install, grant, lease, or Molty assignment |
| E1 | Isolated Cua 0.37.0 engine trials on B1–B4 and B9, no model | Adapter rewrite, TextEdit navigation work, allowlist expansion |
| E2 | Optional read-only source inspection of an approved Cua 0.87.0 download in a sibling research directory, still no daemon replacement | Replacing `/Applications/CuaDriver.app` or the running 0.37.0 daemon |
| E3 | Isolated Peekaboo install and permission grant to an approved owner, then B1–B4 and B9 with no model | OpenClaw.app launch, personal accounts, mixed Cua+Peekaboo control |
| E4 | Same fixtures, sequential engines, same harness outcomes | Declaring a winner from documentation alone |
| E5 | Later app approvals for B5–B8 | Production data, personal browser, extra models unless separately approved |
| E6 | Optional text-only model-in-the-loop on the winning harness | Native OpenClaw `computer` unless vision and tool policy are separately approved |

E1 can use the current Cua grants. E3 cannot, unless a later review decides Peekaboo may receive new TCC grants.

### 7.6 What this phase will not do

- Optimize `replace_text` navigation.
- Treat TextEdit editing as the product goal.
- Install Peekaboo or Cua 0.87.0.
- Upgrade the running driver.
- Grant Screen Recording, Accessibility, or Event Synthesizing to a new process.
- Start OpenClaw.app or Peekaboo Bridge.
- Issue a desktop lease.
- Assign Molty.
- Implement LocalPilot.

## 8. Findings

1. Adapter v0.3 is preserved as the accepted experimental baseline. Reliability evidence and rollback copies remain intact.
2. Cua 0.37.0 already contains general computer-use tools that current policy excludes: `run_steps`, `hotkey`, `verify_state`, `invoke_menu`, `launch_app`, and recording.
3. The important Cua selection gap is inherent to the exposed 0.37.0 tools and is still undocumented as a setter in latest Cua docs.
4. Latest Cua 0.87.0 adds packed MCP, `--text-only`, and many driver fixes. Those packed tools do not remove the need for a text-only harness on this model.
5. Peekaboo documents capabilities Cua currently lacks or excludes: `select_text`, local OCR, menu path clicks, and a 4.11.1 type-confirmation fix. None of that is demonstrated here.
6. Peekaboo `see` always returns an image. A text-only Peekaboo path would have to use AX inspection, not `see`.
7. The custom adapter remains necessary as a compact, leased, cancel-aware harness.
8. Reliability belongs above the engine. Peekaboo and Cua may complement each other only as exclusive sequential backends.
9. Comparative benchmarks are designed. They are not authorized to run.

## 9. Open questions

- Does installed OpenClaw.app embed Peekaboo 4.9.6, a later host, or a mixed set of capabilities? Strings show `textSelection`, but the version was not reconfirmed and the app was not launched.
- Does Cua 0.87.0 still serve `verify_state` and `hotkey` under `--legacy-mcp`?
- Can Peekaboo `inspect_ui` plus `select_text` replace unique TextEdit spans without keyboard navigation?
- Can either engine complete Calculator, shortcut, and menu tasks without a model, under background delivery?
- Would a 4B text-only model use a compact Peekaboo or Cua 0.87.0 surface more reliably than adapter v0.3?
- Is visual-only identification possible here without a new model or the frozen perception extension?

## 10. Stop

This proposal stops for human review. The next action requires explicit approval of a named isolated stage. No software was installed or upgraded. No permission was expanded. No Molty assignment was issued. Current configuration and evidence were preserved. LocalPilot was not implemented.
