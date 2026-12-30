# Phase 0B.8 executive summary

**Status:** Phase 0B.8 executed on 2026-12-26 America/New_York. Disposable existing-session attach ran. Extension, Peekaboo, and CUA remained inspect-only.  
**Target:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Mailbox:** the personal Yahoo mailbox was not accessed.  
**Personal Chrome:** not attached. The built-in `user` profile stayed `running: false`.  
**Extension and companion:** not installed. No desktop permission was granted.  
**Models:** no download. No model was loaded. `llama3.1:8b` stayed unloaded.

Companion records:

- `docs/research/phase-0b8-existing-session-results.md`
- `docs/research/phase-0b8-browser-orchestration-analysis.md`
- `docs/research/phase-0b8-extension-security-analysis.md`
- `docs/research/phase-0b8-peekaboo-cua-component-survey.md`
- `docs/research/phase-0b8-native-component-execution-proposal.md`
- `docs/research/phase-0b8-component-reuse-matrix.md`
- `docs/research/phase-0b8-evidence/`

## Accepted Phase 0B.7 distinctions

- Managed-browser infrastructure succeeded.
- Autonomous browser execution failed.
- Existing-session attachment was unverified before this phase.
- Native desktop control remains unverified.
- The incorrect browser profile argument was an orchestration failure.
- Browser hostname configuration has not demonstrated an enforceable origin boundary.

Previous evidence was preserved. The failed 0B.7 agent benchmark was not repeated unchanged.

## Answers

**Can OpenClaw operate an already-open authenticated disposable Chrome tab?**  
Yes, through a custom Chrome MCP existing-session profile that names the disposable `userDataDir`. After attach, CLI search, message open, body read, return navigation, and pagination succeeded on the signed-in EvalMail tab. Chrome pid `73559` stayed the same process.

**Did attach discover and preserve the already-running browser?**  
Yes for the inspect-page path, after a setup relaunch. The first auto-connect attempt failed because Chrome had been started with `--remote-debugging-port` and had not written `DevToolsActivePort`. The later inspect-enabled relaunch wrote that file. Attach then succeeded without restarting pid `73559`.

**Was the synthetic session preserved across attach?**  
Partly. The first inspect relaunch lost the signed-in inbox and landed on the login page. After the session was restored on the already-running Chrome, detach and reattach preserved `Signed in as eval.operator` and the inbox URL. Cookie values were not read.

**Can attach be limited to the EvalMail tab?**  
No. The decoy tab was listed and snapshotted. Chrome MCP attach is profile-scoped.

**Does `browser stop` revoke further access?**  
No. Stop left Chrome running and marked the profile not running. A later `browser tabs` call listed the live decoy and inbox again. Source shows Chrome MCP reachability lists tabs through the MCP path. A later snapshot without a target timed out and left the profile not running.

**Did supported configuration remove the 0B.7 profile-selection failure?**  
The failure was analyzed. The bounded agent retry was not run. Swap used stayed above 6800 MB, so the stricter model-load rule blocked inference.

**Can Peekaboo or CUA operate an existing application independently of OpenClaw?**  
Documented yes, and not runtime-tested here. Peekaboo is not installed. CUA Driver `0.37.0` is present only as an OpenClaw runtime dependency. OpenClaw's vision gate is an agent-tool exposure policy. The drivers themselves can observe through accessibility and screenshots.

## Next meaningful engineering blocker

Existing-session attach can operate a disposable authenticated tab, and it cannot keep that authority on one tab or revoke it durably. Chrome MCP exposes every tab in the attached profile, and stopping the profile does not prevent a later tab listing from seeing the live browser again. The next blocker is an enforceable existing-application scope and revocation boundary, not another unchanged mailbox prompt.

## What this phase does not authorize

- Personal Chrome or Yahoo Mail access
- Extension or companion installation
- Desktop permission grants
- Additional model downloads or `llama3.1:8b`
- Cloud inference
- LocalPilot implementation
