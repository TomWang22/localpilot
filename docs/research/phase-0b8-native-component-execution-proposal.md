# Phase 0B.8 native-component execution proposal

**Status:** proposal only. Not executed.  
**Requires:** separate approval to install software and to grant desktop permissions.  
**Pinned OpenClaw:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.

This proposal evaluates Peekaboo and CUA Driver as independent computer-control components. It does not authorize OpenClaw companion installation, personal Chrome control, or Yahoo Mail access.

## Purpose

Determine whether an already-open disposable application can be discovered, observed, and operated through accessibility or structured observations, without making a vision model the only path.

The first runtime target should be a disposable app or the already-used disposable Chrome profile. It should not be the operator's personal Chrome window.

## Preconditions

- Explicit approval to install Peekaboo and, if needed, the standalone CUA Driver app
- Explicit approval to grant Screen Recording and Accessibility to those named binaries only
- Event Synthesizing only if a keyboard check cannot be completed through Accessibility
- Swap used at or below the approved starting condition
- No model load unless a later check specifically needs visual interpretation
- Personal Chrome, Yahoo Mail, cookies, and credentials remain unused

## Bounded checks

Run each component separately. Record documentation, install, permission, and runtime results independently.

1. Install only the approved component.
2. Record version, license, and binary path.
3. Record permission status without granting extra rights.
4. List applications and windows. Confirm the disposable target is present and the personal Chrome window is not selected.
5. Read the target accessibility tree without clicking.
6. Identify the EvalMail search field or an equivalent disposable control by role and name.
7. If the tree is sufficient, click or set that control through the structured path.
8. Re-observe the same window and record whether the observation changed.
9. Capture the window. Do not send the image to a cloud model.
10. If AX text is missing, try the component's local OCR path only.
11. Start and stop recording on the disposable target.
12. Revoke the driver session or quit the component and confirm further actions fail.
13. Leave macOS permissions in the state the approval names. Do not broaden grants to Terminal or unrelated apps unless the approval says so.

## Abort rules

- Stop if a permission prompt appears for an unapproved binary
- Stop if the component targets personal Chrome or Yahoo Mail
- Stop if swap used exceeds 9000 MB or swap total grows during the run
- Do not load `llama3.1:8b`
- Do not download additional models to satisfy a vision gate

## What success would show

- Independent discovery of an already-open disposable window
- Structured observation without a vision model
- One bounded action and a fresh post-action observation
- Revocation that prevents the next action

## What this proposal does not authorize

- Installation or permission grants
- OpenClaw.app installation
- Control of the operator's personal desktop session
- Yahoo Mail access
- LocalPilot implementation
