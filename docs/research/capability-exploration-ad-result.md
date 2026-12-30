# Capability exploration A–D and ecosystem inventory

**Status:** Accepted 2026-12-28 America/New_York. Observation results accepted. A–D approved and executed. The supervised sandbox result is accepted in `docs/research/capability-exploration-sandbox-result.md`.  
**Parent result:** `docs/research/capability-exploration-observation-result.md`  
**Approval:** `docs/research/capability-exploration-next-approval.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/capability-explore-ad-20261228/`  
**Primary model:** unchanged `ollama/qwen3:4b-instruct`  
**LocalPilot controller:** preserved

This record covers the approved A–D checks, a tool-level ecosystem inventory, and one disposable invoice-procedure demonstration. The later sandbox is recorded separately. This record does not authorize new macOS permissions, a model change, or a computer-control provider change.

## Evidence labels

- **Runtime-verified:** a command, observation, mutation, extract, or status check ran on this Mac during this package.
- **Driver-described:** live Cua `describe`, `list-tools`, or `status`.
- **Catalog-listed:** OpenClaw `plugins list`, `skills list`/`check`, or `tools.catalog`.
- **Blocked:** the named check could not complete under the approved boundary.

## Restore baseline

Runtime-verified after cleanup:

| Check | Result |
| --- | --- |
| Config / adapter / policy / live manifest / apps | `a8ccc3db...` / `09909d66...` / `e65fd8ca...` / `83bcf401...` / `8853f4d0...` |
| Controller | unchanged |
| Fixtures | `calc-note.txt` empty; `receiving-note.txt` `c8017823...` |
| Cua | PID `60598`, bounded, policy and manifest valid |
| OpenClaw.app / Preview / Peekaboo / managed Chrome | not running |
| Models | `ollama ps` empty |
| Lease | none |

## A. Native OpenClaw.app attach-only

**Pass**, with native computer use still unavailable.

- Launched `/Applications/OpenClaw.app --attach-only` against explore Gateway `127.0.0.1:18792`. Gateway PID `19737` stayed the listener. Nothing listened on `18789`.
- `openclaw-mac status`: connected, local, `ws://127.0.0.1:18792`.
- Node `MacBook Pro (4)` connected. Advertised computer provider: Peekaboo. `openclaw.computerControlProvider` remained unset.
- Live node permissions: Accessibility no, Screen Recording no, Event Posting no, Computer Control yes.
- `computer.status` with `probe: false`: `configured: false`, `available: false`.
- No new Accessibility, Screen Recording, or Event Posting prompt was observed. No grant was clicked.
- App quit afterward. Node disconnected. Config hash unchanged.
- Isolation note, already known: attach-only still created `~/.openclaw/mac-control.sock` and Application Support `bridge.sock` while the app was running.

Native computer-use practice stops here. Further work would need OpenClaw.app permissions, a vision model, or a provider change.

## B. Off-Space TextEdit save

Disposable document `LOCALPILOT-AD-SAVE.txt`. Calculator and `receiving-note.txt` unused. `calc-note.txt` stayed empty.

| Check | Result |
| --- | --- |
| Open disposable TextEdit off current Space | Pass. Window `14891` on Space `1`; current Space `436`; frontmost Chrome |
| Background `type_text` | Pass. AX text changed; Edited indicator appeared |
| Off-Space background `cmd+s` | Fail at the immediate disk check. Key dispatched, effect unverifiable, disk unchanged, Edited remained. Not retried |
| Later disk write | Observed. File later contained the edited bytes without a successful menu save. Cause unverified; consistent with delayed persistence after `type_text` |
| Temporary `invoke_menu` allowance | Policy deny lifted and daemon restarted. `invoke_menu` still refused: tool outside the capability manifest. Adding `invoke_menu` to the YAML did not change the loaded manifest digest `233d032c...` |
| Restore | Policy deny restored. Post-restore `invoke_menu` refused as explicitly denied |

Off-Space menu save remains untested because the driver never admitted `invoke_menu`.

## C. Preview scroll and disposable dialog

| Check | Result |
| --- | --- |
| Temporary Preview manifest | Pass. Daemon PID `60070`. Current Space stayed `436` |
| Open disposable multi-page PDF | Pass. Preview PID `60094`, window `15083`, off current Space |
| Screenshot-free observe | First read degraded/`ax_unresolved`. Later read returned 35 elements and the fixture text, including `Page 1 of 3` |
| One background scroll | Dispatched, effect unverifiable. AX still reported Page 1 of 3. Viewport movement not confirmed; no screenshot taken |
| Off-Space `cmd+w` | Fail. Window stayed open; no dialog |
| Background AXPress on disposable close button | Window closed. No unsaved-change dialog appeared. Disk already held the edited bytes; AX had still shown Edited |
| Cleanup | Preview window closed and Preview quit. Live Calculator/TextEdit manifest restored |

