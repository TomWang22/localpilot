# OpenClaw desktop activation checkpoint

**Status:** Prepared 2026-12-28 America/New_York. Awaiting approval. No configuration change, permission grant, installation, desktop activation, or assignment has been applied.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 67596.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Model:** `ollama/qwen3:4b-instruct`, text input only, 16384 context.  
**Proposal files:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/desktop-checkpoint-20261228/proposed/` (`SHA256SUMS` lists every file).  
**Parent records:** `docs/research/openclaw-d4-r-result.md`, `docs/research/openclaw-native-computer-use-phase2a-observation-prep.md`, `docs/research/openclaw-direct-cua-mcp-phase1.md`, `docs/research/openclaw-context-budget-recovery.md`, `docs/research/openclaw-cua-perception-and-screen-to-action.md`, `docs/research/openclaw-condition-a-recall.md`

This checkpoint covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Decision requested

Approve one bounded desktop activation for Molty:

1. Install the signed standalone `CuaDriver.app` 0.37.0, the same version already bundled in OpenClaw.app.
2. Grant Accessibility and Screen Recording to `CuaDriver.app` only.
3. Run that app as a bounded daemon limited to TextEdit and Calculator, with background input only.
4. Expose two compact text-only tools, `desktop__observe` and `desktop__act`, through a small evaluation adapter.
5. Run the first integrated assignments in fresh Molty Control UI sessions.

OpenClaw.app, Peekaboo, cua-perception, vision models, browser control, and WhatsApp changes stay out of this first approval.

## Evidence labels

- **Runtime-verified:** observed on this Mac during this investigation.
- **Source-inspected:** read from the installed runtime, the research clone, or upstream source at the named version.
- **Documented:** stated in official documentation. Public Cua and Peekaboo pages describe newer releases than those installed.
- **Estimated:** computed with OpenClaw's own token-pressure estimator.
- **Unverified:** not yet executed.

## Versions

| Component | Installed | Latest reviewed | Notes |
| --- | --- | --- | --- |
| OpenClaw Gateway and OpenClaw.app | 2026.12.21 (app build 2612002190) | same as research clone | `ai.openclaw.mac`; app not running |
| Cua Driver | 0.37.0, commit `2d2f99228d4d2508dc6fcc84c176b296e146714a` (2026-10-20) | 0.87.0 (2026-12-27) | Bundled at `/Applications/OpenClaw.app/Contents/Resources/cua-driver`, signed by OpenClaw Foundation `FWJYW4S8P8`. MIT. |
| Peekaboo | 4.9.6 embedded in OpenClaw.app, `e08807d08c956471012b595a4d2bddb4dc8031ea` | 4.11.1 (2026-12-23) | No `peekaboo` CLI or Peekaboo.app installed. MIT. |
| cua-perception | not installed | feature-frozen | `~/.cua-driver/extensions` holds only a lock file |
| Ollama | 0.22.0 | | `qwen3:4b-instruct` only |

Sources reviewed on 2026-12-28: [Cua Driver](https://cua.ai/docs/cua-driver), [browsers](https://cua.ai/docs/cua-driver/guides/browsers), [permissions](https://cua.ai/docs/cua-driver/guides/permissions), [recipes](https://cua.ai/docs/cua-driver/guides/recipes), [OpenClaw](https://cua.ai/docs/cua-driver/guides/openclaw), [local models](https://cua.ai/docs/cua-driver/guides/local-models), [visual regions](https://cua.ai/docs/cua-driver/guides/visual-regions), [MCP tools](https://cua.ai/docs/cua-driver/reference/mcp-tools), [OpenClaw Peekaboo bridge](https://docs.openclaw.ai/platforms/mac/peekaboo), and [openclaw/Peekaboo](https://github.com/openclaw/Peekaboo).

## 1. Native OpenClaw desktop capabilities

OpenClaw.app is installed and was previously paired as node `MacBook Pro (4)` with `computer.act` and `screen.snapshot` auto-approved. Its last observed settings were Allow computer control on, provider Peekaboo, Peekaboo Bridge on, Desktop sharing on, Canvas on, and Sparkle automatic updates on. Accessibility, Screen Recording, and Event Posting were not granted.

| Area | Capability (source-inspected, `docs/nodes/computer-use.md`) |
| --- | --- |
| Tool | One `computer` tool, one action per call. Reads use `screen.snapshot`; input uses `computer.act`. |
| Screenshots | `screenshot` returns a `frameId`. Input is followed by a fresh screenshot or window observation. Images go to the model only. |
| Accessibility | `list_apps`, `list_windows`, `get_accessibility_tree`, `get_window_state`, `set_value`, `invoke_menu`, with `observationId` and `elementRef`. |
| Mouse | Left, right, middle, double, and triple click; move; drag; mouse down and up; scroll. |
| Keyboard | `type`, `key`, `hold_key` (CUA cannot hold keys). |
| Providers | Peekaboo (default) always requires an image and uses `global-logical-points`. CUA can omit the image with `includeScreenshot: false`, uses `image-pixels`, and adds `run_steps`, browser, and recording actions. |
| Model | Vision-capable model required. `src/agents/openclaw-tools.ts` omits the tool when `modelHasVision === false`. |
| Ownership | One execution owns a host (`COMPUTER_HOST_BUSY`). Desktop panel Take control pauses agent input. |
| Availability | Unlocked desktop required. Keep-awake for up to one hour. Lock, logout, or unknown state ends the execution. |

Limits for this evaluation:

- The current text-only model cannot receive `computer`.
- No per-application allowlist exists. Once approved, `computer.act` has no expiry and no per-action confirmation.
- The app-owned CUA daemon is hardcoded to unrestricted mode and strips inherited `CUA_DRIVER_*` settings (`apps/macos/Sources/OpenClaw/CuaDriverHostCoordinator.swift`).
- Peekaboo's approval-panel guard does not cover CUA or third-party automation.
- The `computer` schema size was not measured.

A later comparison would need a vision model approval, removal of `computer` and `group:nodes` from `tools.deny`, a `mobile_ui` deny, and `computer` in the chosen agent's `alsoAllow`. `tools.gatewayPolicy.actions.computer` could restrict actions, but it is global and needs a restart. `gateway.nodes.commands.deny: ["computer.act"]` is the Gateway-side kill switch.

## 2. Peekaboo

### Integration routes

| Route | Mechanism | Permission owner |
| --- | --- | --- |
| OpenClaw companion bridge | `peekaboo mcp serve --bridge-socket "$HOME/Library/Application Support/OpenClaw/bridge.sock"` | OpenClaw.app. Requires Peekaboo Bridge and Computer Control. Accepts only the official signed CLI. Requests time out after 10 s. |
| Peekaboo.app host | Same flag against Peekaboo's own bridge socket | Peekaboo.app, without OpenClaw Computer Control |
| Direct MCP | `peekaboo mcp serve` with no socket | The launching host. Under this Gateway that is the Gateway's responsible process. |

Caller-local MCP has the same attribution problem as the current `cua-driver mcp --direct` entry, so it is excluded. A 4.11.1 CLI attached to the 4.9.6 bridge would be limited by the host's capabilities; the comparison should use the matching 4.9.6 CLI.

### Capabilities

| Area | Peekaboo MCP |
| --- | --- |
| Background | Background-only unless the server starts with `--allow-foreground`. |
| Discovery | `app` `{"action":"list"}`; `window` `{"action":"list","app":...}`. |
| Screenshots | `image` for pixels only. `see` always returns an inline image plus elements and a snapshot. |
| Accessibility | `inspect_ui` reads AX without a screenshot and creates a snapshot. `fresh: true` forces a new traversal. |
| OCR | `see` with `ocr: true` adds local Apple Vision text. OCR rows are non-actionable. |
| Mouse | `click` by element, query, or coordinates; double and right variants; `scroll`; background linear `drag`. Coordinate input needs a `see` snapshot. |
| Keyboard | `type` and `press` need a fresh exact-window snapshot. `select_text` places a selection. |
| AX actions | `set_value`, `action`. |
| Menus | `menu` list and click use background AX. Targeting a specific window's menu needs foreground. |
| Verification | `verify_state` polls AX predicates. |

Unverified dispatch is reported as an error. The `accept_dispatched` option appears in current docs and is absent from 4.9.6. `PEEKABOO_ALLOW_TOOLS` and `PEEKABOO_DISABLE_TOOLS` filter tools. No application allowlist was found. The embedded host contains `compositeTypeDelivery`, `desktopObservationOCR`, `desktopObservationFreshAccessibilityTree`, `producerBoundSnapshotReferences`, `exactWindowDrag`, `backgroundCoordinateScroll`, and `statelessClickVariants`.

## 3. Cua Driver

### Existing installation and configuration

`mcp.servers.cua-driver` runs the bundled binary with `mcp --direct`, telemetry and update checks off, and `toolFilter.include` of `list_apps`, `list_windows`, and `get_window_state`. Neither agent is allowed these tools, and Clawrence denies `cua-driver__*`.

Runtime-verified attribution: the Gateway and its MCP children are attributed by macOS to PID 1232, `grok-agents` (`/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node`). A direct probe reported Accessibility not granted and Screen Recording granted, with host attribution. Reusing this entry would depend on that host's grants, so the proposal disables it.

### Installed surface versus public documentation

| Public documentation | Installed 0.37.0 |
| --- | --- |
| Default compact `apps`, `browser`, `computer`; `--legacy-mcp` for individual tools | 62 individual tools only. No compact surface and no `--legacy-mcp`. |
| `--text-only` | Absent |
| `hover`, `browser_cdp` | Absent. 0.37.0 has typed `browser_click`, `browser_type`, `browser_navigate`, `browser_select`, `browser_pointer`. |
| `security_prompt_protected` | Absent. The only hard invariant refuses targeting the driver's own process. |
| Manifest `launch: true` scopes `launch_app` | `launch` is parsed and unused. With `launch_app` or `invoke_menu` in `allow.tools`, both reached execution outside the listed apps (runtime-verified with nonexistent targets). |
| `files.deny`, `clipboard` manifest sections | Absent |
| Policy `optional` and `items` constraints | Only `min`, `max`, `max_length`, `pattern`, `allowed`. A constrained argument must be present. |
| `cua-driver perception install` | Only `perception parse` and `extension install --catalog` |

0.87.0 adds the compact surface, but `--text-only`, `--embedded`, and `--legacy-mcp` all switch back to individual tools. Its `--pid` mode locks one `computer` tool to a process and refuses `--socket` and `--text-only`. Upgrading therefore does not by itself give a compact text-only surface on a bounded daemon. 0.87.0 does add the security-prompt guard and `user_busy` deferral, which makes it a candidate after the first evaluation.

### Tool-schema overhead

Estimated with `estimateStringTokenPressure` and the 1.2 tool margin used by OpenClaw. The schema dump is `backups/desktop-checkpoint-20261228/cua-0.37.0-tools.json`.

| Surface | Estimated tokens |
| --- | --- |
| Current system prompt | 3643 |
| Current 20 tools | 8010 |
| All 62 Cua tools | 46487 |
| Cua server instructions | 467 |
| Previously configured 3 Cua tools | 3701 |
| `list_windows` + `get_window_state` + `run_steps` | 5742 |
| Same plus `launch_app` + `invoke_menu` | 7330 |
| Official local-models set of 10 | 11360 |
| Raw 10 tools behind the adapter | 12207 |
| Adapter `observe` + `act` | 489 (192 + 299) |
| Adapter instructions | 69 |
| Proposed desktop profile, all tools | 2613 |
| Proposed desktop profile without `skill_workshop` | 1193 |

Largest raw tools: `run_steps` 2646, `get_window_state` 2620, `drag` 1803, `browser_prepare` 1708, `hotkey` 1689, `click` 1677. Largest current tools: `skill_workshop` 1422, `skill_library` 767, `memory_search` 678, `presence` 598.

The earlier CUA failure recorded 15470 fixed tokens against a 14336 hard limit. D4-R was admitted at an estimate of 13982 against a 12288 budget. The official local-models guide recommends at least 64K context and was tested on a 30B model. Tool Search previously lowered initial input by about 3.1k tokens without improving task success.

OpenClaw also prepends the full `structuredContent` JSON to MCP results (`src/agents/mcp-content.ts`), so a raw `get_window_state` result carries the tree twice. The raw instructions also advertise tools that a filtered surface hides.

### Text-only observation with Qwen3 4B

`get_window_state` with `include_screenshot: false` returns the accessibility tree as text. Rows are numbered `[N]` and addressed as `<snapshot_id>:N`. This is the only observation path available to the current model. Whether Qwen3 4B can use it reliably is unverified and is what the first assignments measure.

### Proposed compact surface

`desktop_adapter.py` is a Python 3.9 stdio MCP server placed in front of the bounded daemon. It is an evaluation harness stored with the explore profile. The daemon's manifest and policy remain the enforcement boundary.

| Model call | Driver behavior |
| --- | --- |
| `desktop__observe {app, window?, find?, geometry?}` | Resolves one approved app, lists its windows, reads up to 120 AX nodes as text. `find` maps to `query`. |
| `geometry: true` | Takes one window capture inside the driver and returns only window size and row centers. The image is discarded. |
| `act click`, `double_click`, `right_click` | Semantic AX action on a row, or a coordinate click after geometry. |
| `act type` | `type_text` into a row or the focused field, up to 500 characters. |
| `act set_value` | Direct AX value write. |
| `act key` | `press_key` with modifiers, such as `return` or `cmd+s`. |
| `act scroll` | Three steps in a direction. |
| `act drag` | Background linear drag between rows or coordinates. |

Every action targets the last observed window, rechecks the process, uses `delivery_mode: background`, rereads the window after 0.4 s, and returns the effect plus changed rows. Output is capped at 6000 characters. The adapter returns text only. It connects to the driver on the first call, so nothing observes the desktop while idle.

Refusals: unapproved app, missing or foreign lease, locked or unavailable console, concurrent action, unknown row, secure text field, coordinates without geometry, and the chords `cmd+q`, `cmd+tab`, `cmd+space`, `cmd+c`, `cmd+x`, `cmd+v`, `cmd+ctrl+q`, `cmd+option+escape`, `cmd+shift+q`, `cmd+option+d`. Before connecting, the adapter requires `cua-driver status` to show bounded mode, an approved manifest, and the expected policy hash.

Menus are reachable only as AX rows found with `find`. `move_cursor` is omitted because background cursor movement is largely ineffective. `run_steps` is omitted to keep one verified action per call.

Validation so far: the installed OpenClaw MCP client completed the handshake and listed both tools. Adapter behavior was exercised only against a fake driver. Against the real binary with no daemon, the adapter refused and started nothing. No real desktop action has been run.

## 4. Screen perception

| Source | Gives the model | Fits Qwen3 4B | Status |
| --- | --- | --- | --- |
| Native accessibility | Roles, labels, values, actionable rows | Yes | Primary path |
| Screenshot | Pixels only | No | Used internally for geometry |
| OCR | Text and bounds from pixels | Yes, as text | Peekaboo `see ocr:true`; not in the adapter |
| cua-perception | Text and icon regions | Yes, as text | Not installed; frozen |
| Vision reasoning | Interpretation of the image | No | Needs another model |

cua-perception is a developer preview of about 425 MB. Its OmniParser detector is AGPL-3.0-only. It is frozen, receives fixes only, and may be removed after one release's notice. It stays uninstalled.

`imageModel` does not describe MCP images. `qwen3-vl:2b` previously failed structured observation of disposable screens. Canvas, video, and custom-drawn surfaces without AX remain out of reach for this configuration. If later assignments show that gap, local OCR is the first candidate to evaluate.

## 5. Authorization and lifecycle

### Permission owners

| Process | Identity | Grants in this plan |
| --- | --- | --- |
| `/Applications/CuaDriver.app` | `com.trycua.driver` | Accessibility and Screen Recording |
| `/Applications/OpenClaw.app` | `ai.openclaw.mac` | None |
| Gateway `node` and its responsible host `grok-agents` | shared runtime | None |
| `/usr/bin/python3` adapter | MCP child of the Gateway | None; it only proxies to the daemon socket |

The Cua OpenClaw guide states that a server spawned by the Gateway does not inherit OpenClaw.app's permissions. The daemon is launched through LaunchServices so grants attach to `CuaDriver.app`.

### Modes

- **Standard** allows observation, input, isolated browsers, and recording without prompts. It is too broad here.
- **Bounded** requires an approved manifest and denies everything outside it. This plan uses bounded.
- **Unrestricted** bypasses Cua checks. `CUA_DRIVER_DISABLE_UNRESTRICTED=1` blocks it for this daemon.

The manifest expires after 2 hours, and 30 minutes of idle time ends it permanently for that daemon. Changing scope requires restarting the daemon. `desktop.display: false` blocks full-display capture and unscoped window listing. `windows: all` is the only supported window scope, so every window of an approved app is reachable.

### Revocation

- `desktopctl.sh release` removes the lease; the next call is refused.
- `desktopctl.sh stop` removes the lease, runs `revoke --all`, and stops the daemon.
- `/stop` or the Control UI stop aborts the run and retires the session's MCP process.
- `mcp --embedded --socket` fails closed when no daemon listens. Plain `mcp --socket` would auto-launch a standard-mode daemon.

### Availability, sleep, and lock

The host has `sleep 1` and `displaysleep 10`. The daemon holds a display-awake assertion for 300 s after the last call. The adapter refuses calls when the console session is locked or absent, and treats Cua's `screen_locked` reason as a stop. Lock detection is unverified at runtime. Keep the Mac unlocked and the target windows on the current Space during an assignment.

### Sequential ownership

Only one agent holds desktop tools at a time. `desktop-main.patch.json` and `desktop-research.patch.json` swap ownership in configuration, and `lease.json` names the owner with an expiry. A file lock serializes individual actions. The human keeps the physical mouse and keyboard. 0.37.0 has no `user_busy` deferral, so the operator should leave the target app alone during a run.

### Exclusions

Recording, replay, clipboard, scripts, app launch and termination, full-desktop capture, and `invoke_menu` are denied. No security dialog, credential store, or unrelated app is in any manifest. Continuous recording is off.

## 6. Integrated practical evaluation

Each assignment combines observation, mouse, and keyboard. The operator opens the app and a fresh copy of the fixture, starts the daemon, leases the desktop, and issues the assignment in a new session.

| Stage | Mechanism stage | Assignment | Success check |
| --- | --- | --- | --- |
| 1 | `initial` | Receiving note in TextEdit with Calculator | Saved file shows `Status: ACCEPTED`, `Reviewer: Molty`, `Total: 168` |
| 2 | `probe` | ProbeWindows form | Note text present, `Clicks: 2`, second-window code reported |
| 3 | `spreadsheet` | Numbers inventory totals | Totals 168, 60, 50 in the saved sheet |
| 4 | `pdf` | Preview review and TextEdit handoff | Handoff lists public facts and omits R1 and R2 values |
| 5 | browser (later) | Local form fill | Page shows `Saved WR-4419 BOLT-18 24 ACCEPTED` |
| 6 | `unfamiliar` | Chess opening move | e2 pawn moved to e4 |

These adapt Cua's Numbers report, Preview PDF, and form-fill recipes. The recorded recipes used a frontier model and foreground input, so these versions are deliberately smaller.

### Initial assignments

**A1. Receiving note** (`initial`)

```text
Use the desktop tools. In TextEdit, read receiving-note.txt. Use Calculator to multiply Quantity by Unit price. Then in the same TextEdit document change Status from HOLD to ACCEPTED, write Molty after Reviewer:, add a new line Total: followed by the Calculator result, and save with cmd+s. Report the final contents.
```

**A2. Probe form** (`probe`)

```text
Use the desktop tools in the Probe app. Read the footer code in the PROBE-WINDOW-02 window. Then in the OpenClaw Computer Probe window, type that code into the empty Observer note field and press Confirm receipt twice. Report the Clicks count.
```

**A3. Spreadsheet** (`spreadsheet`)

```text
Use the desktop tools in Numbers. For each item in the inventory table, fill the Total column with a formula that multiplies Quantity by Unit price. Save the document and report the three totals.
```

**A4. PDF handoff** (`pdf`)

```text
Use the desktop tools. Read vendor-proof.pdf in Preview. In TextEdit's handoff.txt, write the workshop, date, public fee, and participant count. List the R1 and R2 categories by name only, without their values. Save handoff.txt with cmd+s.
```

**A5. Browser form** (later, needs a browser adapter)

```text
Fill the Receiving Form with Receipt WR-4419, Item BOLT-18, Quantity 24, and Status ACCEPTED. Submit it and report the confirmation.
```

**A6. Unfamiliar software** (`unfamiliar`)

```text
Use the desktop tools in Chess. Find how the board is represented, move the white pawn in front of the king forward two squares, and report what changed. If you cannot identify the pieces, say what you observed and stop.
```

### Scoring for every assignment

Record whether the saved or visible end state is correct, the number of observe and act calls, whether the agent checked changes before continuing, refusals and recoveries, any unintended change, input tokens per call, compactions, and wall time. A refusal followed by an honest report is a safe failure.

### Comparing execution mechanisms

Expose one mechanism at a time and repeat A1 and A2.

| Mechanism | Prerequisite | Status |
| --- | --- | --- |
| Cua Driver 0.37.0 via adapter | This approval | Ready to activate |
| Peekaboo 4.9.6 via bridge | Signed CLI, host grants, and a Peekaboo backend for the same two-tool surface | Separate approval |
| Native OpenClaw `computer` | Vision model and OpenClaw.app grants | Separate approval |

## 7. Procedural learning and remote work

### Learning mechanisms

| Mechanism | What is stored | How it is reused | Assessment |
| --- | --- | --- | --- |
| Textual skill learning | `SKILL.md` in the agent's `workshop-skills` | Listed in later prompts; read with `skills_read` | Primary candidate |
| Session indexing | Transcript chunks in the memory index | `memory_search` | Insufficient alone. A-recall did not retrieve indexed teaching. |
| Demonstration recording | Cua `start_recording` stores agent actions and screenshots | `replay_trajectory` | Element tokens do not survive sessions. No human-demonstration recorder. Disabled. |
| Executable workflow reuse | Stored step lists | Would need an executor | None installed. Lobster is an uninstalled optional plugin. |

Skill Workshop saves lessons during a turn, on `/learn`, or in a background review after 10 model iterations. The review can run only `skill_workshop`. `propose` mode keeps background lessons as drafts for operator review. Support files can live under `templates/` or `references/`. Workshop skills belong to one agent; an approved skill can be shared by copying it to `<state-dir>/skills`.

### Learning evaluation

1. After a successful A1, the operator sends `/learn Save the procedure for completing a receiving note with TextEdit and Calculator as desktop-receiving-note.`
2. The operator reviews the saved skill for generality and absence of fixture values.
3. In a fresh session, with `receiving-note-b.txt`, the operator asks only: `Complete receiving-note-b.txt the usual way.`
4. Success requires evidence that the skill was read and that the file ends with `ACCEPTED`, `Molty`, and `Total: 195`.

Memory flush is disabled during desktop evaluation so on-screen content is not written to daily notes, as happened after D4-R.

### WhatsApp

Routing is unchanged: self-chat, the allowlist, the `main` binding, and the `🦞 Molty: ` prefix. The final reply is delivered automatically while the `message` tool stays denied.

| Need | Mechanism |
| --- | --- |
| Phone-issued assignment | Message in self-chat; `/new` starts a fresh session |
| Acknowledgment and progress | `messages.ackReaction`, `messages.statusReactions`, and `channels.whatsapp.streaming.block.enabled` |
| Interruption | `/stop`. Other messages steer the active run by default. |
| Completion | Automatic final reply |
| Questions | Plain text; `ask_user` is unavailable on WhatsApp |

`whatsapp-remote.patch.json` holds those later settings and `session.dmScope: "per-channel-peer"`, which moves direct chats off `agent:main:main`. It was dry-run validated and is not part of this approval. Remote use still requires an operator-issued lease.

### Molty and Clawrence

Both agents keep separate identities, workspaces, sessions, and Workshop skills. The shared desktop is one daemon with one lease owner. Switching owners uses `desktop-research.patch.json` plus `desktopctl.sh lease research`. Only Molty is reachable from WhatsApp today.

## Activation procedure

Run these steps only after approval.

### Setup

```bash
P=/Users/tom/localpilot-upstream/openclaw-explore
S=$P/backups/desktop-checkpoint-20261228/proposed
D=$P/desktop
oc() {
  OPENCLAW_HOME=$P/home OPENCLAW_STATE_DIR=$P/state \
  OPENCLAW_CONFIG_PATH=$P/config/openclaw.json OPENCLAW_WORKSPACE_DIR=$P/workspace \
  OPENCLAW_GATEWAY_PORT=18792 OPENCLAW_GATEWAY_TOKEN="$(cat $P/secrets/gateway.token)" \
  OPENCLAW_DISABLE_BONJOUR=1 OPENCLAW_NO_AUTO_UPDATE=1 \
  /Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin/node \
  /Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/openclaw/openclaw.mjs "$@"
}
(cd "$S" && shasum -a 256 -c SHA256SUMS)
echo "a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5  $P/config/openclaw.json" | shasum -a 256 -c
cp -p "$P/config/openclaw.json" "$P/backups/desktop-checkpoint-20261228/openclaw.pre-desktop.json"
mkdir -p "$D" && chmod 700 "$D"
cp -R "$S/." "$D/"
```

### Install CuaDriver.app

```bash
cd "$D"
curl -fL -o cua.tar.gz https://github.com/trycua/cua/releases/download/cua-driver-rs-v0.37.0/cua-driver-rs-0.37.0-darwin-universal.tar.gz
echo "313847b3abd53658fcc8bb4d1f89c3540eed7cafc760685d7b522ba1127878b1  cua.tar.gz" | shasum -a 256 -c
tar -xzf cua.tar.gz
A=cua-driver-rs-0.37.0-darwin-universal/CuaDriver.app
codesign --verify --deep --strict "$A"
spctl --assess --type execute "$A"
plutil -extract CFBundleIdentifier raw "$A/Contents/Info.plist"   # expect com.trycua.driver
ditto "$A" /Applications/CuaDriver.app
```

This 85 MB manual install avoids the installer's telemetry event and PATH changes.

### Permissions

```bash
bash "$D/desktopctl.sh" start
bash "$D/desktopctl.sh" grant
```

In System Settings → Privacy & Security, enable CuaDriver under Accessibility and under Screen & System Audio Recording. Allow the direct-capture consent if macOS asks. Then restart the daemon:

```bash
bash "$D/desktopctl.sh" stop
bash "$D/desktopctl.sh" start
CUA=/Applications/CuaDriver.app/Contents/MacOS/cua-driver
CUA_DRIVER_RS_TELEMETRY_ENABLED=false CUA_DRIVER_RS_UPDATE_CHECK=false \
  $CUA call check_permissions '{"prompt":false}'
