# Approval request: additional applications

**Status:** Approved and executed 2026-12-28 America/New_York. Result: `docs/research/capability-exploration-observation-result.md`.  
**Parent plan:** `docs/research/capability-exploration-plan.md`

## Request

Approve a later expansion of the supervised observation allowlist beyond Calculator and TextEdit, starting with one already-installed disposable application.

## Proposed first additional app

**Preview**, using a synthetic local image or PDF created for the trial.

Preview is already on this Mac and was not running at inspection. It exercises document windows and Accessibility labels without personal mail or a signed-in browser. A staged Preview manifest already exists under `desktop/stages/pdf/` in the explore desktop directory. The live manifest remains Calculator and TextEdit.

## Scope if approved

Allowed:

- Temporarily stage the Preview observation allowlist
- Restart the bounded Cua daemon only as needed to load that temporary manifest
- Open one disposable Preview document under operator supervision
- Screenshot-free AX observe
- Independent window and file checks
- Restore the Calculator and TextEdit manifest afterward

Not included:

- Mail, Messages, Safari, personal Chrome, Yahoo, System Settings
- Notes, Numbers, or Pages, unless a later request names them
- Mutation of Preview documents
- Screenshot capture, unless the visual request is also approved
- Manifest `launch: true` beyond the named disposable open
- Permission grants
- Driver upgrade

## Why this is separate

The current Cua manifest and adapter allow only Calculator and TextEdit. Adding an app is an application-scope change, even if desktop TCC grants stay the same. Staging a manifest requires stopping the current daemon, so the restart itself needs this approval.

## Success criteria

- Only the named app and disposable fixture are used
- Calculator and TextEdit fixtures remain unchanged
- Observation remains screenshot-free unless visual approval is also granted
- The live Calculator and TextEdit allowlist is restored afterward

## Stop conditions

Stop if the app opens a personal document, a permission prompt appears, or the operator requests a stop.
