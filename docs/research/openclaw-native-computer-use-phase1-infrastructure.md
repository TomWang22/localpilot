# OpenClaw native computer use — Phase 1 infrastructure

**Status:** Phase 1 recorded 2026-12-27 America/New_York. Signed `OpenClaw.app` `2026.12.21` is installed and attached to the explore Gateway. macOS Screen Recording, Accessibility, Event Posting, Input Monitoring, Automation, and Full Disk Access were not granted. Agent `computer` tools remain denied. No model was loaded or switched.  
**Target:** OpenClaw `2026.12.21`, research clone and app commit `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Config checksum remained `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`.  
**App:** `/Applications/OpenClaw.app`, bundle `ai.openclaw.mac`.

This record covers OpenClaw only. It does not implement LocalPilot. It does not complete Molty or Clawrence assignments.

## Evidence labels

- **Documented:** installed OpenClaw docs.
- **Source-inspected:** research clone or installed app source.
- **Runtime-verified:** a command, signature check, or UI inspection executed on this Mac during this phase.
- **Blocked:** a required grant or later-stage approval was withheld on purpose.

## Artifact verification

Runtime-verified before and after install:

| Check | Result |
| --- | --- |
| GitHub release | `v2026.12.21`, asset `OpenClaw-2026.12.21-arm64.dmg` |
| Size | `236111096` bytes |
| SHA-256 | `2b2234a6e764f94dbfe561aeeb1eb81bb0c480cb73b9076b6ac03985149293f7`, matching the GitHub asset digest `sha256:2b2234a6…` |
| Architecture | Mach-O arm64 |
| Bundle version | `2026.12.21` / `2612002190` |
| Minimum macOS | `26.2`; host is `26.5.1` (`25F80`) |
| App commit | `OpenClawGitCommit` `65b513ad40242d1357f02104f3d2a30d1681f6d6` |
| Peekaboo commit | `PeekabooSourceCommit` `e08807d08c956471012b595a4d2bddb4dc8031ea` |
| Signature | Developer ID Application: OpenClaw Foundation (`FWJYW4S8P8`) |
| `codesign --verify --deep --strict` | valid on disk; satisfies Designated Requirement |
| Gatekeeper | `spctl --assess --type execute` accepted, `source=Notarized Developer ID` |
| DMG notarization | codesign reports `Notarization Ticket=stapled` |
| `stapler` | unavailable; only Command Line Tools are installed |
| Entitlements | Apple Events, audio input, camera, location. No App Sandbox. |

The DMG remains at `/Users/tom/localpilot-upstream/openclaw-macos-app-2026.12.21/OpenClaw-2026.12.21-arm64.dmg`. The mount was detached after install.

## Installation and launch

Runtime-verified:

- `/Applications/OpenClaw.app` is present.
- The app was launched attach-only with explore `OPENCLAW_HOME`, `OPENCLAW_STATE_DIR`, `OPENCLAW_CONFIG_PATH`, `OPENCLAW_WORKSPACE_DIR`, `OPENCLAW_GATEWAY_PORT=18792`, and the explore token from the token file. The token was not printed.
- Process: `/Applications/OpenClaw.app/Contents/MacOS/OpenClaw --attach-only`, plus `openclaw-node-worker`.
- Explore Gateway PID `26105` remained the listener on `127.0.0.1:18792`. Nothing listened on `18789`.
- No OpenClaw LaunchAgent was installed. Launch at login is off. Keep running when closed is off and disabled.
- Explore config checksum stayed `d9ef67e9…`. Eval, onboard, personal, and invoice-skill checksums stayed unchanged.
- WhatsApp default remained enabled, linked, connected, and healthy.
- Both agents remain Molty (`main`) and Clawrence (`research`). Model remains `ollama/qwen3:4b-instruct`.

First-run UI showed **Welcome to OpenClaw** with **On this Mac** recommended because a Gateway was already running. That path was not used. **Set up later** left the app unconfigured and disconnected the node. Primary was then set back to local, and the app reconnected to `ws://127.0.0.1:18792`.

Relaunch helper: `/Users/tom/localpilot-upstream/openclaw-explore/start-explore-mac-app.command`. Do not open the app from Finder without the explore environment.

## Isolation gaps observed at runtime

These changes happened even with attach-only and explore environment variables:

