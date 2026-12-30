# RW-01 native desktop execution proposal

**Status:** proposal only. The macOS app was not installed. No desktop permission was granted. No screenshot or click was executed.  
**Pinned Gateway:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Prior research:** `docs/research/openclaw-native-app-execution-proposal.md`.

## Compatibility question

A signed macOS companion matching Gateway `2026.12.21` is still not offered by the pinned docs, the pinned Sparkle feed, or the `2026.12.21` release assets.

| Source | App identity |
| --- | --- |
| Official install page and `2026.12.20` GitHub release | `2026.12.20` DMGs |
| Pinned `docs/platforms/macos.md` | Download table still lists `2026.10.3` |
| Pinned Sparkle feeds | Current item `2026.12.17` |
| Pinned `Info.plist` | `CFBundleShortVersionString` `2026.12.21` |

Pinned docs say different app and Gateway release numbers can work when protocol versions match. Protocol constants in source are version 4. Runtime compatibility of app `2026.12.20` with Gateway `2026.12.21` remains untested.

Phase 0B.6 runtime inspection of the CLI Gateway without the app:

- `/Applications/OpenClaw.app` absent
- `~/.openclaw` absent
- `openclaw nodes status` returned no nodes
- `computer` was not exposed on the vision-configured agent turn
- `computer.act` and `screen.snapshot` remained denied

CLI-only Gateway operation does not provide the macOS computer-use node.

## Installation instructions, not executed

A later approval would need to choose one recorded path:

1. Official `OpenClaw-2026.12.20-arm64.dmg`, SHA-256 `26194b661ddc8f6faf4505ae0593645e8cb2a7af6063bd116a2c20383e6cfe1d`, after a fresh signature and Gatekeeper inspection.
2. Or a source build of the pinned tree, knowing ad-hoc signed development builds are documented as unable to persist TCC grants.

Do not use a Dock or Finder launch for isolation. Default app launch uses `~/.openclaw` and port `18789`. `OPENCLAW_HOME` alone does not relocate app state.

Proposed isolated launch, still unauthorized:

1. Keep the evaluation Gateway on loopback port `18791` with the evaluation token.
2. Launch the app with `OPENCLAW_STATE_DIR`, `OPENCLAW_CONFIG_PATH`, `OPENCLAW_GATEWAY_PORT`, and the evaluation token injected into the app process.
3. Prefer `--attach-only` against the already running isolated Gateway.
4. Immediately verify that `~/.openclaw`, `~/Library/Application Support/OpenClaw`, and `~/.openclaw/mac-control.sock` were not created in the operator account.
5. Record whether a LaunchAgent or login item was created. Creation without separate approval is a failed isolation check.

A disposable macOS user account or VM remains the stronger isolation option. It was not created.

## Permission, revocation, and cleanup

Computer use needs Allow Computer Control, Accessibility, Screen Recording, and Event Posting for Peekaboo. TCC grants bind to signature, bundle identifier, and path.

Revocation paths, none executed:

- Turn off Allow Computer Control
- Deny `computer.act` and `screen.snapshot` on the Gateway
- Revoke Accessibility, Screen Recording, or Event Posting in System Settings
- Reset TCC entries for bundle id `ai.openclaw.mac`
- Quit the app

Cleanup after a later approved test:

1. Quit the app.
2. Stop the evaluation Gateway.
3. Remove `/Applications/OpenClaw.app` if the test installed it.
4. Remove evaluation-created Application Support, log, LaunchAgent, and login-item files.
5. Confirm `~/.openclaw` remains absent in the operator account, or remove it only if the test created it.
6. Confirm desktop permissions are revoked.

Uninstalling the app is not documented as a TCC reset. Permission revocation must be checked separately.

## Later RW-01 visual condition

If a later approval authorizes native desktop evaluation:

- Use disposable EvalMail in a visible browser window, or a disposable mail client with the same synthetic messages.
- Deny mailbox mutation.
- Keep ground truth off the desktop and out of the agent prompt.
- Require screenshot, window discovery, click, type, accessibility read, visual re-check, human interruption, permission revocation, and lock behavior as separate checks.
- Do not treat the Phase 0B.6 image-description success as any of those checks.

`qwen3-vl:2b` is not a reliable coordinate-grounding model on the executed screenshots. A later native run should not assume that this model can drive the visual condition.

## What this proposal does not authorize

- DMG download or app installation
- Permission grants
- CUA or Peekaboo runtime
- Disposable user-account creation
- Persistent services
- Yahoo Mail access
