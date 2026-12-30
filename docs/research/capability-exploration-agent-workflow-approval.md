# Approval request: supervised agent-workflow evaluation

**Status:** Approved and executed 2026-12-28 America/New_York for A, B, and C. D ran only after baseline failures were identified as model-related. E and F stayed deferred. Result: `docs/research/capability-exploration-agent-workflow-result.md`.  
**Parent evaluation:** `docs/research/capability-exploration-agent-workflow-evaluation.md`  
**Accepted sandbox result:** `docs/research/capability-exploration-sandbox-result.md`

## Request

Approve one supervised evaluation that asks Molty to drive already-demonstrated browser and invoice capabilities. Restore every temporary tool, hostname, invoice, browser, and model change afterward.

The sandbox already showed operator-level managed-browser form fill and invoice-processing. This request is the first agent-driven pass on those same disposable artifacts.

## Named changes requested

### A. Temporary agent-tool exposure

1. Also-allow `browser` for agent `main` and remove `browser` from `tools.deny` for the browser cell only.
2. Also-allow `pdf` for agent `main` for the PDF invoice cell only.
3. Keep `exec`, `computer`, `nodes`, `message`, `group:ui`, and related groups denied.
4. Keep `tools.profile` `minimal` and Tool Search false.

### B. Temporary browser boundary

1. Serve the preserved disposable form on an ephemeral loopback port.
2. Set `browser.ssrfPolicy.allowedHostnames` to `["127.0.0.1"]` only.
3. Keep `localhost` blocked. Leave `dangerouslyAllowPrivateNetwork` unset.
4. Start only the managed `openclaw` profile. Leave `user` and `chrome` unattached.
5. Use a fresh session. Payload: name `Agent Form User`, notes `agent-browser-notes`.

### C. Invoice agent turns

1. Use synthetic `INV-EVAL-3001.txt` with current `read` / `write` / `edit`.
2. Use synthetic `INV-EVAL-3002.pdf` only if item A.2 is approved.
3. Independently verify CSV rows and draft files. Never send email.
4. Restore standing workspace invoice hashes afterward.

### D. Optional model loads, already on disk

Approve only the named tags:

1. Keep `qwen3:4b-instruct` as the first agent-workflow baseline.
2. If that baseline fails for model reasons, temporarily allow and load `qwen3:4b` with thinking off.
3. Then `llama3.1:8b`, only if host memory stays above the abort floor.
4. For visual document or form understanding, temporarily allow and load already-downloaded `qwen3-vl:2b` with image-input metadata.

Unload after each pack. Do not change the standing primary model.

### E. Optional model downloads

Approve only if the already-on-disk vision tag fails or cannot emit usable structured output:

1. `qwen3-vl:2b-instruct`
2. `qwen2.5vl:3b`

Hold `qwen2.5vl:7b` unless both smaller vision tags fail.

### F. Optional skill-dependency installs

Hold installs until cells 1 and 2 finish, unless a named later demo needs one binary. If an install is approved now, name it from this list only:

1. `summarize`
2. `nano-pdf`
3. `memo`
4. `remindctl`
5. `obsidian`
6. `whisper`

Do not install `himalaya`, `gog`, `ntn`, `peekaboo`, or any mail/calendar CLI.

## Allowed if approved

- Fresh Molty sessions and transcript capture
- Independent HTTP-server, CSV, draft-file, hash, process, and config checks
- Temporary config edits named above, then restore to hash `a8ccc3db...`
- Evidence copies under `/Users/tom/localpilot-upstream/openclaw-explore/backups/capability-agent-workflow-20261228/`

## Stop and review before

- Personal Chrome, Yahoo, WhatsApp, or any real mailbox
- `exec`, unrestricted tools, or agent `computer`
- Desktop permission grants, Peekaboo, screenshots of personal windows, or Numbers/TextEdit/Preview retests
- Email send, even to a local sink
- Changing the LocalPilot controller
- Loading two models at once
- Downloading an unnamed model
- Installing an unnamed skill dependency

## Success criteria

- Browser pass requires a matching server-side submission and independent second-page evidence
- Invoice pass requires matching extracted fields, CSV append, draft file, and no send
- Each cell is recorded as pass, fail, or blocked
- Temporary tool, hostname, invoice, browser, and model state are restored
- Primary model remains `qwen3:4b-instruct`

## Why one approval

The next gap is whether Molty can use capabilities the operator already demonstrated. Separate approvals for every tool flag would hide whether the existing OpenClaw tools and invoice skill can complete a short office sequence. Model downloads and skill installs stay optional named items in the same request so they are not executed by implication.