1. `~/.openclaw` was created. It contains only `mac-control.sock`, `mac-control.sock.lifecycle.lock`, and `mac-control.token`. Source: `MacControlServer` uses `AppProfile.stateDirectoryURL()`, and `AppProfile` follows `OPENCLAW_PROFILE` / the OS home directory, not `OPENCLAW_STATE_DIR`.
2. `~/Library/Application Support/OpenClaw/` was created, including Peekaboo `bridge.sock` and `state/openclaw.sqlite`. Legacy `clawdbot`, `clawdis`, and `moltbot` Application Support links also appeared.
3. App defaults domain `ai.openclaw.mac` was created. Sparkle automatic updates and checks are on. `gatewayHosting` is `app`. Connection mode is now `local`.
4. Node `PATH` includes `/Users/tom/.openclaw/tools/node/npm/bin`. That directory was not present at the last check.
5. Explore state gained `exec-approvals.sock`.

No `~/.openclaw/openclaw.json` and no default Gateway were created.

## Gateway connection and node pairing

Runtime-verified after reconnect:

- `openclaw-mac status --json`: primary mode `local`, connection `connected`, URL `ws://127.0.0.1:18792`, Gateway version `2026.12.21`.
- Dashboard identity: **Owner: This Mac, primary, Connected**.
- Nodes: Known 1, Paired 1, Connected 1. Name `MacBook Pro (4)`. Device ID `e7cf290eb170c7dd1651c16e7fa5604ce60ba38fd7907bef9605d27e8cb79da2`.
- Device roles: `operator`, `node`. Operator scopes include `operator.admin`.
- `nodes pending`: none.
- `computer.status` with `probe: false`: `configured: false`, `available: false`. Host desktop remains disabled.

Pairing workflow on this Gateway:

1. The Mac app connected on loopback with the shared token.
2. Logs show an operator UI connection, then a `role-upgrade` from operator to node.
3. `gateway.nodes.pairing.autoApproveLocal` is unset, so the documented default `true` applied. Device pairing and the command surface were approved with no pending request and no approval prompt.
4. Later capability expansion, command denies, OS permissions, and agent tool policy still apply independently.

Approved node commands include `screen.snapshot` and dangerous `computer.act`, plus `system.run`, `browser.proxy`, `desktop.stream`, and others. Docs: once `computer.act` is approved, it stays available with no per-action confirmation after macOS grants exist.

This phase did not revoke that auto-approved surface. Agent tools still cannot call it.

Manual approval path, if `autoApproveLocal` is later set to `false`:

```bash
openclaw devices list
openclaw devices approve <deviceRequestId>
openclaw nodes pending
openclaw nodes approve <nodeRequestId>
openclaw nodes describe --node <id>
```

Use the explore environment when running those commands. Do not approve a surface expansion until a later stage is authorized.

## Peekaboo and computer capabilities

Runtime-verified:

- Peekaboo is statically linked in the app (`PeekabooAutomationKit`, `PeekabooBridge`). No Peekaboo.app and no `peekaboo` CLI were installed.
- Settings → This Mac → Computer control provider is **Peekaboo**.
- **Allow computer control** is on. The UI text says it starts enabled.
- **Enable Peekaboo Bridge** is on. `bridge.sock` is present.
- **Desktop sharing** is on.
- Bundled `cua-driver` `0.37.0` is present at `Contents/Resources/cua-driver`. `cua-driver permissions status --json` reported daemon not running and status `unknown`. No CUA grant was requested.
- Node caps include `computer` and `screen`.
- Node perms: `computerControl=yes`, `canvas=yes`, `accessibility=no`, `screenRecording=no`, `eventPosting=no`.

Agent `tools.effective` for `agent:main:main` and `agent:research:main`:

