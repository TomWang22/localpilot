# Capability exploration plan

**Status:** Accepted map. Visual and Preview observations executed. A–D accepted. Supervised sandbox accepted 2026-12-28 America/New_York. See `docs/research/capability-exploration-sandbox-result.md`. The supervised agent-workflow evaluation is recorded in `docs/research/capability-exploration-agent-workflow-result.md`. Disposable New-Hire Onboarding Register fixtures are built; the live demonstration waits for `docs/research/onboarding-register-approval.md`.  
**Map:** `docs/research/capability-exploration-map.md`  
**Visual approval request:** `docs/research/capability-exploration-visual-approval.md`  
**Additional-applications approval request:** `docs/research/capability-exploration-apps-approval.md`

This phase explores individual existing capabilities with the operator present. It does not retry Calculator assignments, change the primary model, upgrade drivers, expand permissions, capture screenshots, or start live mutations unless a later approval names that step.

The LocalPilot controller stays in place as the completion and verification boundary. Exploration sessions may use OpenClaw, the adapter, Cua, or the CLI directly when the purpose is to inspect one capability.

## Principles

1. Prefer an installed capability over a new LocalPilot extension.
2. Keep Calculator and TextEdit as the default fixtures until additional applications are approved.
3. Keep observation screenshot-free until visual perception is approved.
4. Keep delivery background-only until foreground interaction is approved.
5. Record Space membership. If a fixture is off-Space, stop or ask the operator to move it. Do not switch Spaces silently.
6. Record documented, installed, and demonstrated results separately.
7. Stop on permission prompts, unexpected focus or Space changes, or operator request.

## Operator session shape

Each demonstration is short, named, and independently checkable.

1. Operator confirms the Mac is unlocked and the intended fixture is already open.
2. Operator records current Space, frontmost app, and whether the fixture window is on the current Space.
3. The session performs one capability only.
4. Independent AX, disk, or CLI checks record the result.
5. No skill is saved. No model is changed. No permission is granted.

## Demonstration set

These demonstrations are prepared. They are not started by this plan.

### E0. Inventory, no desktop action

Purpose: confirm the preserved runtime before any later demo.

Checks: Gateway health, Ollama unloaded, Cua bounded status, Peekaboo not running, OpenClaw.app not running, adapter and config hashes, no lease.

Approval: none beyond this preparation. No mutation.

### E1. Screenshot-free Accessibility observe

Purpose: show what the current adapter can already see.

Target: already-open Calculator or TextEdit on the current Space.

Action: `desktop__observe` or equivalent AX read with screenshots omitted.

Success: AX text returned, no image fields, no mutation.

Approval: supervised desktop observation of the current approved apps. No mutation.

### E2. Off-Space observation without switching Spaces

Purpose: distinguish window listing, AX readability, and Space membership.

Action: `list_windows` / observe only. Do not activate the app. Do not change Space.

Success: record `on_current_space`, AX availability, and whether the operator remained on the original Space.

Approval: supervised observation. No mutation. No Space switch.

### E3. Background action limitation, after separate mutation approval

Purpose: show one already-known delivery limit, not a full assignment.

Candidate: current-Space TextEdit `set_value` or Calculator AX click, then independent reobserve.

This is a mutation. It is not authorized by this plan.

### E4. Menu path inventory, no invoke

Purpose: confirm `invoke_menu` exists in the driver and remains denied by policy.

Action: `cua-driver describe invoke_menu` and policy read. No menu invocation.

Approval: none beyond inspection. This inventory is already recorded in the capability map.

### E5. Managed-browser CLI snapshot, after browser approval

Purpose: reuse the 0B.7 managed `openclaw` profile against a disposable local page.

Constraints: no personal Chrome, no Yahoo, no extension install, no agent `browser` exposure unless that approval names it.

This needs browser exposure approval. It is not authorized here.

### E6. PDF text extraction of a disposable file

Purpose: test the installed `pdf` tool or extractor on a synthetic PDF with no personal data.

Needs tool-exposure approval. No desktop mutation. Scanned-page fallback needs the separate visual request if a vision model would be loaded.

### E7. Skill Workshop read-only review

Purpose: list or view the existing invoice skill in `propose` mode.

No skill write. Persistence remains unauthorized.

### E8. Isolated visual perception, after visual approval

Purpose: describe one disposable window image with already-downloaded `qwen3-vl:2b`, without changing `qwen3:4b-instruct`.

See the visual approval request. Screenshot capture is not authorized until that request is approved.

### E9. Additional application observe, after apps approval

Purpose: screenshot-free AX observe of one named extra app and a disposable fixture.

See the additional-applications approval request.

## What this phase does not do

- Another Calculator-to-note assignment
- Driver upgrade, including Cua 0.87.0
- `cua-perception` install
- Peekaboo attach to Molty
- OpenClaw.app launch
- Full-display capture
- Personal browser, Mail, or Yahoo access
- WhatsApp routing changes
- Unattended operation
- Workboard enablement
- Foreground delivery or `bring_to_front`

## Suggested order after later approvals

1. E0 inventory
2. E1 screenshot-free observe
3. E2 off-Space observation
4. E7 skill read-only review
5. Visual approval, then E8
6. Additional-applications approval, then E9
7. Browser or PDF demos only after a named exposure approval
8. Mutation demos only after a named mutation approval
9. Foreground or menu invocation only after a named delivery approval

## Stop conditions

Stop without expanding scope if a permission prompt appears, a Space or frontmost app changes without operator intent, a screenshot would be required, or the operator requests a stop.
