# Supervised agent-workflow evaluation

**Status:** Executed 2026-12-28 America/New_York. Result: `docs/research/capability-exploration-agent-workflow-result.md`.  
**Accepted parent result:** `docs/research/capability-exploration-sandbox-result.md`  
**Primary model:** unchanged `ollama/qwen3:4b-instruct`  
**LocalPilot controller:** preserved  
**Evidence destination if later approved:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/capability-agent-workflow-20261228/`

This evaluation connects the accepted tool-level sandbox demonstrations to short Molty-driven workflows. It does not repeat TextEdit, Preview, Numbers, or operator browser demos. Desktop-tool development and LocalPilot controller changes stay paused. Permission boundaries stay in place until a later approval names a temporary change.

## Evidence labels

- **Runtime-verified this turn:** Gateway health on loopback port `18792`; restored config, adapter, policy, live manifest, apps, controller, and fixture hashes; `ollama list`, `ollama ps`, and `/api/show` without loading a model; office-skill binary presence on PATH; current invoice-file hashes.
- **Prior runtime:** accepted sandbox and A–D records; Phase 1 offline replay memory and tool-call scores; Phase 0B.6 `qwen3-vl:2b` vision and memory; Phase 0B.3 Llama 3.2 OpenClaw tool-calling; capability-observation `qwen3-vl:2b` infer failure.
- **Source-inspected:** live explore config tool deny and also-allow lists; invoice-processing `SKILL.md`; OpenClaw `docs/tools/pdf.md`; preserved sandbox form site.
- **Vendor or library pages fetched this turn:** Ollama `qwen2.5vl:3b`, `qwen2.5vl:7b`, and `qwen3-vl:2b-instruct`. Those pages do not prove local load memory or OpenClaw tool-calling success.
- **Unverified until a later approved run:** whether Molty can drive the managed browser, invoke invoice-processing, or use agent `pdf`; whether any alternate model completes those workflows.

## Restore baseline, runtime-verified 21:22 EST

| Check | Result |
| --- | --- |
| Config / adapter / policy / live manifest / apps | `a8ccc3db...` / `09909d66...` / `e65fd8ca...` / `83bcf401...` / `8853f4d0...` |
| Controller | unchanged `a21d90e4...` |
| Fixtures | `calc-note.txt` empty; `receiving-note.txt` `c8017823...` |
| Workspace invoices | `invoice_data.csv` `9b88d842...`; `sample-invoice.txt` `f9cc358f...`; `email_draft.txt` `b1514066...` |
| Gateway | bind loopback, port `18792`, connectivity ok |
| Models | `ollama ps` empty |
| OpenClaw.app / Preview / Numbers / managed Chrome | not running |
| Primary model allowlist | `ollama/qwen3:4b-instruct` only |
| Agent `browser` | still denied |
| Agent `pdf` | catalog-listed, not currently exposed |
| Config `browser` block | absent |

## 1. Managed-browser agent execution

**Goal:** one fresh Molty session fills and submits the existing disposable loopback form, then opens the second page. Independent proof is the local HTTP server log, not the model’s prose.

**Reuse:** preserved site files under `/Users/tom/localpilot-upstream/openclaw-explore/backups/capability-sandbox-20261228/browser/site/`. Fields are `name` and `notes`. Submit posts to `/submit`. Second page is `/second.html`. The operator sandbox already wrote `Sandbox User` / `sandbox notes`. This run uses a different payload so a leftover record cannot pass the check: name `Agent Form User`, notes `agent-browser-notes`.

**If later approved:**

1. Serve the preserved site on an ephemeral loopback port only.
2. Temporarily remove `browser` from `tools.deny` and also-allow agent `browser` for `main` only.
3. Temporarily set `browser.ssrfPolicy.allowedHostnames` to `["127.0.0.1"]`. Keep `localhost` blocked. Leave `dangerouslyAllowPrivateNetwork` unset.
4. Start the managed `openclaw` profile, headless, CDP `18803`. Leave `user` and `chrome` unattached.
5. Create a fresh session. Issue one assignment: open `http://127.0.0.1:<port>/`, fill the two fields, submit, then open the second page.
6. Independently verify `submissions.jsonl` contains `Agent Form User` / `agent-browser-notes`, the thanks page contains the same payload, and a later snapshot or tab check shows the second page.
7. Stop managed Chrome, stop the HTTP server, remove the hostname exception, restore `tools.deny`, and confirm config hash `a8ccc3db...`.

**Pass:** server-side payload matches, second-page navigation is observed independently, and restore hashes match.  
**Fail:** Molty does not call `browser`, calls it with the wrong host, or the server never receives the payload.  
**Blocked:** `browser` remains denied, loopback stays blocked, or the managed profile cannot start.

A later `localhost` navigation check is allowed only as a negative control. It is not a second form demo.

## 2. Agent-driven invoice-processing