- Available: `apply_patch`, `edit`, `gateway`, `ls`, `memory_get`, `memory_search`, `presence`, `read`, `session_status`, `skill_workshop`, `web_fetch`, `web_search`, `write`.
- `computer`, `nodes`, `browser`, and `screen` remain excluded by the minimal profile and `tools.deny`.
- `view_image` and `pdf` remain excluded by the minimal profile.
- MCP `files` remains configured read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe` and not yet connected in the preview.

## Current permission status

Runtime-verified from Settings → This Mac → Permissions. No **Grant…** button was clicked.

| Permission | UI status |
| --- | --- |
| Notifications | Not determined |
| Accessibility | Not granted |
| Screen Recording | Not granted |
| Microphone | Not determined |
| Camera | Not determined |
| Speech Recognition | Not determined |
| Location | Not determined |
| Event Posting | Not granted |

Location access is **Off**. System-wide presence detection is off.

The Permissions page does not list Input Monitoring, Automation, or Full Disk Access. TCC databases remained unreadable without Full Disk Access. Those three grants were not requested.

## Native interface inspected

Runtime-verified UI:

- Menu bar app with Dock icon, Settings via Cmd-, Dashboard settings.
- Settings sections: This Mac, Permissions, Gateway, Channels, Devices, Agents, Models, Plugins, Skills.
- This Mac App: native experience off, Dock icon on, Launch at login off, Quick Chat on (`⌥Space`).
- Capabilities as listed above. Chrome extension setup was visible and not started.

How to inspect later:

1. Start the explore Gateway if needed with `start-explore-gateway.command`.
2. Launch the app with `start-explore-mac-app.command`.
3. If the Dashboard says Gateway not configured, run `openclaw-mac --no-launch primary set --local` while the app still has `OPENCLAW_GATEWAY_PORT=18792`.
4. Open **Settings…** or press Cmd-,. Use **This Mac**, **Permissions**, **Gateway**, and **Devices**. Do not click **Grant…** until a later approved stage.

## Dedicated user or isolated graphical environment

No OS account was created. Current human users are only `tom` plus system accounts. Lume is not installed.

| Option | What it isolates | Trade-off on this Mac |
| --- | --- | --- |
| Existing desktop, current user | Nothing beyond the current OpenClaw denies and missing TCC grants | Realistic. Screenshots would include personal Chrome, WhatsApp, and other windows. Pointer control could act on any unlocked app. |
| Dedicated macOS user | Separate home, TCC, Chrome/WhatsApp profiles, and login session | Stronger privacy. Requires creating an account, which is not approved. TCC grants would have to be repeated. The explore Gateway and token currently belong to `tom`. Loopback is host-wide, but the other user cannot read the `0600` token without extra sharing. |
| Local macOS VM such as Lume | Separate kernel-visible desktop and files | Strongest isolation. Documented Lume path wants about 60 GB free per VM; this host currently has about 45 GB free. Lume is absent. Nested graphics and a second OpenClaw install would be required. |

For later observation-only testing on the existing desktop, hide personal windows and keep only the disposable probe visible. A dedicated user or VM should wait for explicit approval.

## Disposable probe

Created at `/Users/tom/localpilot-upstream/openclaw-computer-probe`. No screenshot or agent run was executed against it.

Known expected results are in `EXPECTED.md`. Visual page: `visual/index.html`. Open later with:

```bash
open /Users/tom/localpilot-upstream/openclaw-computer-probe/visual/index.html
```

`qwen3-vl:2b` remains on disk: ID `0635d9d857d4`, 1.9 GB, architecture `qwen3vl`, Q4_K_M, capabilities completion/vision/tools/thinking. `ollama ps` was empty. The model was not loaded.

## Resource usage

Runtime-verified near the end of this phase:

| Process | RSS | Notes |
| --- | --- | --- |
| Explore Gateway PID 26105 | about 853 MB | already running before the app |
| OpenClaw.app PID 67876 | about 203 MB | attach-only |
| `openclaw-node-worker` PID 67895 | about 568 MB | Mac node |
| Ollama | idle | no model loaded |

Host: 16 GB unified memory. Disk free about 45 GB.

## Next steps for screen-observation-only testing

Stop here until those steps are approved.

1. Keep `computer`, `nodes`, `browser`, and `screen` denied on both agents.
2. Keep Accessibility, Event Posting, Input Monitoring, Automation, and Full Disk Access ungranted.
3. Optionally set `gateway.nodes.pairing.autoApproveLocal: false` before any later pairing change. That config edit is not applied.
4. Hide personal windows. Open only the probe HTML and the synthetic documents.
5. After approval, grant Screen Recording to `/Applications/OpenClaw.app` only.
6. After a separate approval, allow a vision model and expose observation-only `computer` use. Do not enable click or type.
7. Confirm returned observations match `EXPECTED.md` and contain no personal windows.
8. Roll back by re-denying tools and revoking Screen Recording.

Do not grant Accessibility or Event Posting for Stage A. Do not load `qwen3-vl:2b` until that evaluation is approved.
