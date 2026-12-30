# Next hands-on demonstration set

**Status:** Executed 2026-12-28 America/New_York as A–D. Result: `docs/research/capability-exploration-ad-result.md`.  
**Approval request:** `docs/research/capability-exploration-next-approval.md`  
**Prior result:** `docs/research/capability-exploration-observation-result.md`

These demonstrations use installed capabilities. They do not add a LocalPilot extension.

## Already demonstrated this package

- Window-only Calculator capture, including off-Space
- Isolated `qwen3-vl:2b` description of that window after a 4096-token budget
- Screenshot-free Preview observation of a disposable PDF
- Local `clawpdf extract` of that PDF
- Read-only skill listing, including the invoice Workshop skill

## Next demonstrations, after the consolidated approval

| ID | Demonstration | Installed path | Mutation? |
| --- | --- | --- | --- |
| N1 | Launch OpenClaw.app attach-only and read node/computer status | Native Mac app | App launch only |
| N2 | Off-Space disposable TextEdit `cmd+s` | Cua `press_key` background | Yes, disposable file |
| N3 | Same disposable document, File → Save through `invoke_menu` | Cua `invoke_menu` | Yes, disposable file |
| N4 | Background scroll in disposable Preview | Cua `scroll` | View change only |
| N5 | Managed-browser snapshot of a disposable local page | `openclaw browser` CLI | Browser start/stop |
| N6 | Agent-hidden `pdf` extract remains a CLI/`clawpdf` check unless tool exposure is later approved | `clawpdf` / `document-extract` | No |

## Operator notes

- Keep Calculator and `receiving-note.txt` unused.
- If a fixture is off-Space, the operator moves it. The agent does not switch Spaces.
- Stop on permission prompts.
- Unload any temporary vision model. Do not change the primary model.
