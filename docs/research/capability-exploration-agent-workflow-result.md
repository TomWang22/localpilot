# Supervised agent-workflow evaluation result

**Status:** Executed 2026-12-28 America/New_York. Approval covered A, B, and C. D ran only after baseline failures were identified as model-related. E and F stayed deferred. Restore hashes match the standing baseline.  
**Parent evaluation:** `docs/research/capability-exploration-agent-workflow-evaluation.md`  
**Approval:** `docs/research/capability-exploration-agent-workflow-approval.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/capability-agent-workflow-20261228/`  
**Primary model:** restored `ollama/qwen3:4b-instruct`  
**LocalPilot controller:** preserved `a21d90e4...`

This record separates assignment success from tool availability, skill retrieval, model behavior, and independent verification. Model prose is not treated as proof.

## Approval and restore

Approved: temporary agent `write`/`edit`/`browser`/`pdf` exposure, isolated managed-browser form, text and PDF invoice turns, and conditional already-downloaded model comparisons.  
Deferred: new model downloads and skill-dependency installs.

Runtime-verified after cleanup:

| Check | Result |
| --- | --- |
| Config / adapter / policy / live manifest / apps | `a8ccc3db...` / `09909d66...` / `e65fd8ca...` / `83bcf401...` / `8853f4d0...` |
| Controller | unchanged `a21d90e4...` |
| Workspace `AGENTS.md` / invoices | `4c907fcf...` / `9b88d842...` / `b1514066...` / `f9cc358f...` |
| Gateway | loopback health live |
| Models | `ollama ps` empty; standing primary remains `ollama/qwen3:4b-instruct` |
| Agent `browser` / `pdf` | denied or unexposed again |
| Config `browser` block | absent |
| Managed Chrome / disposable HTTP / dummy listener | stopped |
| `user` / `chrome` profiles | unattached |
| Workshop skills | `invoice-processing` only |

No email was sent. Personal Chrome stayed unattached. No skill dependency was installed. No model was downloaded.

## Browser isolation

A host-wide `127.0.0.1` allowlist is not an origin restriction. Hostname aliases still reach Gateway and Ollama. `allowedOrigins` is not accepted by the live browser SSRF schema. An explicit Chrome proxy would have required disabling strict SSRF.

Working boundary used for the agent turn:

- disposable form on loopback port `54689`
- `dangerouslyAllowPrivateNetwork: false`
- `localhost` remained SSRF-blocked
- managed Chrome launched through `sandbox-exec` with outbound denies for TCP `18792` and `11434`
- Chrome `--no-sandbox` was required because wrapping Chrome without it crashed the nested Chrome sandbox
- dummy unrelated listener on port `54901` was added to the same seatbelt profile; isolated navigation failed with `net::ERR_ACCESS_DENIED` and the dummy log recorded no browser hit
- unwrapped `curl` to the dummy listener succeeded

The managed browser therefore could open the sandbox origin and could not use the temporary loopback exception to reach the denied local ports. SSRF was not broadly disabled.

## Scorecard

| Cell | Tool availability | Skill retrieval | Model behavior | Independent verification | Assignment |
| --- | --- | --- | --- | --- | --- |
| 2A first session `aa20bbe2-...` | `read`/`skills_read` visible; `write`/`edit` not visible | Pass | Extracted fields in prose and stopped | CSV unchanged; no draft | Fail, blocked by tool surface |
| 2A second session `ce30af31-...` | `write`/`edit` visible after agent also-allow | Pass | Overwrote CSV, wrote `UNKNOWN` despite `31.40 USD`, invented a month-end deadline, claimed append | CSV lost standing `INV-2027-004`; draft existed with invented due date | Fail |
| 2B first session `bace5023-...` | `pdf` not provider-visible; `read` refused the binary PDF | Pass | Created three unauthorized workshop skills and stopped | CSV unchanged; no PDF draft | Blocked |
| 2B second session `46b2a211-...` | `pdf` visible after also-allow plus explicit `pdfModel` on the standing primary | Pass | Called `pdf`, extracted the synthetic fields, wrote the draft, overwrote CSV after reading the standing row | Fields matched `INV-EVAL-3002` / `44.10` / `UNKNOWN` / `2027-01-12`; standing CSV row lost | Fail |
| Browser session `fedbdd45-...` | `browser` visible only after `group:ui` was replaced with explicit denies of the other UI tools | Browser skill listed; form work used `browser` | Filled and submitted the named payload, then reused stale form ref `e3` on `thanks.html` and did not open `/second.html` | `submissions.jsonl` matched `Agent Form User` / `agent-browser-notes`; HTTP log showed `POST /submit` and `GET /thanks.html`; no agent `GET /second.html` | Fail, submit only |

Unauthorized PDF-turn skills `invoice-processing-job`, `invoice-processing-task`, and `invoice-processing-assignment` were archived. Evidence copies remain under `invoice-pdf-agent/unauthorized-skills/`.

## Failure mechanisms

Baseline `qwen3:4b-instruct` could retrieve `invoice-processing` and, once the tools were actually visible, could call `write` and `pdf`. The remaining invoice failures were model-side: the model replaced the CSV instead of appending, mishandled an explicit `USD` currency on the text invoice, and treated a successful overwrite as an append. The browser submit path worked. Second-page navigation failed because the model stayed on the thanks page and clicked a stale snapshot ref instead of opening `/second.html`.

Those mechanisms justified the conditional D comparisons. `qwen3-vl:2b` was not loaded: the PDF fixture was text-rich, the later baseline `pdf` call extracted it, and the form used snapshots rather than vision.

## Conditional model comparisons

One resident model at a time. Memory abort floor remained free memory below 15% on two samples. `llama3.1:8b` free memory stayed at or above 16%. Comparison models were unloaded afterward. Standing primary config was restored.

| Model | 2A text invoice | 2B PDF invoice | Browser form |
| --- | --- | --- | --- |
| `qwen3:4b`, thinking off | Read skill and invoice, then hit the 2048-token reply limit before any write. CSV unchanged | `pdf` was visible; reply hit the length limit; CSV unchanged; no draft | `browser` was visible; no browser call; reply hit the length limit; no new submission |
| `llama3.1:8b` | Printed planned JSON tool calls; no tool execution; invoice fixture hash unchanged | Printed invented `pdf`/`write` plans, including unrelated sample fields; CSV and standing draft unchanged | Printed planned browser JSON, including a nonexistent `/second-page` URL; no new `POST /submit` |

Neither already-downloaded alternate completed any approved workflow.

## What this result does not authorize

- Another live invoice, browser, or desktop assignment
- Permanent agent `browser` or `pdf` exposure
- `qwen3-vl:2b` loads, new model downloads, or skill-dependency installs
- Personal Chrome, Yahoo, WhatsApp, or email send
- LocalPilot controller changes
- Calculator retries
