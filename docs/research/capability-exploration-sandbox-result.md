# Supervised capability sandbox result

**Status:** Accepted 2026-12-28 America/New_York. A–D findings and ecosystem inventory accepted. Sandbox approved, executed, and preserved. Do not repeat these tool-level tests without a specific unresolved question. The later agent-workflow evaluation is recorded in `docs/research/capability-exploration-agent-workflow-result.md`.  
**Parent result:** `docs/research/capability-exploration-ad-result.md`  
**Approval:** `docs/research/capability-exploration-sandbox-approval.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/capability-sandbox-20261228/`  
**Primary model:** unchanged `ollama/qwen3:4b-instruct`  
**LocalPilot controller:** preserved

This record covers tool-level sandbox demonstrations only. No model-driven assignment, Calculator retry, permission grant, skill install, or controller change was performed. Outcomes were checked on disk, AX, AppleScript, or the local HTTP server, not from tool receipts alone.

## Restore baseline

Runtime-verified after cleanup:

| Check | Result |
| --- | --- |
| Config / adapter / policy / live manifest / apps | `a8ccc3db...` / `09909d66...` / `e65fd8ca...` / `83bcf401...` / `8853f4d0...` |
| Controller | unchanged `a21d90e4...` |
| Fixtures | `calc-note.txt` empty; `receiving-note.txt` `c8017823...` |
| Cua | PID `68715`, bounded, live policy and manifest hashes restored |
| Browser config | `browser` block absent again; `tools.deny` still includes `browser` |
| OpenClaw.app / Preview / Numbers / managed Chrome | not running |
| Models | `ollama ps` empty |
| Lease | none |
| iCloud Numbers copy | removed after evidence copy |

Opening disposable documents moved the current Space from `436` to `1`. After restore, Calculator and `calc-note.txt` remained present and unused.

## Demonstration scorecard

| Combination | Result | Independent outcome |
| --- | --- | --- |
| TextEdit window navigation | Pass | AX read `LOCALPILOT-SANDBOX-DOC.txt` and `LOCALPILOT-SANDBOX-DOC2.txt` |
| TextEdit select and replace | Pass | `cmd+a` then type left disk `SANDBOX-SELECTED-REPLACE` |
| TextEdit edit and save | Pass | `set_value` changed AX only; background `cmd+s` wrote `SANDBOX-SETVALUE` to disk |
| TextEdit unsaved close / dialog | Fail | Close left AX unresolved; AppleScript showed an untitled window; Cua `list_windows` omitted it. Disk already contained `SANDBOX-UNSAVED-DIALOG`. Operator closed disposable windows |
| Menu `invoke_menu` | Blocked | User policy denies `invoke_menu` |
| PDF extract | Pass | `clawpdf` returned all 3 pages, page 3 only, and form-like labels |
| Preview PDF read | Pass | AX title `Page 1 of 3`; all three page texts readable |
| Preview page navigation | Fail | Background page-down, arrow, list, and scroll stayed on `Page 1 of 3` |
| PDF form fill | Blocked | Form-like page had labels only; Preview showed no fillable fields |
| Numbers table read | Pass | AX and AppleScript read imported 3×3 CSV |
| Numbers cell entry | Partial | C3 became `sandbox-edit`. B2 changed from `2` to `52`; replacement with `5` failed |
| Numbers save | Pass, with path caveat | Document `modified` became false. Workbook saved to the local Numbers iCloud folder; evidence copy contains `sandbox-edit`. CSV source unchanged |
| File menu via AX click | Partial | File menu opened. `Save` appeared in markdown without an actionable token |
| Browser loopback exception | Pass | `browser.ssrfPolicy.allowedHostnames: ["127.0.0.1"]` opened `http://127.0.0.1:<ephemeral>/`. `localhost` stayed blocked. Private-network allow was not set |
| Browser form fill and submit | Pass | Snapshot showed filled fields. Server wrote `Sandbox User` / `sandbox notes`. Thanks page showed the same payload |
| Browser second-page navigation | Pass | Snapshot of `second.html` |

## Blocker classes

- **Policy restriction:** `invoke_menu` remains denied. Menu save used AX File-menu click instead.
- **Tool limitation:** Preview background page navigation did not change the page. TextEdit close dialog and Numbers File-menu Save items were not fully actionable through Cua. Numbers `set_value` and in-cell replace did not land.
- **Manifest restriction:** A–D already showed `invoke_menu` stays outside the loaded capability digest. This sandbox kept the live deny rather than widening policy.
- **Missing dependency:** `nano-pdf`, `memo`, `himalaya`, `gog`, and `peekaboo` remain uninstalled. PDF extract used installed `clawpdf`.
- **macOS permissions:** no new OpenClaw.app Accessibility, Screen Recording, or Event Posting grant. Cua stayed bounded.
- **Model limitation:** not tested. These demonstrations were operator tool calls, not Molty turns. Agent `browser` remains denied.