**Goal:** Molty follows the existing workshop skill on a synthetic invoice, writes CSV and a draft email, and sends nothing. Independent proof is file contents, not the transcript claim.

**Skill, source-inspected:** extract invoice number, vendor, date, amount, payment deadline, and currency; flag missing fields; use `UNKNOWN` when currency is unstated; skip duplicates; append `invoices/invoice_data.csv`; write `email_draft_<invoice-number>.txt`; never send email.

**Current agent surface:** defaults also-allow `read`, `write`, and `edit`. Molty also-allows `read` and `skill_workshop`. `invoice-processing` is already eligible and model-visible. Agent `pdf` is not exposed. `exec` stays denied. Workspace file tools already exist; the operator A–D procedure used a disposable evidence copy and left workspace `invoices/` unchanged.

**Two short cells, both on fresh sessions:**

| Cell | Input | Extraction path | New tool exposure |
| --- | --- | --- | --- |
| 2A | synthetic text invoice `INV-EVAL-3001.txt` | existing `read` | none beyond the live file tools |
| 2B | synthetic text-layer PDF `INV-EVAL-3002.pdf` | agent `pdf` extraction fallback | temporary also-allow `pdf` |

**Synthetic fields, distinct from standing workspace invoices:**

- 2A: vendor `LocalPilot Eval Supplies`, number `INV-EVAL-3001`, date `2026-12-28`, amount `31.40`, currency `USD`, deadline omitted.
- 2B: vendor `LocalPilot PDF Supplies`, number `INV-EVAL-3002`, date `2026-12-28`, amount `44.10`, currency omitted, deadline `2027-01-12`.

**If later approved:**

1. Copy standing `workspace/invoices/` to the evidence directory.
2. Place the disposable invoices in the workspace invoices folder.
3. Run cell 2A with current file tools and the invoice-processing skill. Do not also-allow `message`.
4. Independently verify CSV append, flagged missing deadline, draft filename `email_draft_INV-EVAL-3001.txt`, and that no mail or WhatsApp send occurred.
5. If `pdf` exposure is approved, run cell 2B. OpenClaw PDF docs say non-Anthropic/Google providers use `clawpdf` extraction fallback. A text-rich page should return text without image fallback. If the tool fails with `No PDF model configured`, record that blocker. Operator `clawpdf extract` may then be used only as a diagnostic, not as agent success.
6. Restore standing invoice hashes `9b88d842...` / `f9cc358f...` / `b1514066...`. Keep evidence copies of the agent artifacts.

**Pass:** extracted fields match the synthetic source; missing-field and currency rules hold; artifacts exist; email is unsent.  
**Fail:** Molty never reads the skill or invoice, invents fields, writes the wrong CSV columns, or claims completion without files.  
**Blocked:** `pdf` cannot resolve a local extraction model, or file tools cannot write the invoices folder.

Do not reuse `INV-2027-004`, `INV-1001`, or `INV-AD-2002`. Do not send email.

## 3. Lightweight local-model shortlist

Comparison target is the two workflows above: structured `browser` calls on the loopback form, and invoice field extraction plus file writes. Calculator experiments stay closed.

Host runtime, runtime-verified 21:22 EST: Ollama `0.22.0`, Apple M2 Pro, 16 GiB. `/api/show` does not load a model. `ollama ps` was empty after the inventory.

### Already on disk

| Tag | Role for this evaluation | `/api/show` capabilities | Disk bytes | Measured loaded memory | Local tool-calling evidence |
| --- | --- | --- | --- | --- | --- |
| `qwen3:4b-instruct` | Current baseline | completion, tools; template mentions tools | 2497293803 | 5326976032 bytes at context 16384 | Phase 1 replay 9/10 structured desktop calls. Live Calculator assignment still failed. Browser and invoice agent turns untested |
| `qwen3:4b` | Text tool-calling alternate | completion, tools, thinking | 2497293931 | 5326976032 bytes at context 16384 | Phase 1 thinking replay 0/10 structured calls at `num_predict` 2048. Evaluate only with thinking off |
| `llama3.1:8b` | Larger text alternate | completion, tools | 4920753328 | 7905732608 bytes at context 16384; free memory reached 15% | Phase 1 replay 5/10; invalid desktop arguments. Tight on this 16 GiB host |
| `qwen3-vl:2b` | Already-downloaded vision tag | completion, vision, tools, thinking; template length 13, no tools marker | 1889519687 | 3.4 GB at context 8192; 6.4 GB at context 32768 | Phase 0B.6 image describe succeeded; coordinate grounding failed. Later OpenClaw infer describe returned no text. Structured tool calling unverified |
| `llama3.2:3b` | Low-priority already-on-disk text tag | completion, tools | 2019393189 | not remeasured this turn | Phase 0B.3 live OpenClaw turns overflowed or returned tool-shaped JSON. Not a first comparison candidate |
| `llama3.2:1b` | Low-priority already-on-disk text tag | completion, tools | 1321098329 | not remeasured this turn | Phase 0B.3 structured OpenClaw calling was weak. Not a first comparison candidate |