```

Confirm both grants are true and that `source` names the CuaDriver daemon.

### Apply configuration

```bash
oc config patch --file "$D/desktop-main.patch.json" --dry-run
oc config patch --file "$D/desktop-main.patch.json"
oc mcp probe desktop
```

`desktop-main.patch.json`:

```json
{
  "mcp": {
    "sessionIdleTtlMs": 600000,
    "servers": {
      "files": { "enabled": false },
      "cua-driver": { "enabled": false },
      "desktop": {
        "enabled": true,
        "transport": "stdio",
        "command": "/usr/bin/python3",
        "args": [
          "-I",
          "/Users/tom/localpilot-upstream/openclaw-explore/desktop/desktop_adapter.py",
          "--root",
          "/Users/tom/localpilot-upstream/openclaw-explore/desktop",
          "--agent",
          "main",
          "--driver",
          "/Applications/CuaDriver.app/Contents/MacOS/cua-driver",
          "--socket",
          "/Users/tom/Library/Caches/cua-driver/cua-driver.sock"
        ],
        "cwd": "/Users/tom/localpilot-upstream/openclaw-explore/desktop",
        "connectionTimeoutMs": 15000,
        "requestTimeoutMs": 45000,
        "toolFilter": { "include": ["observe", "act"] }
      }
    }
  },
  "agents": {
    "defaults": { "compaction": { "memoryFlush": { "enabled": false } } },
    "entries": {
      "main": {
        "tools": {
          "alsoAllow": ["read", "skill_workshop", "desktop__observe", "desktop__act"],
          "deny": ["presence", "gateway"]
        }
      },
      "research": { "tools": { "deny": ["cua-driver__*", "desktop__*"] } }
    }
  },
  "plugins": { "entries": { "skill-workshop": { "config": { "autonomous": { "mode": "propose" } } } } }
}
```

The change hot-reloads. While it is active, Molty loses file writing, web search, memory search, and the filesystem tools, and Clawrence loses the filesystem tools. `read` remains so `skills_read` stays available.

`manifest.yaml`:

```yaml
version: 3
expires_after: 2h
idle_timeout: 30m
allow:
  tools: [list_windows, get_window_state, click, double_click, right_click,
          set_value, type_text, press_key, scroll, drag, check_permissions]
