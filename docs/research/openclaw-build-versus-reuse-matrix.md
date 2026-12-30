# OpenClaw build-versus-reuse matrix

**Phase:** 0B.4 research recommendation, updated only where Phase 0B.5, Phase 0B.6, or Phase 0B.7 evidence justified a change.  
**Rule:** no final architectural commitment before real-work evaluation.  
**Pinned target:** OpenClaw `v2026.12.21`, MIT.  
**Prior record:** `docs/research/build-versus-reuse.md` remains the Phase 0A recommendation. This matrix uses the 0B.4 evidence classifications plus 0B.5 runtime or research updates named in the evidence column.

Recommendation meanings:

| Recommendation | Meaning |
| --- | --- |
| Reuse directly | Evidence is strong enough to consider the component as-is after later runtime proof |
| Reuse with configuration | The component exists, but LocalPilot would need supported settings |
| Wrap behind a LocalPilot interface | Reuse the capability, keep product policy outside OpenClaw |
| Extend through a supported plugin | Fill a gap without forking core, if the plugin contract fits |
| Replace with an independent component | OpenClaw does not meet the product requirement on current evidence |
| Defer pending further evidence | Runtime or legal evidence is still missing |

No row is an accepted architecture decision.

## Matrix

| Capability | Current evidence | Recommendation | License | Security | Maintainability | Dependency risk | User experience |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gateway session and loopback control plane | 0B.1 runtime verified bring-up, auth, restart | Reuse with configuration | MIT core | Token auth observed; plugins run in-process | Large TypeScript surface | High coupling to OpenClaw release cadence | Power-user Control UI |
| Local text inference via Ollama | 0B.2/0B.3 runtime verified | Reuse with configuration | Provider plugin in MIT tree; model licenses separate | Local provider can stay on loopback | Provider plugins are numerous | Model quality on this host is the limiting factor | Cloud providers shown first |
| Tool policy and workspace containment | 0B.3 runtime verified for 3B `read` | Reuse with configuration | MIT | Policy outside the model is possible | Config is powerful and easy to mis-set | Default Tool Search hurt small models | Tool profiles are technical |
| Default Tool Search orchestration | 0B.3 failed useful 1B/3B conversation | Replace with an independent component, or wrap with LocalPilot tool exposure | MIT | Over-broad tool surface | Default behavior fights small local models | Prompt/tool injection changes model behavior | Unreliable office assistant |
| Browser automation | 0B.7 executed isolated managed-browser CLI control against disposable EvalMail. The 3B agent turn failed. Existing-session attach was documented and not executed | Defer pending further evidence | Playwright-core Apache-2.0; packaged chrome-devtools-mcp 1.12.0 | Managed profile is better than personal attach; existing-session docs describe profile-level signed-in access | Plugin is in-tree | Chromium lifecycle, Chrome MCP, and extension packaging | CLI control worked; local-model orchestration and existing-tab attach remain unproven |
| Computer use / `computer.act` | Docs, source, installed CUA plugin; 0B.6 configured `qwen3-vl:2b` with image input and still did not expose `computer`. Native app absent. Screenshot grounding failed | Defer pending further evidence | CUA driver MIT; Peekaboo license inventory incomplete | One-time authorization; no per-action approval; screenshots are sensitive | Native app, driver, and model coupling | Vision model, OS permissions, companion app | Not available on current host evidence |
| Peekaboo Bridge / macOS app | 0B.5 confirmed official app listing `2026.12.20` and no macOS DMG on pinned `2026.12.21`. Pinned docs still link `2026.10.3`; pinned Sparkle advertises `2026.12.17`. Default launch uses `~/.openclaw`. App still not installed | Defer pending further evidence | Incomplete inventory | TCC and signed-app identity; Computer Control defaults on | Native Swift app | App/Gateway version pairing untested; isolated attach untested | Needed for documented Mac computer use |
| Codex Computer Use | Docs and source; Codex extension absent from installed core dist | Defer pending further evidence | Separate Codex terms | Codex owns actions | Extra runtime | Cloud/Codex dependency | Not a local-first default |
| Continuous desktop awareness | On-demand screenshots; optional Logbook; human stream | Replace with an independent component if LocalPilot still requires live model awareness | MIT / plugin | Periodic capture increases screenshot retention | Logbook off by default | Vision tokens and disk | Human stream is not model awareness |
| Skill Workshop text skills | Docs, source, installed, default on | Reuse with configuration | MIT | Default `auto` writes without a separate approval | Markdown is inspectable | Learning quality depends on the model | Users can undo; discovery is technical |
| Demonstration-based GUI learning | 0B.5 rechecked CUA recording and trajectory export. Installed CUA Driver 0.37.0 documents agent turn folders with screenshots, accessibility state, and action JSON. Recording is still not a learned procedure. Human demonstration compiler still not found | Replace with an independent component | n/a | Demonstration stores would be sensitive; `action.json` keeps full input arguments | Would be LocalPilot-owned | CUA recording may later supply traces; compiler still absent | Required by product vision |
| Memory files and memory-core | Docs, source, installed; 0B.2 recall poor | Reuse with configuration | MIT | Local files; model still sees memory | Markdown is portable | Retrieval quality unproven on office tasks | Users can read files if they know where they are |
| Knowledge plugin OCR/semantic search | Docs say not implemented | Defer pending further evidence | MIT plugin | Local store | Early plugin | Missing extraction | Incomplete for scanned office docs |
| PDF text extraction | `pdf` tool, document-extract, clawpdf MIT | Reuse with configuration | MIT / PDFium path | Local extraction possible | Native PDF mode prefers Anthropic/Google | Scanned pages need vision | Useful for text PDFs if runtime succeeds |
| Spreadsheet / Word native tools | No first-party local Office parser. `read` refuses the binary. Remote Office needs a fetch provider that is not installed here | Extend through a supported plugin, or replace | Community plugin licenses vary | File writes need policy | Community plugins are extra supply chain | Unofficial plugins or CLIs | Office workers expect this |
| Historical email analytics | 0B.5 RW-01A failed reliable reporting on `llama3.2:3b` for direct text, OpenClaw supplied text, and OpenClaw read-only files. IMAP trigger still ignores existing mail | Extend through a supported plugin, or replace | IMAP plugin in MIT tree; CLI licenses separate | Mail content is sensitive; mutation must stay denied | Official plugin is a trigger, not an inbox analyst | Current 3B local path did not produce a reliable report | RW-01 cannot rely on IMAP trigger alone or on the executed 3B text path |
| Deterministic calculation | 0B.5 found no first-party calculator. A0 and A1 arithmetic failed. Plugin SDK is present. `code_execution` remains remote xAI | Wrap behind a LocalPilot interface, or extend through a supported plugin after a later calculator experiment | xAI path is a cloud service | Shell is high risk | Need a local calculator; unrestricted exec remains unsuitable | Cloud code execution violates local-first default | Office rates must be exact |
| Telegram supervision | Bundled and installed; runtime untested | Defer pending further evidence | MIT plugin; Telegram terms separate | Public relay; pairing documented | Bundled is simpler than other channels | Telegram availability | Familiar phone path |
| Discord / Slack | Source present; not in core dist | Defer pending further evidence | MIT plugins; platform terms | Public relays | Extra install | Plugin distribution | Common workplace chat |
| Microsoft Teams | Public HTTPS webhook documented | Replace with an independent component if private-network operation is mandatory | MIT plugin; Microsoft terms | Public inbound endpoint | Setup is heavy | Tunnel or public host | Common in offices, poor private-network fit |
| WhatsApp | Baileys linked device; plugin external | Defer pending further evidence | Baileys plus `libsignal@6.0.0`; license inventory incomplete | Linked-device credentials | External plugin | Terms and ban risk | Familiar, legally risky |
| Signal / iMessage | Native helpers; unofficial or platform-restricted | Defer pending further evidence | Plugin MIT; helper licenses separate | Account keys on host | Native helper install | Terms risk | Platform-specific |
| WeChat | External Tencent plugin | Defer pending further evidence | External | Tencent infrastructure | Outside core repo | Plugin compatibility | Region-specific |
| DM pairing / unknown-sender rejection | Documented; runtime untested | Reuse with configuration | MIT | Default pairing is the safer documented mode | Shared channel policy | Misconfiguration to `open` | Pairing codes are extra UX |
| LAN bind, TLS 1.3, device pairing | Source present; 0B.1 loopback only | Defer pending further evidence | MIT | Non-loopback requires auth | Bind and TLS config | Discovery is not authentication | Office LAN use untested |
| HTTP/2 Gateway listener | Not found | Replace with an independent component if HTTP/2 remains required | n/a | n/a | Would be LocalPilot or a later OpenClaw change | n/a | Invisible to users |
| Docker distribution | Docs present; stable Hub tag missing in 0B.1 | Defer pending further evidence | MIT | Container bind defaults to LAN | Image availability | Desktop control from containers unproven | Not the first office install path |
| Background service | Documented; not installed | Defer pending further evidence | MIT | Persistent privileged process | OS service differences | Autostart increases exposure | Needed later, not now |
| Backup CLI | Documented; untested | Defer pending further evidence | MIT | Backups contain secrets and transcripts | Documented commands | Restore untested | Office users need a simple restore |
| Nontechnical installer UX | Official installer untested; 0B.1 path was technical | Replace with an independent component for LocalPilot product UX, unless later app onboarding proves otherwise | MIT | Installer scripts are a supply-chain surface | OpenClaw UX can change quickly | Node engine requirement | Current evidence is power-user |
| Plugin SDK | Source present | Reuse with configuration | MIT | In-process plugins | Extensible | Untrusted plugin risk | Hidden from end users |
| Cron / automations | Docs and source; runtime untested | Defer pending further evidence | MIT | Scheduled unattended work | Durable jobs | Restart recovery is not exactly-once | Useful for later async work |
| Exec approvals | Documented; computer use is separate | Wrap behind a LocalPilot interface | MIT | Approval forwarding to chat leaks task context | Policy stacking is complex | Channel-specific UX | Needed for consequential actions |
| Consequential GUI approval | Docs: no per-action confirmation after computer-use authorization | Replace with an independent component | n/a | Required by SR-002 | OpenClaw default is insufficient | Model can act after one grant | Office users need a stop/approve control |

