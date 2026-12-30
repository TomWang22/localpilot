# OpenClaw capability inventory

**Phase:** 0B.4 research and planning. Phase 0B.5 later executed RW-01A text evaluation. Phase 0B.7 later executed managed-browser EvalMail infrastructure. This inventory remains the 0B.4 capability record unless a row cites a later phase.  
**Pinned target:** OpenClaw `v2026.12.21`, commit `65b513ad40242d1357f02104f3d2a30d1681f6d6`, license MIT.  
**Checkout:** `/Users/tom/localpilot-upstream/openclaw`  
**Installed package:** `openclaw@2026.12.21` under `/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/`  
**Research date:** 2026-12-26 America/New_York  
**Companion records:** computer use, learning/memory, messaging, deployment, product experience, real-work benchmark specification, build-versus-reuse matrix, and the Phase 0B.4 execution proposal.

This inventory records what OpenClaw appears able to do. It does not claim that a documented or installed capability works reliably.

## Evidence classifications

These labels are not interchangeable.

| Code | Meaning |
| --- | --- |
| 1 | Documentation claim |
| 2 | Source-code verified |
| 3 | Installed-release availability verified |
| 4 | Runtime verified |
| 5 | End-to-end task verified |
| 6 | Failed |
| 7 | Blocked |
| 8 | Not investigated |

A capability can carry more than one code. Classification 3 means the files or plugin are present in the installed package. It does not mean the capability was exercised. Classification 4 in this inventory uses earlier Phase 0B.1–0B.3 runtime records where they apply. Phase 0B.4 did not start the Gateway, load a model, grant desktop permissions, or connect accounts.

## Version applicability

