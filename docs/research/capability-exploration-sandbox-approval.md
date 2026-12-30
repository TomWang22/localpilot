# Approval request: supervised capability sandbox

**Status:** Approved and executed 2026-12-28 America/New_York.  
**Parent result:** `docs/research/capability-exploration-ad-result.md`  
**Execution result:** `docs/research/capability-exploration-sandbox-result.md`

## Request

Approve one supervised capability sandbox so existing OpenClaw and Cua actions can be combined on disposable office artifacts. Keep tool-level demonstrations separate from any later model-driven evaluation. Restore every temporary policy, manifest, browser, and config change afterward.

## Sandbox contents

Create only disposable fixtures:

- TextEdit documents
- Synthetic PDFs, including one simple form-like page if Preview or `clawpdf` can show the fields
- A local test website with a form, served on loopback only
- A disposable Numbers workbook copied or created for the trial

No personal documents, mailboxes, Chrome profile, Yahoo, or messaging accounts.

## Allowed if approved

- Temporarily allow TextEdit, Preview, and Numbers in the Cua manifest
- Background navigate, scroll, select, text entry, AX button press, dialog handling, save, and form fill on those disposable artifacts
- Independent disk, AX, and file checks after each combination
- Start the managed `openclaw` browser, allow only the sandbox loopback hostname, open the local test website, snapshot, fill the disposable form, then stop the browser and remove the hostname exception
- Read resulting file or page state
- Keep Calculator and `receiving-note.txt` unused

## Stop and review before

- Granting OpenClaw.app Accessibility, Screen Recording, or Event Posting
- Changing the primary model or loading a vision model as primary
- Switching the computer-control provider
- Installing skill binaries such as `nano-pdf`, `memo`, `himalaya`, `gog`, or `peekaboo`
- Enabling all tools, `exec`, unrestricted desktop access, or agent `computer`
- Foreground delivery, unless a named background attempt fails and a later request asks for one foreground comparison

## Not included

- Another Calculator assignment
- Personal accounts or existing Chrome attachment
- Chrome extension install
- Skill persistence
- Driver upgrade
- LocalPilot controller changes
- Unattended operation

## Success criteria

- Each sandbox combination is recorded as pass, fail, or blocked
- Temporary policy, manifest, browser, hostname, and app state are restored
- Primary model remains `qwen3:4b-instruct`
- No unapproved permission or dependency install occurs

## Why one approval

A–D showed that useful office work needs combinations, not more inspection-only reads. Separate approval for every click would hide whether the existing ecosystem can complete a short office sequence.