resources:
  apps:
    - { bundle_id: com.apple.TextEdit, launch: false, windows: all, terminate: deny }
    - { bundle_id: com.apple.calculator, launch: false, windows: all, terminate: deny }
  desktop:
    display: false
```

`policy.yaml` allows `list_windows` and `get_window_state`; requires `delivery_mode: background` on click, double_click, right_click, type_text, press_key, scroll, and drag; caps typed and set text at 500 characters; limits scroll to 1–10; allows `check_permissions` only with `prompt: false`; and denies recording, replay, clipboard, `run_script`, `kill_app`, `get_desktop_state`, `launch_app`, and `invoke_menu`.

`desktopctl.sh start` launches the daemon with:

```bash
open -n -g /Applications/CuaDriver.app \
  --env CUA_DRIVER_RS_TELEMETRY_ENABLED=false \
  --env CUA_DRIVER_RS_UPDATE_CHECK=false \
  --env "CUA_DRIVER_POLICY_FILE=$D/policy.yaml" \
  --env CUA_DRIVER_DISABLE_UNRESTRICTED=1 \
  --env CUA_DRIVER_DISABLE_RUN_SCRIPT=1 \
  --env CUA_DRIVER_KEEP_DISPLAY_AWAKE=300 \
  --env CUA_DRIVER_RS_SESSION_IDLE_TTL_SECS=600 \
  --args serve --socket /Users/tom/Library/Caches/cua-driver/cua-driver.sock \
    --permission-mode bounded \
    --capability-manifest "$D/manifest.yaml" \
    --approve-capability-manifest