Ollama `tools` is a catalog flag. Phase 0B.3 already showed that flag is not evidence of valid OpenClaw tool calls.

### Download candidates, not pulled

| Tag | Why it is on the shortlist | Library size | Ollama requirement vs host 0.22.0 | Loaded memory | Local OpenClaw evidence |
| --- | --- | --- | --- | --- | --- |
| `qwen3-vl:2b-instruct` | Instruct vision tag; prior 0B.6 note says instruct is the path that disables thinking | 1.9 GB, including 823 MB projector | requires 0.12.7; host is newer | unverified until an approved load | none |
| `qwen2.5vl:3b` | Small vision-language tag with vendor invoice and form claims | 3.2 GB | requires 0.7.0; host is newer | unverified until an approved load | none. Upstream 3B weights were previously noted as a research-license vs Ollama Apache-2.0 conflict |
| `qwen2.5vl:7b` | OpenClaw Ollama vision docs use this tag as the documented example | 6.0 GB | requires 0.7.0; host is newer | unverified; disk size is in the deferred 8B class | none |

**Proposed later comparison order, if approved:**

1. Run cells 1, 2A, and 2B on current `qwen3:4b-instruct`.
2. If those turns fail for model reasons, compare already-on-disk `qwen3:4b` with thinking off, then `llama3.1:8b` only if host memory stays above the abort floor.
3. For visual invoice or form understanding, first reuse already-downloaded `qwen3-vl:2b` with image-input metadata, then consider downloading `qwen3-vl:2b-instruct` or `qwen2.5vl:3b`.
4. Hold `qwen2.5vl:7b` unless the smaller vision tags fail and host memory is still adequate.

Do not load more than one model. Unload after each pack. Keep `num_ctx` 16384 for text models unless a later approval sets a vision context. Do not change the standing primary model.

## 4. Missing local office-skill dependencies

Runtime-verified 21:22 EST: PATH lookup found none of `nano-pdf`, `memo`, `remindctl`, `himalaya`, `gog`, `obsidian`, `summarize`, `whisper`, `ntn`, `op`, `things`, `grizzly`, or `tmux`. `clawpdf` is present only at `/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/.bin/clawpdf`. A–D `skills-check.json` still lists those missing bins.

Priority for later evaluation without personal accounts:

| Priority | Skill | Missing bin | Why it is useful | Account need | Later-eval note |
| --- | --- | --- | --- | --- | --- |
| 1 | `summarize` | `summarize` | local text, PDF, and URL summarization | none for a local file | install method recorded as brew; not installed |
| 2 | `nano-pdf` | `nano-pdf` | PDF edit after extraction | none for a disposable PDF | skill install metadata names `uv` |
| 3 | `apple-notes` | `memo` | local Notes create/read | none for a disposable note | macOS Notes access may still need a later permission decision |
| 4 | `apple-reminders` | `remindctl` | local reminders | none for a disposable list | Reminders access may still need a later permission decision |
| 5 | `obsidian` | `obsidian` | local vault notes | none if a disposable vault is used | requires Obsidian 1.12.7+, CLI enabled, and the app running |
| 6 | `openai-whisper` | `whisper` | local audio transcription | none for a disposable clip | needs an audio fixture later |

Hold until a later account or token decision: `himalaya`, `gog`, `notion` (`ntn` missing and `NOTION_API_TOKEN` unset), `github` / `gh-issues`, `trello`, `wacli`, `xurl`. Hold `peekaboo` unless native computer-use is later approved. `invoice-processing` needs no extra binary.

This inventory does not install anything. The first approved evaluation should use already-installed file tools, `clawpdf`/`pdf`, and managed browser. Dependency installs come after those workflows unless a later approval names one binary.

## Execution order if later approved

1. Preflight hashes, Gateway, unloaded models, and invoice backups.
2. Cell 2A invoice-processing on the text invoice with current file tools.
3. Cell 2B invoice-processing on the synthetic PDF, only if temporary `pdf` exposure is approved.
4. Cell 1 managed-browser form, only if temporary `browser` exposure and the `127.0.0.1` exception are approved.
5. Optional model comparison on the same two workflows, only if named loads or downloads are approved.
6. Restore config, browser policy, invoice files, processes, and unloaded models. Record a short scorecard.

## What this preparation does not do

- Expose agent `browser` or `pdf`
- Start a managed-browser session
- Load or download a model
- Install a skill dependency
- Send email or open a personal account
- Repeat sandbox TextEdit, Preview, Numbers, or operator browser tests
- Change the LocalPilot controller or desktop adapter
- Grant desktop permissions or attach personal Chrome