## Skill categories

Source: A–D `skills-list.json` and `skills-check.json`. 60 skills, 25 eligible.

| Category | Skills |
| --- | --- |
| Office notes, tasks, and knowledge | `apple-notes`, `apple-reminders`, `bear-notes`, `notion`, `obsidian`, `things-mac`, `trello` |
| Mail, calendar, and messaging | `himalaya`, `gog`, `wacli`, `xurl` |
| PDF, files, and summarization | `nano-pdf`, `invoice-processing`, `summarize`, `canvas`, `diagram-maker`, `visualize`, `meme-maker` |
| Browser, weather, and web lookup | `browser-automation`, `blogwatcher`, `weather`, `goplaces` |
| Desktop capture and secrets | `peekaboo`, `1password` |
| Gateway, skills, and agent ops | `add-model-provider`, `clawhub`, `cloud-image-bake`, `configure-channel`, `control-ui`, `create-blobster`, `create-template`, `creative-project`, `diagnose-gateway`, `healthcheck`, `node-connect`, `skill-creator`, `spike`, `coding-agent`, `oracle`, `model-usage`, `mcporter` |
| Developer tooling | `github`, `gh-issues`, `python-debugpy`, `node-inspect-debugger`, `tmux`, `gemini` |
| Speech, media, and devices | `openai-whisper`, `openai-whisper-api`, `sherpa-onnx-tts`, `sag`, `camsnap`, `gifgrep`, `songsee`, `spotify-player`, `sonoscli`, `blucli`, `openhue`, `eightctl`, `ordercli` |

### 25 currently eligible

`add-model-provider`, `browser-automation`, `canvas`, `clawhub`, `cloud-image-bake`, `configure-channel`, `control-ui`, `create-blobster`, `create-template`, `creative-project`, `diagnose-gateway`, `diagram-maker`, `gh-issues`, `github`, `healthcheck`, `invoice-processing`, `meme-maker`, `node-connect`, `node-inspect-debugger`, `notion`, `python-debugpy`, `skill-creator`, `spike`, `visualize`, `weather`.

### Most useful missing office dependencies

- `nano-pdf` for PDF editing
- `memo` for Apple Notes
- `himalaya` for local IMAP/SMTP mail
- `gog` for Google Workspace mail, calendar, and docs
- `remindctl` for Apple Reminders
- `obsidian` CLI for local vault notes
- `summarize` for local/PDF/URL summarization
- `peekaboo` only if native computer-use is later approved

`notion` is eligible, but `NOTION_API_TOKEN` is unset and `ntn` is missing. `browser-automation` is eligible as a skill, while agent `browser` remains denied.

### Testable without personal accounts

Already demonstrated without personal accounts: TextEdit, Preview/`clawpdf`, Numbers on a disposable CSV, managed-browser loopback form, invoice-processing procedure.

Can be tested later without personal accounts if separately approved: `apple-notes`, `apple-reminders`, `obsidian`, `nano-pdf`, `summarize`, `openai-whisper`, local `diagram-maker`/`visualize`.

Need accounts, tokens, or network services: `notion`, `github`/`gh-issues`, `gog`, `himalaya`, `trello`, `wacli`, `xurl`, `weather` web fetch, `goplaces`.

## Remaining gaps toward a local office worker

- Preview can read a disposable PDF, but background page turning failed.
- Numbers can receive and save cell data, but replace and menu-save tokens are incomplete.
- TextEdit save works on the current Space; close-dialog handling did not.
- Managed-browser local forms work only with a named hostname exception.
- Agent exposure of `browser` and most office CLIs is still closed.

## Acceptance

The tool-level demonstrations establish meaningful progress beyond Calculator: TextEdit save on the current Space, PDF extract and Preview read, Numbers entry and save, and managed-browser loopback form fill. Those results are preserved. Completed sandbox tests stay closed unless a later question names one of them.

## What this result does not authorize

- New macOS permissions
- Primary-model or computer-control provider change
- Skill dependency installation
- Agent `browser` or `computer` exposure
- Another Calculator assignment
- LocalPilot controller changes
- Further desktop mutations, Numbers, Preview, or managed-browser sessions without a later approval
- Another agent-workflow evaluation without a later approval