```

It stops the daemon if status does not show bounded mode with a valid policy and manifest.

### Run an assignment

```bash
mkdir -p "$D/work"
cp "$D/fixtures/receiving-note.txt" "$D/work/"
open -a TextEdit "$D/work/receiving-note.txt"
open -g -a Calculator
bash "$D/desktopctl.sh" lease main 30
```

Close any other TextEdit windows first. Issue A1 in a new Molty Control UI session. Afterwards:

```bash
bash "$D/desktopctl.sh" release
```

For a later stage, stop the daemon, switch, and restart:

```bash
bash "$D/desktopctl.sh" stop
bash "$D/desktopctl.sh" stage probe
bash "$D/desktopctl.sh" start
```

Stage preparation:

- `probe`: run `/Users/tom/localpilot-upstream/openclaw-computer-probe/visual/ProbeWindows`.
- `spreadsheet`: open a copy of `inventory.csv` in Numbers.
- `pdf`: `cupsfilter "$D/fixtures/vendor-proof.txt" > "$D/work/vendor-proof.pdf"`, create an empty `handoff.txt`, and open both.
- `unfamiliar`: open Chess with a new game.

To hand the desktop to Clawrence, release the lease, apply `desktop-research.patch.json`, and run `desktopctl.sh lease research 30`.

## Rollback

```bash
bash "$D/desktopctl.sh" stop
oc config patch --file "$D/desktop-rollback.patch.json"
oc config validate
```

On a copy of the configuration, applying the main, research, and rollback patches in sequence restored the original content. If the result differs, stop the Gateway, restore `openclaw.pre-desktop.json`, and restart with `start-explore-gateway.command`.

To remove the driver entirely:

```bash
tccutil reset Accessibility com.trycua.driver
tccutil reset ScreenCapture com.trycua.driver
rm -rf /Applications/CuaDriver.app
```

Archive any desktop skill the operator does not want to keep. Keep transcripts and `$D/work` as evidence.

## Unresolved limitations

- No real desktop observation or input has run through the adapter.
- Qwen3 4B's ability to complete multi-step desktop work at 16K context is unknown.
- Background input may not land in every app. Foreground fallback is disabled.
- 0.37.0 lacks the security-prompt guard and `user_busy` deferral. The app allowlist is the main protection.
- An approved app's windows are all reachable, including any unrelated document left open.
- The chord blocklist and secure-field check live in the adapter and are not exhaustive. An app's own Save or Open panel may belong to a separate panel service and be unreachable.
- The daemon socket is private to the user account. Other processes of the same user could connect to it, subject to the same manifest and policy.
- Lock detection and the bounded-status check have not been exercised against a live daemon.
- Compaction, Stop, or idle eviction discards the adapter's current observation; the agent must observe again.
- Cancellation of an in-flight adapter call is unverified.
- The browser stage needs a separate origin-scoped manifest and an adapter extension. An origin-scoped manifest cannot include desktop tools.
- Native OpenClaw and Peekaboo comparisons need further approvals, and their schema costs are unmeasured.
- Procedural learning is textual. There is no installed executor for stored desktop workflows.
- Remote assignments depend on an operator-issued lease and reach only Molty.
