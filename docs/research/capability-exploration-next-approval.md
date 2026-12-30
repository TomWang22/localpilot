# Approval request: next capability-exploration set

**Status:** Approved and executed 2026-12-28 America/New_York. Result: `docs/research/capability-exploration-ad-result.md`.  
**Parent result:** `docs/research/capability-exploration-observation-result.md`

## Request

Approve one consolidated, supervised exploration set covering the next named native-app, menu, keyboard, and limited mutation checks. Keep the primary model unchanged. Restore every temporary policy or manifest change afterward.

## Named set

### A. Native OpenClaw.app activation, no new grants unless a prompt appears

Allowed if approved:

- Launch `/Applications/OpenClaw.app` attach-only against the existing explore Gateway
- Read node connection, advertised computer provider, and permission status
- Leave backend selection unchanged unless this request is later extended
- Quit OpenClaw.app afterward

If macOS presents an Accessibility, Screen Recording, or Event Posting prompt for OpenClaw.app, stop and ask before granting.

Not included: Computer Control provider switch, Peekaboo attach, `computer` tool exposure, or a vision-model primary-model change.

### B. Off-Space keyboard delivery versus menu save

Use a disposable TextEdit document only.

Allowed if approved:

- One background `cmd+s` while the disposable window is off the current Space, if the operator places it there without a silent Space switch by the agent
- After a temporary policy allowance, one `invoke_menu` `["File", "Save"]` on that same disposable document
- Independent disk check after each attempt
- Restore the deny on `invoke_menu` afterward

No Calculator assignment. No `receiving-note.txt`. No foreground delivery in this step.

### C. One background scroll and one disposable dialog observation

Allowed if approved:

- Temporary Preview observation again, screenshot-free
- One background `scroll` in the disposable Preview window
- Open one disposable TextEdit unsaved-change dialog only if needed to observe dialog AX, then dismiss without saving unrelated documents

### D. Managed-browser CLI on a disposable local page

Allowed if approved:

- Start the managed `openclaw` browser profile
- Open a disposable local page
- Snapshot only
- Stop the managed browser afterward

No personal Chrome attach, no Yahoo, no extension install, no agent `browser` exposure unless later named.

## Not included

- Full-display capture
- Continuous recording
- Personal documents
- Additional applications beyond Preview, disposable TextEdit, and Calculator already approved
- Foreground delivery
- Numbers or Notes
- Skill persistence
- Driver upgrade
- `cua-perception` install
- LocalPilot controller changes
- Another autonomous Calculator assignment

## Success criteria

- Each named check is recorded separately as pass, fail, or blocked
- Temporary policy, manifest, browser, and app state are restored
- Primary model remains `qwen3:4b-instruct`
- No unapproved permission is granted

## Stop conditions

Stop if a permission prompt appears, a Space changes without operator intent, a personal document opens, or the operator requests a stop.