Dialog AX was not observed.

## D. Managed-browser snapshot

| Check | Result |
| --- | --- |
| Profiles | `openclaw`, `user`, and `chrome` not running beforehand. Personal Chrome left unattached |
| Managed start | Pass. Headless Chrome PID `60980`, user-data under explore state, CDP `18803` |
| Open disposable local page | Blocked. `127.0.0.1` and `localhost` both returned `browser navigation blocked by policy`. Config hash unchanged; no SSRF exception added |
| Snapshot | Local page never opened. Remaining tab was `about:blank` |
| Stop | Managed browser stopped. `user` and `chrome` still not running |

## Ecosystem inventory

Catalog-listed 2026-12-28 21:03 EST. Explore Gateway. No installs.

### Plugins

82 listed. 56 loaded, 26 disabled. Loaded office-relevant plugins include `browser`, `document-extract`, `canvas`, `file-transfer`, `cua-computer`, `skill-workshop`, `web-readability`, and `whatsapp`. `browser` and `computer` remain denied to the agent.

### Skills

60 skills. No ClawHub/community installs. Managed skills directory `state/skills` is absent.

| Source | Count | Eligible now |
| --- | --- | --- |
| `openclaw-bundled` | 52 | subset |
| `openclaw-extra` | 3 | `browser-automation`, `canvas` |
| `openclaw-custodian` | 4 | all 4 |
| `openclaw-workshop` | 1 | `invoice-processing` |

25 eligible and model-visible. 35 missing requirements.

Office-relevant now:

| Area | Available path | Gap |
| --- | --- | --- |
| Documents / files | Agent `read`/`write`/`edit`/`ls`; workspace-only FS | `exec` denied |
| PDFs | CLI `clawpdf extract` worked on the disposable Preview PDF. `document-extract` plugin loaded | Agent `pdf` not in the current allow list. `nano-pdf` missing binary |
| Spreadsheets | Numbers app on disk; staged Numbers manifest exists | Not exercised. No spreadsheet skill |
| Browser | Plugin loaded; `browser-automation` skill model-visible | Agent `browser` denied. Local navigation blocked by SSRF policy |
| Notes | none ready | `apple-notes` needs `memo`; `obsidian` needs `obsidian`; `bear-notes` needs `grizzly` |
| Mail / messaging | WhatsApp plugin loaded | Agent `message` denied. `himalaya` missing. Personal accounts unused |
| Scheduling | none ready | `apple-reminders` needs `remindctl`; `gog` missing |
| OCR / vision | not demonstrated this package | Native computer use still blocked |
| Procedural learning | `invoice-processing`, `skill-creator`, `skill_workshop` | Model-driven skill reuse not re-run |

`notion` is eligible because `curl` exists, but `NOTION_API_TOKEN` is unset and `ntn` is missing. Treat it as not practically ready.

### Current agent tool boundary

`tools.catalog` lists the installed catalog, including `pdf`, `browser`, and `computer`. The live config still uses profile `minimal`, denies `exec`, `browser`, `computer`, `nodes`, `message`, and related groups, and also-allows a small file/web/memory/skill set. Molty also-allows `desktop__observe` and `desktop__act`. Catalog presence is not current agent exposure.

Cua policy still denies `invoke_menu`, `launch_app`, `get_desktop_state`, recording, clipboard, `run_script`, and `kill_app`. Delivery remains background-only.

## Skill invocation

No model turn was issued.

- `clawpdf extract` of `LOCALPILOT-AD-PREVIEW.pdf` returned the fixture lines. Runtime-verified CLI path, not agent `pdf`.
- Invoice-processing procedure was executed by the operator on disposable `INV-AD-2002.txt` in the evidence directory: vendor, number, date, and amount extracted; missing deadline flagged; currency set to `UNKNOWN`; CSV and draft email written. Workspace `invoices/` hashes unchanged. Email not sent.
- `browser-automation` could not be invoked through the agent because `browser` is denied. CLI snapshot of the disposable local page was blocked by navigation policy.
- Missing skill binaries were not installed.

## Remaining gaps toward a local office worker

- Native OpenClaw computer use is attached only as a disconnected-capable node path; permissions, vision model, and provider review are still required.
- Off-Space keyboard save remains unreliable. Menu save is blocked by the current Cua capability manifest.
- Preview AX can read a disposable PDF; background scroll is unverified without a screenshot.
- Managed browser can start, but a disposable local page cannot be opened without a named SSRF exception.
- Most office skills need binaries or account tokens that are not installed.
- Model-driven skill reuse remains separate from these tool-level checks.

## What this result does not authorize

- New macOS permissions for OpenClaw.app
- Primary-model or computer-control provider change
- Numbers, Notes, or a local-website sandbox
- Skill dependency installation
- Agent `browser` or `computer` exposure
- Another Calculator assignment
- LocalPilot controller changes