| Surface | Identity | Notes |
| --- | --- | --- |
| Pinned source and installed package | `v2026.12.21` / `65b513ad40242d1357f02104f3d2a30d1681f6d6` | Primary version-specific evidence |
| Current official docs site | `https://docs.openclaw.ai`, fetched 2026-12-26 | Site homepage still names stable `v2026.12.21` |
| GitHub latest stable | `v2026.12.21`, published 2026-12-25 | [Latest release API](https://api.github.com/repos/openclaw/openclaw/releases/latest) |
| Later prerelease | `v2026.12.24-beta.1`, published 2026-12-25 | Outside the pinned evaluation target |
| Host models already on disk | `llama3.2:1b`, `llama3.2:3b`, `llama3.1:8b` | 0B.3 recorded 1B and 3B as completion and tools. Vision capability was not recorded. `llama3.1:8b` stayed unloaded |

Current live docs and the pinned in-tree docs are closely aligned for the pages inspected. Small wording differences exist. Example: live computer-use requirements mention mouse and keyboard control; pinned `docs/nodes/computer-use.md` says Peekaboo also needs Event Posting access. Beta `2026.12.24-beta.1` notes include an install-card change for plugins and skills. That beta behavior is not claimed for the pinned package.

## Prior runtime facts that constrain this inventory

Phase 0B.1–0B.3 already established:

- Isolated Gateway bring-up on loopback, token auth, Control UI inspection, shutdown, and restart.
- Genuine local text inference through Ollama.
- Default Tool Search exposure made small local-model orchestration unreliable.
- Supported configuration can hide Tool Search and remaining minimal tools.
- Genuine bounded 3B `read` of an evaluation fixture succeeded. Workspace escape was denied for 3B.
- Browser and computer use were not tested. Native desktop permissions were not granted.
- No messaging account was connected.
- Packet-level offline isolation remains unproven. ClawHub catalog fetches occurred.

See `docs/research/phase-0b3-executive-summary.md`.

## Product-vision coverage

| LocalPilot target | OpenClaw inventory summary | Highest evidence in this phase |
| --- | --- | --- |
| Live computer-screen observation | On-demand `computer` screenshots; optional Logbook periodic capture; human Desktop panel stream | 1, 2, 3. Continuous model awareness was not found |
| Native mouse and keyboard | `computer` tool and `computer.act` node command | 1, 2, 3. Runtime 7/8 |
| Arbitrary applications | Desktop computer use plus browser automation | 1, 2, 3. Runtime 8 |
| Natural-language task delegation | Gateway agent loop, Control UI, channels | 1, 2, 3. Conversational 4 from 0B.2/0B.3 was poor on small local models |
| Learning from instructions | `SKILL.md` and Skill Workshop text skills | 1, 2, 3. Runtime 8 |
| Learning from demonstrations | No GUI demonstration-to-procedure pipeline found | 2 absence; 8 for any undocumented path |
| Retaining approved corrections | Skill Workshop patch/undo; default `auto` applies immediately | 1, 2, 3. Runtime 8 |
| Reuse on unfamiliar inputs | Skills are instructions loaded into later sessions | 1, 2. Runtime 8 |
| Persistent local knowledge | Markdown memory, memory-core, sessions, optional Knowledge plugin | 1, 2, 3. 0B.2 session recall through OpenClaw was poor |
| Human interruption and approval | Desktop Take control; exec approvals; `ask_user`; permission modes | 1, 2. Computer-use docs describe no per-action approval after authorization |
| Asynchronous execution | Cron/automations, subagents, restart-resume input | 1, 2, 3. Runtime 8 |
| Existing messaging services | Many channel plugins | 1, 2, 3 for Telegram bundled presence. Account use 8 and forbidden here |
| Private LAN deployment | Loopback default; LAN bind; TLS 1.3 helpers | 1, 2. 0B.1 runtime verified loopback only |
| Local foundation-model inference | Ollama and other local provider plugins | 2, 3, and 4 for text 1B/3B |
| Straightforward installation | Installer, npm, native apps | 1. Official installer and native app 8. 0B.1 used a technical isolated npm prefix |

## A. Computer use and visual observation

Detailed record: `docs/research/openclaw-computer-use-investigation.md`.

| Capability | Evidence | Classification | Limitation |
| --- | --- | --- | --- |
| Native `computer` tool | `src/agents/tools/computer-tool.ts`, `src/agents/openclaw-tools.ts` | 1, 2, 3 | Requires a vision-capable model. `createOpenClawTools` omits the tool when `modelHasVision === false` |
| `computer.act` | Docs and node protocol files in installed `dist/` | 1, 2, 3 | Runtime 8 |
| CUA Computer plugin | `extensions/cua-computer`; installed `dist/extensions/cua-computer`; `@trycua/cua-driver` 0.37.0 MIT | 1, 2, 3 | Docs mark Windows/Linux experimental. Manifest `enabledByDefault: true`, but non-Darwin registration still requires explicit enable. Darwin needs app-provided `OPENCLAW_CUA_DRIVER_ENDPOINT` |
| Peekaboo / Peekaboo Bridge | `docs/platforms/mac/peekaboo.md`; macOS app sources | 1, 2 | Requires OpenClaw.app. App is not installed on this host. Runtime 8 |
| macOS companion | `apps/macos` | 1, 2 | Not installed. `/Applications/OpenClaw.app` absent. Default launch would use `~/.openclaw`; isolated attach remains untested |
| Codex-native computer use | `docs/plugins/codex-computer-use.md`; `extensions/codex` | 1, 2 | Installed dist has no `codex` extension directory. Requires Codex runtime |
| Browser automation | `extensions/browser`; Playwright-core 1.66.0 Apache-2.0; `chrome-devtools-mcp` 1.12.0 | 1, 2, 3 | 0B.1 observed Browser plugin Disabled in this evaluation config. Runtime task 8 |
| Screenshot acquisition | `computer` `screenshot`; node `screen.snapshot` | 1, 2 | Model screenshots are on-demand. Cap `COMPUTER_REF_WIDTH = 1280`, JPEG quality `0.85` |
| Observation frequency / streaming | Human Desktop observe path under `src/gateway/desktop/`; optional Logbook | 1, 2, 3 | Logbook `enabledByDefault: false`. Continuous model stream was not found |
| Mouse, keyboard, scroll, drag | Documented `computer` actions; source action lists | 1, 2 | Runtime 8 |
| Window selection and accessibility | Documented `list_windows`, `get_accessibility_tree`, `elementRef` | 1, 2 | Runtime 8 |
| Multiple monitors / Retina | Frame IDs and `screenIndex`; CUA `multiDisplay: false`; Peekaboo `multiDisplay: true` | 1, 2 | Runtime 8 |
| Native vs web apps | Computer use for native; browser plugin for managed Chromium | 1, 2 | Runtime 8 |
| Desktop lock / permission revocation | Docs: lock ends macOS computer use; source reads `CGSSessionScreenIsLocked` | 1, 2 | Runtime 8 |
| Human interruption | Take control pauses agent input | 1, 2 | Runtime 8 |
| Visual action verification | Docs: check the visible result; source recaptures after 500 ms; CUA can report `suspected_noop` | 1, 2 | Runtime 8. Recapture is not proof the requested goal succeeded |

Presence of a computer-control plugin does not establish local multimodal execution. Current host models used in 0B.3 are text/tool models. Computer use on this host is blocked until a vision-capable model is approved and loaded, and until desktop permissions are granted.

## B. Agent orchestration

| Capability | Evidence | Classification | Limitation |
| --- | --- | --- | --- |
| Task decomposition / planning | Agent loop in `docs/concepts/agent-loop.md` and `src/agents/embedded-agent-runner/` | 1, 2 | No dedicated planner process was verified. 0B.3 default orchestration failed on 1B/3B |
| Multi-step execution | Agent loop tool turns | 1, 2, 4 partial | 0B.3 3B completed a bounded workspace read. Broader multi-step office tasks 8 |
| Dynamic tool selection / Tool Search | `docs/tools/tool-search.md`; default enabled when unset | 1, 2, 4 | 0B.3: default Tool Search degraded 1B/3B. Disable is supported |
| Tool isolation | Tool policy, denies, `tools.fs.workspaceOnly` | 2, 4 | 0B.3 verified workspace containment for 3B `read` |
| Subagents | `docs/tools/subagents.md`; `sessions_spawn` | 1, 2 | Runtime 8 |
| Model routing | Provider plugins; `extensions/clawrouter` present in installed dist | 1, 2, 3 | Runtime routing among local models 8 |
| Task-specific prompts | Workspace bootstrap files and skills | 1, 2, 4 | 0B.3 showed prompt/tool injection changed small-model behavior |
| Structured output | Model-dependent; optional `llm-task` plugin for JSON-only calls | 1, 2, 3, 4 partial | Direct 3B produced some exact structured replies. OpenClaw D did not. `llm-task` docs require explicit enable |
| Error recovery | Tool errors returned to the model | 1, 2, 4 partial | Direct 1B recovered from an unknown lookup code. OpenClaw recovery on office tasks 8 |
| Checkpoints / durable task state | Session SQLite transcripts; cron store; restart-recovery docs | 1, 2 | Restart recovery asks the agent to continue. Exactly-once external effects are not guaranteed |
| Long-running tasks | Cron, subagents, computer `wait` | 1, 2 | Runtime 8 |
| Restart recovery | `docs/gateway/restart-recovery.md`; `docs/tools/subagents/operations.md` | 1, 2 | 0B.1 verified Gateway process restart. Interrupted office-task recovery 8. Sub-agent crash resume docs disagree |

## C. Learning and memory

Detailed record: `docs/research/openclaw-learning-memory-investigation.md`.

| Capability | Evidence | Classification | Limitation |
| --- | --- | --- | --- |
| Skill Workshop | `extensions/skill-workshop`; installed; `enabledByDefault: true` | 1, 2, 3 | Runtime 8 |
| Skill create/modify | `skill_workshop` actions create/patch/write/archive/restore | 1, 2 | Runtime 8 |
| Memory-core | Installed `dist/extensions/memory-core` | 1, 2, 3 | Docs: implicit when `plugins.slots.memory` is unset. Runtime 8 |
| Knowledge vault | Optional memory provider | 1, 2, 3 | Docs: stays off until selected. OCR/transcription/semantic search not implemented |
| Conversation persistence | Session SQLite documented | 1, 2, 4 | 0B.2 session identifier persisted; useful recall through OpenClaw was poor |
| Long-term retrieval | `MEMORY.md`, `memory_search`, `memory_get` | 1, 2 | Runtime 8 |
| User preference retention | Optional `USER.md` | 1, 2 | Runtime 8 |
| Procedural memory | Learned `SKILL.md` instructions | 1, 2 | Text procedures, not a verified GUI motor policy |
| Learning from NL instruction | `/learn` and human-authored skills | 1, 2 | Runtime 8 |
| Learning from demonstrations | No demonstration recorder found in inspected docs/source | 2 absence | 8 for undocumented paths |
| Learning from corrections | Docs: agent patches a misleading skill; default `auto` | 1, 2 | Runtime 8. Default applies without a separate approval unless `propose` |
| Skill reuse after restart | Files under agent `workshop-skills/` | 1, 2 | Runtime 8 |
| Portability | Markdown skill directories | 1, 2 | Learned skills belong to one agent |
| Versioning | Previous version saved; newest 10 versions kept | 1 | Runtime 8 |
| Approval before learned changes | `autonomous.mode: propose` saves drafts | 1 | Default is `auto` |
| Foundation-model training | Not part of Skill Workshop | 2 | Distinct from procedure files |

OpenClaw’s documented learning path writes and retrieves textual skill instructions. Demonstration-based GUI learning was not found.

## D. Application and document capabilities

| Capability | Likely path | Classification | Limitation |
| --- | --- | --- | --- |
| Email mailbox review | IMAP plugin is a new-mail trigger. Bundled `himalaya` and `gog` skills exist if those CLIs are installed | 1, 2, 3 | IMAP ignores messages already present at first start. `himalaya` and `gog` are absent from this host PATH |
| Gmail | Pub/Sub + `gog` + public HTTPS hook; `gog` skill | 1, 2, 3 | Requires external Google tooling. `gog` binary absent here |
| Spreadsheets | `web_fetch` sends remote `.xlsx` to a fetch provider; `gog` skill for Sheets; CSV can be read as text | 1, 2, 3 | `read` refuses binary Office files. Without a provider, `web_fetch` cannot read the document. Firecrawl is not in the installed core dist. `gog` absent |
| Word documents | `web_fetch` provider path for `.docx`; `gog` skill for Docs | 1, 2, 3 | Local `.docx` is not first-class. Inbound OOXML text is not extracted automatically. `read` refuses the binary |
| PDFs | `pdf` tool; `document-extract` plugin; `clawpdf` 0.3.4 MIT | 1, 2, 3 | Extractor is PDF-only. Docs: 20 pages, 10 MB, 10 PDFs. Native PDF mode is Anthropic/Google. `pdf` has empty core profiles |
| Scanned documents | PDF fallback renders pages under 200 extracted characters; optional `local_image` OCR | 1, 2, 3 | Render path needs a vision model. Managed llama.cpp OCR setup is documented for Linux x64 and was not run |
| Handwritten documents | No dedicated handwriting pipeline. Knowledge docs say OCR is not implemented | 1, 2 | At best a vision or OCR read of an image. Quality 8 |
| Web forms | Browser plugin | 1, 2, 3 | Runtime 8 |
| File management | `read`, `write`, `edit`, `apply_patch`, `ls`; `file-transfer` for paired nodes | 2, 3, 4 | 0B.3 verified workspace `read` for 3B. `read` refuses binary documents. `file-transfer` docs cap node binaries at 16 MB |
| Arbitrary desktop apps | Computer use | 1, 2, 3 | Runtime 8; vision and permissions required |
| Data extraction | Model plus tools; PDF extractor | 1, 2 | Quality 8 |
| Report generation | Model-written files; `show_widget`; Canvas presenter | 1, 2, 3 | Canvas presents widgets on paired macOS panels. It is not a document editor. `team-reports` is absent from the installed dist |
| Deterministic calculations | Possible through `exec` or code tools | 1, 2, 3 | Current eval config denies exec. `code_execution` is remote xAI. Code Mode orchestrates tools and is not a calculator |
| Cross-application workflows | Combination of browser, computer, files, and skills; optional Lobster | 1, 2, 3 | Lobster is absent from the installed dist. Runtime 8 |

Documented `coding` profile includes filesystem, runtime, web, sessions, memory, and `view_image`. Source `core-tool-facts.ts` gives `pdf`, `browser`, and `computer` empty profile lists. Those tools require `full` or an explicit allow. Classification: 1 and 2.

The current isolated evaluation config sets `tools.profile` to `minimal` and denies `browser`, `computer`, `group:runtime`, `group:fs`, and `group:web`. Classification: 2 for the config file. A later RW-01A run therefore needs a dedicated tool policy. The leftover config does not expose workspace `read`.

Installed `document-extract` is `enabledByDefault: true` with `activation.onStartup: false` and contract `pdf` only. Whether Gateway startup loads it remains 8.

Bundled `nano-pdf` and `peekaboo` skills exist. Those binaries are absent from this host PATH.

## E. Messaging and remote supervision

Detailed record: `docs/research/openclaw-messaging-investigation.md`. No account was connected.

| Channel | Packaging in pinned/installed release | Classification |
| --- | --- | --- |
| Telegram | Bundled; installed `dist/extensions/telegram` present | 1, 2, 3 |
| Discord | Official install-on-demand; excluded from core dist | 1, 2; installed 3 absent |
| Slack | Official install-on-demand; excluded | 1, 2; installed absent |
| Microsoft Teams | Official plugin in tree; installed core dist absent. Setup docs still say bundled | 1, 2; packaging conflict remains |
| WhatsApp | Official plugin; Baileys `7.0.0-rc14`; excluded from core dist | 1, 2; installed absent |
| Signal | Official plugin; `signal-cli`; excluded | 1, 2; installed absent |
| iMessage | Official plugin; `imsg`; excluded | 1, 2; installed absent |
| Email as a chat channel | No email channel in `docs/channels/index.md`. IMAP is an automation trigger | 1, 2 |
| WeChat | External Tencent plugin | 1. Docs warn plugin `2.4.8` does not implement OpenClaw pairing |
| X (Twitter) | Bundled in installed dist; `activation.onStartup: false` | 3. Outside the requested channel list. Runtime 8 |

Unknown-sender rejection is documented through DM pairing and allowlists. Runtime pairing rejection remains untested. WeChat `2.4.8` is a documented exception to that default.

## F. Deployment and product distribution

Detailed records: `docs/research/openclaw-deployment-investigation.md` and `docs/research/openclaw-product-experience.md`.

| Capability | Classification | Notes |
| --- | --- | --- |
| Official installer, npm, Docker, native apps | 1 | 0B.1 executed isolated npm prefix only |
| Native macOS app | 1, 2 | Not installed on this host |
| Windows / Linux | 1 | Not runtime-tested here |
| Background service / autostart | 1, 2 | Not installed. 0B.1 confirmed no LaunchAgent |
| Updates and rollback | 1 | Gateway auto-updates off by default. Headless nodes update automatically by default. Not executed |
| Local inference setup | 1, 4 | 0B.2/0B.3 configured Ollama in isolated eval config |
| LAN access | 1, 2 | 0B.1 loopback only |
| Authentication | 2, 4 | Token auth runtime verified in 0B.1 |
| TLS | 1, 2 | TLS 1.3 helpers. Docs: `gateway.tls.enabled` defaults false. 0B.1 used loopback HTTP/WS |
| HTTP/2 and HTTP/3 | 2 | Gateway HTTP server uses Node `http`/`https`. No HTTP/2 Gateway listener found |
| Backup and recovery | 1 | Not executed |
| Licensing | 2, 3 | Core MIT. WhatsApp plugin is external and depends on Baileys; lockfile records `libsignal@6.0.0`. Full plugin license inventory remains incomplete |

## Known limitations

- Phase 0B.4 did not execute computer use, browser tasks, Skill Workshop, memory writes, messaging, or real-work benchmarks.
- Phase 0B.5 executed RW-01A text conditions A0, A1, and A2 on 10 disposable messages with `llama3.2:3b`. Reliable reporting failed. Computer use, native-app runtime, vision models, and learning experiments remained unexecuted.
- Phase 0B.6 loaded authorized `qwen3-vl:2b` and confirmed OpenClaw image input for one disposable screenshot. Direct and OpenClaw screenshot grounding remained unreliable. The `computer` tool was not exposed. Native-app runtime, managed-browser runtime, and Yahoo Mail access remained unexecuted.
- Phase 0B.7 executed isolated managed-browser CLI control against disposable EvalMail. The `llama3.2:3b` browser-agent turn failed. Existing-session attach, Chrome extension install, personal Chrome access, and Yahoo Mail access remained unexecuted.
- Small local text models already failed default OpenClaw orchestration in 0B.3.
- Computer use is gated on a vision-capable model.
- Official IMAP support is a new-mail trigger, not a historical mailbox analyst.
- Local spreadsheets and Word files are not first-class parsers.
- The current evaluation config denies workspace filesystem tools.
- Demonstration learning was not found.
- Nontechnical installation was not executed.

## Unresolved questions

- Can a later approved local vision model drive reliable desktop work on this host?
- Can OpenClaw review a historical mailbox without a community plugin, browser, or desktop mail client?
- Does a default session load `document-extract` despite `activation.onStartup: false`?
- Without Firecrawl, can this install read any remote Office URL?
- Does Skill Workshop retain a human correction across Gateway restart on the pinned package?
- Which messaging channels, if any, fit a private-network product without unofficial protocols?
- Does current `main` after `v2026.12.21` change any inventory item that LocalPilot would otherwise reuse?
