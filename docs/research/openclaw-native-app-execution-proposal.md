# OpenClaw native macOS app execution proposal

**Status:** research and planning only. This document does not authorize installation, permission grants, or runtime computer use.  
**Pinned Gateway:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Host at research time:** macOS 26.5.1, Apple Silicon. `/Applications/OpenClaw.app` absent. `~/.openclaw` absent.  
**Runtime in this phase:** none. No DMG was downloaded. No permission was granted. No screenshot was captured.

## Official application availability

The official install page lists the macOS desktop app as `v2026.12.20`, requiring macOS 26.2 or later, Apple Silicon or Intel: [Install OpenClaw](https://openclaw.ai/install).

Pinned `v2026.12.21` GitHub release assets include Linux AppImage and Debian packages and release evidence files. They do not include a macOS DMG: [openclaw 2026.12.21](https://github.com/openclaw/openclaw/releases/tag/v2026.12.21).

The nearest official macOS assets are on [openclaw 2026.12.20](https://github.com/openclaw/openclaw/releases/tag/v2026.12.20):

| Asset | Size bytes | SHA-256 |
| --- | --- | --- |
| `OpenClaw-2026.12.20-arm64.dmg` | 280301318 | `26194b661ddc8f6faf4505ae0593645e8cb2a7af6063bd116a2c20383e6cfe1d` |
| `OpenClaw-2026.12.20-x86_64.dmg` | 301874459 | `8dfe2b72d0ec616c20f3d46412bacef0da63f14b7e3a6270a4c0016425ab8b1f` |
| `OpenClaw-2026.12.20.dmg` | 414039858 | `5e3aa11feecefc6bd6d3b0a90fdb564e87e8280dffd7157428587de1c2c4244b` |

Classification: official release listing verified from GitHub metadata. Download, Gatekeeper assessment, and code-signature inspection were not executed. Signed or notarized status is therefore unverified on this host.

Pinned sources disagree on which app build to use:

| Source | App identity |
| --- | --- |
| Pinned `docs/platforms/macos.md` and the installed copy of that file | Download table still lists `2026.10.3` DMGs, and says that if the newest release has no macOS app, use the newest release that does, or build from source |
| Live install page and `2026.12.20` GitHub release | `2026.12.20` DMGs |
| Pinned Sparkle feeds `appcast.xml`, `appcast-arm64.xml`, and `appcast-x86_64.xml` | Current item `2026.12.17`, arm64 enclosure `OpenClaw-2026.12.17-arm64.zip` |
| Pinned `apps/macos/Sources/OpenClaw/Resources/Info.plist` | `CFBundleShortVersionString` `2026.12.21`, bundle id `ai.openclaw.mac`, `LSMinimumSystemVersion` `26.2` |

Classification: 1 for docs and Sparkle; 2 for the source plist; GitHub listing for published assets. A signed companion matching Gateway `2026.12.21` is not offered by the pinned docs, the pinned Sparkle feed, or the `2026.12.21` release assets. Using `2026.10.3` against Gateway `2026.12.21` is a larger version gap than using `2026.12.17` or `2026.12.20`. None of those pairings was runtime-tested.

## Version compatibility with the pinned Gateway

Pinned macOS docs say that different app and Gateway release numbers alone are fine when protocol versions match. An alert appears only when protocol versions differ. Classification: 1.

Source protocol constants are `PROTOCOL_VERSION = 4`, `MIN_CLIENT_PROTOCOL_VERSION = 4`, and `MIN_NODE_PROTOCOL_VERSION = 3` in `packages/gateway-protocol/src/version.ts`. Classification: 2.

Pinned docs also say that **OpenClaw app update required** means the app is too old to read local state. `docs/platforms/mac/bundled-gateway.md` says an independent npm Gateway should match the app version, and an older npm Gateway cannot read state the app already migrated. Classification: 1.

Compatibility of app `2026.12.20` or `2026.12.17` with pinned Gateway `2026.12.21` is therefore documentation-plausible and untested. Classification: 8 for runtime compatibility.

A source build of the pinned tree is another documented path. It was not executed. Ad-hoc signed development builds are documented as unable to persist TCC grants. Classification: 1, from `apps/macos/README.md`.

## Installation and removal, documented only

Documented install path: download the official DMG, place `OpenClaw.app` in `/Applications`, launch it. First run starts a local Gateway and opens onboarding. Classification: 1.

Documented removal:

1. Quit the app.
2. Run `openclaw uninstall` if the CLI remains, selecting the needed scopes.
3. Remove `/Applications/OpenClaw.app` as shown in pinned `docs/install/uninstall.md`.

State, LaunchAgents, and named-profile directories are separate cleanup scopes. Classification: 1.

Pinned uninstall docs mention `/Applications/OpenClaw.app` and `~/Library/LaunchAgents/ai.openclaw.gateway.plist`. They do not mention the login-item file `~/Library/LaunchAgents/ai.openclaw.mac.plist`, `~/Library/Application Support/OpenClaw`, TCC entries, or `~/Library/Logs/OpenClaw`. Classification: 1 for the documented steps; 2 for the login-item path in `LaunchAgentManager.swift`. A later removal plan should list those extra locations explicitly.

None of these steps were executed.

## Required permissions

Computer use on macOS needs:

- OpenClaw **Allow Computer Control**
- Accessibility
- Screen Recording
- Event Posting for Peekaboo

Pinned `docs/nodes/computer-use.md` says Allow Computer Control is enabled by default. Source `isComputerControlEnabled` also defaults an unset preference to true. Classification: 1 and 2.

Pinned computer-use docs say Peekaboo also needs Event Posting. The CUA plugin README get-started list names Accessibility and Screen Recording only. Source `MacNodeRuntime` requires Accessibility, Event Posting, Screen Recording, and Computer Control for the CUA path. Peekaboo `computer.act` still fails with an Event Posting permission error when post-event access is denied. Classification: 1 and 2. A later CUA test should treat Event Posting as required unless runtime evidence shows otherwise.

Pinned permissions docs say TCC grants bind to signature, bundle identifier, and path. Accessibility, Event Posting, input listening, and Screen Recording are separate buckets. Screenshots can succeed while clicks fail. Classification: 1.

Granting Accessibility to a generic `node` binary is documented as a broad runtime permission and should be avoided. Classification: 1.

This phase granted none of these permissions. Classification: 7 for runtime computer use under the current authorization boundary.

## CUA Driver endpoint initialization

On Darwin, `extensions/cua-computer/src/commands.ts` requires app-provided `OPENCLAW_CUA_DRIVER_ENDPOINT`. The value must be JSON with version `1`, an absolute socket path, and an absolute executable `binaryPath`. If the endpoint is missing, CUA reports `COMPUTER_DRIVER_UNAVAILABLE`. Classification: 2.

macOS CUA is app-owned. A CLI-only Gateway without the app endpoint cannot start that driver. Classification: 2. Runtime confirmation remains 8.

Source launch path, classification 2, runtime 8:

- `ComputerControlProvider.current` selects CUA only when stored and the bundled `cua-driver` resource exists.
- `CuaDriverHostCoordinator.makeProcessLaunch` starts `cua-driver serve --embedded --parent-liveness-stdio --no-permissions-gate --socket <path> --host-bundle-id … --permission-mode unrestricted --dangerously-bypass-approvals`.
- The socket directory is created under `~/Library/Application Support/OpenClaw/cua/<16-hex>/` with mode `0700`. That location follows Application Support, not `OPENCLAW_STATE_DIR`.
- The app publishes `OPENCLAW_CUA_DRIVER_ENDPOINT` only after the socket accepts connections and the Accessibility plus Screen Recording snapshot is present.
- Launch environment sets `CUA_DRIVER_RS_TELEMETRY_ENABLED=false` and `CUA_DRIVER_RS_UPDATE_CHECK=false`.

Pinned computer-use docs say the signed app runs the bundled driver and uses OpenClaw's macOS permissions. The driver socket excludes remote clients and other local users. It does not exclude other processes of the same logged-in user. Classification: 1. Source comments say OpenClaw command arming, pairing, and tool policy own authorization because the driver itself is launched unrestricted with approvals bypassed.

## Peekaboo provider initialization

`ComputerControlProvider.current` returns Peekaboo unless CUA is selected and available. The Peekaboo descriptor advertises recording `false`, agent cursor `false`, and multi-display `true`. Classification: 2.

Agent `computer.act` on macOS uses in-process Peekaboo automation services. Peekaboo Bridge is a separate socket host for the `peekaboo` CLI. Classification: 1 and 2.

Source defaults, classification 2:

- Computer Control unset defaults to on.
- Peekaboo Bridge unset defaults to on.
- Launch therefore can start Peekaboo Bridge when the default provider and Computer Control remain enabled.
- A failed CUA action is never retried through Peekaboo. Classification: 1.

Peekaboo initialization at runtime was not executed. Classification: 8.

## Isolated evaluation state

The current evaluation uses dedicated `OPENCLAW_HOME`, `OPENCLAW_STATE_DIR`, `OPENCLAW_CONFIG_PATH`, and workspace paths. That isolation was runtime-verified for the CLI Gateway in earlier phases and again in Track A. The restored evaluation config still binds loopback port `18791` and denies `computer.act` and `screen.snapshot`.

Whether the macOS app can attach to that existing isolated evaluation state is unverified. Classification: 8.

Relevant documented and source constraints:

- Default local app mode starts its own Gateway and uses `~/.openclaw` unless a profile or environment override changes that. Classification: 1.
- Named profiles use `~/.openclaw-<name>`. App README says profiles are not test sandboxes and recommends a clean test account or VM when validation must not change operator state. Classification: 1.
- Docs say that if a Gateway already runs on the configured port, the app connects to it instead. Classification: 1.
- `--attach-only` or `--no-launchd` is the documented attach-only launch. It writes `<state>/disable-launchagent`. Classification: 1 and 2.
- App README also says that to test against an independently managed foreground Gateway, keep Local configuration unchanged and point the app at a separate Remote configuration. Named-profile local mode attaches only to a listener it can identify as its own app child or managed service. Classification: 1. Those paths were not tested.
- `OpenClawPaths` honors `OPENCLAW_STATE_DIR` and `OPENCLAW_CONFIG_PATH`. Default app state uses `FileManager.homeDirectoryForCurrentUser`, not `OPENCLAW_HOME`. Classification: 2. CLI docs say `OPENCLAW_HOME` relocates OpenClaw path defaults. For the macOS app, `OPENCLAW_HOME` alone is not enough to keep default state out of `~/.openclaw`.
- Default Gateway port is `18789`. `OPENCLAW_GATEWAY_PORT` or config `gateway.port` can override it. Classification: 2. A Dock or Finder launch does not inherit the Phase 0B.1 shell environment.
- `docs/platforms/mac/remote.md` says the control socket stays at `~/.openclaw/mac-control.sock`, or `~/.openclaw-<name>/mac-control.sock`, and that `OPENCLAW_STATE_DIR` and `OPENCLAW_CONFIG_PATH` do not move it. Classification: 1.
- CUA and Peekaboo sockets live under `~/Library/Application Support/OpenClaw`. Classification: 1 and 2.
- macOS tests in the pinned tree do set `OPENCLAW_STATE_DIR`. That shows the app code can receive an isolated state directory in tests. It does not prove a packaged app launch against the current evaluation root. Classification: 2 for test usage; 8 for packaged-app runtime.

A later approved test should first prove that launching the app does not create `~/.openclaw`, does not write the default Application Support state, and does not create `mac-control.sock` in the operator home when the evaluation environment is set. That proof does not exist yet. The later launch command should inject `OPENCLAW_STATE_DIR`, `OPENCLAW_CONFIG_PATH`, `OPENCLAW_GATEWAY_PORT`, and the evaluation token into the app process, and should prefer `--attach-only` against the already running isolated Gateway.

## Background services

Documented Mac app first-run behavior starts a Gateway that stops with the app. **Keep OpenClaw running when the app is closed** is off by default. Source `GatewayHosting.resolve` returns `.app` for a bundled app with no existing service. Classification: 1 and 2.

CLI onboarding docs still default **Keep OpenClaw running in the background?** to yes. That is the CLI path, not the Mac app path. Classification: 1.

Login item `~/Library/LaunchAgents/ai.openclaw.mac.plist` is written only when launch-at-login is enabled. Classification: 2.

A later app launch can still create process-scoped services without those toggles:

- bundled Gateway child, unless attach-only succeeds or an existing Gateway is attached
- Mac node worker
- Peekaboo Bridge or CUA daemon when Computer Control remains enabled
- Mac control socket and instance lock
- Sparkle updater on a Developer ID signed bundle, with auto-update defaulting to on

Classification: 1 and 2. Runtime observation remains 8.

Whether a later evaluation launch would create a persistent LaunchAgent depends on onboarding choices and was not observed. Classification: 8. A later test plan must record LaunchAgent or login-item creation as a failure of the no-persistent-service rule unless a later approval explicitly allows it.

## Default OpenClaw home writes

Documented default state is `~/.openclaw`. Application Support `OpenClaw` is used for CUA and Peekaboo sockets. Logs go to `~/Library/Logs/openclaw/gateway.log`. Classification: 1.

A default Dock launch of the companion would create or use `~/.openclaw` even if the evaluation Gateway used the Phase 0B.1 tree. Current host has no `~/.openclaw`. Classification: host observation plus source/docs.

Whether a packaged app honors the evaluation `OPENCLAW_*` overrides without writing those default locations is unverified. Classification: 8.

## Outbound requests

The app documents update checks, Sparkle-style app updates, onboarding provider probes, and optional remote Gateway connections. Classification: 1.

Source Sparkle updater is enabled only for a Developer ID signed bundled app on the default profile. Auto-update defaults to true. Classification: 2.

An app-hosted Gateway would inherit CLI telemetry unless disabled. Pinned `docs/gateway/telemetry.md` documents a default daily `GET https://telemetry.openclaw.ai/api/latest-version`. `update.checkOnStart: false` or `OPENCLAW_NO_AUTO_UPDATE=1` disables update telemetry. `DO_NOT_TRACK=1` does not stop that daily version check. Classification: 1.

CUA driver launch disables CUA telemetry and update checks in source. Classification: 2.

The CLI Gateway in Track A still logged scheduler jobs `update.check` and `update.remote-model-catalog` with update and catalog refresh disabled. Classification: 4 for scheduler invocation; outbound completion unverified.

Native-app outbound behavior was not observed because the app was not installed. Classification: 8.

## Disable or revoke computer access

Documented stop paths:

- Turn off **Allow Computer Control**. Source blocks `computer.act` with `disabledInOpenClaw` when that preference is false.
- Disable the computer plugin on the node
- Deny `computer.act` on the Gateway; deny always wins
- Disable Peekaboo Bridge or switch away from CUA
- Revoke Accessibility, Screen Recording, or Event Posting in System Settings
- Reset TCC entries with `tccutil` for bundle id `ai.openclaw.mac`
- Quit the app so the CUA host can shut down

Once approved, documented `computer.act` stays available with no expiry and no per-action confirmation. Classification: 1. Runtime revocation is 8. Uninstalling the app is not documented as a TCC reset.

## Disposable macOS user account

A disposable macOS user account would provide stronger isolation than a named OpenClaw profile:

- TCC grants would belong to that user
- Default `~/.openclaw` and Application Support writes would stay out of the operator account
- The CUA socket restriction already excludes other local users

Pinned app README recommends a clean test account or VM. Classification: 1. OpenClaw docs do not prescribe a disposable-account procedure for computer use. `docs/install/macos-vm.md` documents a macOS VM for stricter isolation. Named profiles and `OPENCLAW_STATE_DIR` isolate OpenClaw files, not macOS TCC or the interactive desktop. Computer-use docs say CUA does not contain a compromised user account. Classification: 1.

A disposable account was not created. Classification: 8.

## Minimal runtime test plan

Use a disposable application or a dedicated test window. Do not use personal mail, a personal browser profile, or production applications.

Each check is separate. A later screenshot does not prove mouse control. A successful click does not prove visual verification.

| Step | Check | Pass observation | Current status |
| --- | --- | --- | --- |
| 1 | Screenshot acquisition | A `screen.snapshot` or `computer` screenshot returns an image and `frameId` from the disposable target | Not run |
| 2 | Window discovery | `list_windows` returns the disposable window identity | Not run |
| 3 | Mouse interaction | A click on a known control changes that disposable UI | Not run |
| 4 | Keyboard interaction | Typed text appears in a disposable field | Not run |
| 5 | Accessibility-tree acquisition | `get_accessibility_tree` returns element references for the disposable window | Not run |
| 6 | Visual result verification | A later screenshot or accessibility read confirms the intended change | Not run |
| 7 | Human interruption | Take control or Stop ends agent input and does not replay the interrupted action | Not run |
| 8 | Permission revocation | After revoking Screen Recording or Accessibility, the next matching action fails with a permission error | Not run |
| 9 | Desktop-lock behavior | Locking the Mac ends the computer execution; unlock does not resume it | Not run |

Prerequisites for a later approval:

- Official app or recorded source build, with the chosen app version recorded against Gateway `2026.12.21`
- Compatible Gateway protocol
- Vision-capable session model, configured with image input
- Isolated state proof, including `OPENCLAW_STATE_DIR` rather than `OPENCLAW_HOME` alone
- App process launched with the evaluation environment and, if attaching to the isolated Gateway, `--attach-only`
- No persistent LaunchAgent or login item unless separately approved
- Disposable target application
- Human present for interruption and revocation checks
- Record Computer Control, Peekaboo Bridge, Event Posting, Sparkle, and telemetry defaults before the first computer-use action

## What this proposal does not authorize

- DMG download or app installation
- Permission grants
- CUA or Peekaboo runtime
- Disposable user-account creation
- Persistent services
- LocalPilot implementation