## Cross-cutting assessments

### Licensing

Core OpenClaw MIT permits reuse with notice. Messaging plugins, native drivers, model weights, and community plugins need separate review. WhatsApp redistribution remains unresolved until the published plugin dependency licenses are inventoried.

### Security

OpenClaw can enforce tool policy outside the model. Default computer-use authorization does not provide per-action approval. Screen content is untrusted. Messaging sends content through third-party platforms. Catalog and telemetry fetches occurred in earlier isolated runs.

### Maintainability

OpenClaw releases frequently. A pinned reuse strategy needs a recorded version, not `latest`. The 0B.4 inventory already had to separate stable `v2026.12.21` from beta `v2026.12.24-beta.1`.

### Dependency risk

LocalPilot would inherit Node engine requirements, plugin packaging splits, native companion apps, and model-capability gates. Small local models already failed default orchestration.

### User experience

Reuse of the Gateway does not by itself produce a nontechnical office product. Installation, model choice, permissions, and tool profiles remain operator work.

## What must wait for real-work evaluation

Do not adopt OpenClaw as the LocalPilot product on this matrix alone.

Phase 0B.5 executed the first RW-01A text comparison on `llama3.2:3b`. That run failed reliable reporting. Later experiments still need separate approval:

- whether a later approved model, calculator, or extraction path can complete RW-01 without fabricated counts
- whether PDF extraction works on disposable fixtures
- whether Skill Workshop retains an explanation or correction across restart
- later, whether browser or desktop paths can complete RW-02 and RW-07

Browser, computer use, messaging, local vision, and learning remain deferred.
