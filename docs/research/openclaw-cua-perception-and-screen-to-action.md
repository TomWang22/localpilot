# OpenClaw CUA perception and screen-to-action integration

**Status:** Recorded 2026-12-27 America/New_York. This is OpenClaw research only. It does not implement LocalPilot. No configuration, Tool Search, CUA exposure, permission, model, routing, or session change was applied. No assignment was issued. Nothing was installed or downloaded. The software evaluation below is prepared and unexecuted.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Installed CUA Driver `0.37.0`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition A:** A-chat is complete and recorded in `docs/research/openclaw-condition-a-chat-six-turn-report.md`. A-files failed and is recorded in `docs/research/openclaw-condition-a-files.md`. The completed A-chat session remains `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`. Condition B remains unapproved.  
**Prior records reused:** `docs/research/openclaw-executable-procedures-and-demonstration-learning.md`, `docs/research/openclaw-capability-composition-investigation.md`, and `docs/research/phase-0b8-peekaboo-cua-component-survey.md`.  
**Empirical test plan:** `docs/research/openclaw-empirical-integration-test-plan.md`.

The objective remains a general-purpose software operator that can be taught unfamiliar applications. This investigation asks whether local screen understanding can cooperate with mouse, keyboard, verification, and reusable learned procedures.

## Evidence labels

- **Runtime-verified:** a command, transcript, Gateway record, or local process check executed on this Mac.
- **Driver-described:** live `cua-driver describe`, `extension status`, or embedded driver documentation extracted from the installed binary.
- **Official documentation:** current CUA docs or GitHub pages fetched on 2026-12-27. Live website text can drift from installed driver 0.37.0. Installed describe and embedded `VISUAL.md` take precedence when they conflict.
- **Source-inspected:** research clone or installed runtime source.
- **Documented:** installed OpenClaw docs.
- **Missing:** inspected surfaces do not provide the capability.
- **Unverified behavior:** a schema or document exists, but no capture, parse, click, or skill write was executed.

## Current preserved state

Runtime-verified at 20:42 EST:

- A-chat still has 2 messages. User text remains `Hey. How's it going?`.
- Config checksum matches. `toolSearch` remains false. `imageModel` is unset. Primary model remains `ollama/qwen3:4b-instruct`.
- Molty `alsoAllow` still has no `cua-driver__*` tools. Direct CUA MCP remains `--direct` with `toolFilter.include` limited to `list_apps`, `list_windows`, and `get_window_state`.
- Native node remains paired and disconnected. OpenClaw.app is not running. ProbeWindows, TextEdit, Chess, and CUA Driver processes are absent.
- `ollama ps` is empty. Snapshot hashes still match. Invoice-processing remains the only live workshop skill.
- `cua-driver extension status cua-perception` reported `not installed (healthy)`, protocol 1.
- Host remains Apple M2 Pro with 16 GB. `memory_pressure` reported 17179869184 bytes. No model was loaded.
- Chess, Preview, TextEdit, Keynote, Numbers, Pages, Grapher, and Freeform are present on disk. None was launched.

Describe and status commands spawned short-lived `cua-driver` processes that exited. No daemon remained.

## 1. cua-perception in depth

### Identity, license, platforms, installation

| Item | Finding | Evidence |
| --- | --- | --- |
| Upstream repository | [trycua/cua](https://github.com/trycua/cua) | Official documentation; installed package `repository` field |
| Product docs | [Cua Driver](https://cua.ai/docs/cua-driver) and [Parse visual regions](https://cua.ai/docs/cua-driver/guides/visual-regions) | Official documentation |
| Extension docs | [perception-extension.md](https://raw.githubusercontent.com/trycua/cua/main/libs/cua-driver/docs/perception-extension.md) | Official documentation |
| Latest fetched release | [cua-perception v0.2.1](https://github.com/trycua/cua/releases/tag/cua-perception-v0.2.1), published 2026-09-26 | Official documentation |
| Driver license | Installed `@trycua/cua-driver` 0.37.0 is MIT. Darwin native package is `MIT AND MPL-2.0`. Default Driver works without perception. | Source-inspected package files; driver-described `VISUAL.md` |
| Perception worker license | Worker is MIT. OmniParser icon detector is AGPL-3.0-only. PP-OCR detector and recognizer are Apache-2.0. ONNX Runtime keeps its own notices. | Driver-described `VISUAL.md`; official documentation |
| Supported platforms | Official release artifacts exist for macOS arm64, Linux x64, and Windows x64. `parse_visual_regions` is listed for macOS, Linux, and Windows. | Official documentation |
| Apple Silicon | This Mac is darwin-arm64. A matching `aarch64-apple-darwin` archive exists in the v0.2.1 release. Installed driver is 0.37.0. Compatibility of that exact pair is unverified because the catalog was not inspected or installed. | Runtime-verified host and driver version; official release page |
| Install size | Official guide says about 425 MB. The v0.2.1 macOS arm64 archive is listed as 406.3 MB compressed. Unpacked size is unverified. | Official documentation |
| Install method | Explicit `cua-driver perception install` or `cua-driver extension install cua-perception --catalog ...`. Parsing never installs it. A missing extension returns `not_installed`. | Driver-described; official documentation |
| Current host | Not installed. | Runtime-verified |

Cua Driver itself needs no Cua Spaces, VM, or sandbox. Official Driver docs require macOS 14 or later, plus Accessibility and Screen Recording. The installed SDK README says the macOS native package requires macOS 13 or newer. That version difference remains unresolved. This Mac is macOS 26.5.1 from the prior host record.

Official visual-regions docs currently mark perception as frozen: fixes only, no new features or model releases, and possible later removal after a one-release notice. That is a product-status warning for any later LocalPilot design.

AGPL obligations are a later distribution question. Official notices say private on-machine use does not trigger source-distribution duties, while redistribution or a hosted service can. This investigation did not install the artifact.

### Integration surface

`cua-perception` is an optional CUA Driver extension, not a standalone MCP server and not an OpenClaw plugin. Driver-described and official documentation.

The Driver owns capture and input. The worker parses one admitted PNG and returns observations. It does not capture the screen, choose an action, or send input.

`parse_visual_regions` is a CUA MCP/CLI tool on the Driver. OpenClaw can reach it only if that tool is later added to the registered CUA MCP filter and Molty `alsoAllow`. It is currently absent from both.

Native OpenClaw `computer` actions do not include `parse_visual_regions`. Source-inspected native CUA wrapper and documented action list.

### How `parse_visual_regions` communicates

Driver-described input schema:

- required `capture_id` from `get_window_state` or `get_desktop_state`
- optional `options.kinds` of `text` and/or `icon`
- optional `min_confidence` 0–1
- optional `max_regions`
- optional `session`

The Driver capture registry resolves `capture_id` to the exact pixels and action-coordinate transform. The worker is started for each parse and ended afterwards. It receives only the PNG and bounded options. Official docs say it does not require Python, does not inherit the Driver environment, and on macOS is Seatbelt-sandboxed with network denied.

A one-shot CLI process cannot resolve another process's `capture_id`. Capture, parse, action, and reobservation need one persistent MCP connection or SDK runtime.

CLI `cua-driver perception parse --image ... --capture ... --json` parses a local PNG. Its result sets `action_eligible` false and `action_authority` none. That path cannot authorize a Driver action.

### Locality, models, credentials, resources

- Parsing is local. Official docs and driver docs describe a local worker and packaged models. No parse API credential is required.
- The extension bundles its own detector and OCR models. It does not use `qwen3:4b-instruct` or `qwen3-vl:2b`.
- Python is not required for the installed worker. The optional `jev-use` example uses Python and an external chooser key; that example is not part of OpenClaw.
- Official notices say the worker loads a CPU-only ONNX Runtime library from the extension package. GPU acceleration is not part of the reviewed runtime. Actual Apple Silicon latency is unverified.
- Numeric RAM and latency are unverified. The worker is memory- and CPU-limited, but the numeric caps were not present in the extracted docs. This 16 GB host already runs a 4B text model; a later parse would add a short-lived worker. That coexistence is unmeasured.
- No download or install was performed, so no local artifact hashes were recorded.

### What it recognizes

Official and driver docs: text regions and icon regions. OmniParser supplies icon detection. PP-OCR supplies text detection and recognition.

It extracts bounding boxes. It does not perform higher-level visual interpretation, decide that a region is a button, or recommend an action. Driver `VISUAL.md` says OCR text, an icon label, or an `interactive` hint is not proof that a region is actionable.

It is not a replacement for accessibility. Prefer an AX element when one names the same control.

### Structured output format

Installed contract schema `cua.visual_regions_v1`, driver-described from `libcua_driver_sdk.dylib`:

`ParseVisualRegionsOutput` fields:

- `schema`
- `capture`
- `parser`
- `regions`
- `warnings`
- `timing`
- `request_id`

Each `VisualRegion`:

- `id`, unique within the parse
- `kind`: `text` or `icon`
- `bounds`: integer half-open pixel edges `[x, x+width) x [y, y+height)`, origin top-left of the source PNG
- `text` for text regions, `label` for icon regions
- `confidence`
- `interactive` hint
- `parent_id`, `group_id`, `reading_order`

Capture provenance includes `capture_id`, source (`window` with pid/window_id, or `primary_desktop`), screenshot identity (`width`, `height`, `mime_type`, `sha256`), `action_coordinate_space`, and `captured_at`.

Action-coordinate space is either screenshot pixels or a six-coefficient affine:

- `action_x = m11 * px + m12 * py + tx`
- `action_y = m21 * px + m22 * py + ty`

Callers must map through that transform and must not rescale by hand.

Validation rejects a wrong schema, non-unique ids, bounds outside the screenshot, confidence outside 0–1, and parent/group cycles.

No parse was executed, so no live JSON sample exists.

### Can `qwen3:4b-instruct` consume the results without pixels?

Yes, if the tool result is the JSON region list. The contract is model-neutral structured text. The current model has `completion` and `tools`, not vision.

Conditions:

- `parse_visual_regions` must later be allowed.
- The capture that produced `capture_id` still needs a screenshot. Default `get_window_state` includes an image. Source-inspected MCP projection keeps image blocks. A text-only session replaces image blocks with `Image reading is disabled.` Source-inspected `sessions/messages.ts`. The model can still receive accompanying text and structured JSON if those are present.
- `include_screenshot: false` returns the AX tree only. Whether that read still returns a usable `capture_id` is unverified. Perception needs a retained screenshot capture.
- `imageModel` does not auto-describe MCP screenshots. Prior investigation finding stands.

The text model can choose among region labels and coordinates. It cannot inspect the pixels itself.

## 2. Screen-to-action chain

Requested sequence and current cooperation:

| Step | Existing component | Integration class | Current Molty state |
| --- | --- | --- | --- |
| 1. Inspect through accessibility | CUA `get_window_state` with `include_screenshot: false`; native CUA `get_window_state` | Direct CUA MCP is configurable. Native computer is documented and vision-gated. | `get_window_state` registered, not allowed. Native computer denied. Node disconnected. |
| 2. Capture when AX is insufficient | CUA `get_window_state` or `get_desktop_state`; native screenshot | Configurable for direct MCP. Native path needs vision model, app, node, permissions. | Capture tools for desktop state not in the current filter. |
| 3. Extract structured visual information | `parse_visual_regions` after optional extension install | Missing until install and exposure. | Not installed, not filtered in, not allowed. |
| 4. Return information to the text model | MCP JSON/text results | Existing projection path. Image blocks become a placeholder on a text-only model. | Unverified live CUA observation. |
| 5. Select mouse or keyboard action | Model choice, or later stored procedure | Agent-orchestrated today. Parameterized executor missing. | Input tools not allowed. |
| 6. Execute the action | CUA `click`, `type_text`, `press_key`, `hotkey`, `run_steps` | Configurable driver tools. Native computer is a separate surface. | Not allowed. |
| 7. Reobserve and verify | `get_window_state`, `run_steps.observe`, `expect`, `verify_state` | Configurable. | Observation tool registered only. |

The complete chain is not currently runnable. The pieces exist as separate driver or OpenClaw surfaces. Cooperation would be an agent-orchestrated tool sequence unless a later adapter binds capture, parse, action, and verification.

### Coordinate scaling, identity, Retina, movement, stale observations

Direct CUA identities are distinct:

- AX `snapshot_id` and `element_token` `<snapshot_id>:N`
- screenshot `capture_id`
- pid and `window_id`
- native OpenClaw `observationId` / `windowRef` / `elementRef`
- native desktop `frameId`
- Peekaboo refs

These identities are not portable across providers. Prior composition finding stands.

Pixel rules, driver-described and official:

- Window `x,y` are screenshot pixels from the matching capture.
- Desktop `x,y` are desktop screenshot pixels.
- A downscaled desktop image reports original size; later desktop actions with that `capture_id` map back automatically.
- `get_desktop_state` also returns true screen size and backing scale factor. Retina scale is therefore a capture property, not a license to convert by hand.
- `get_screen_size` separately reports logical points and says Retina `scale_factor` 2.0. That tool is a display-geometry read, not the visual-region action space.
- Perception regions are source-PNG pixels. Action mapping comes from the returned transform.
- A capture-bound click consumes the capture. At most one action per capture. Official docs.
- Stale, expired, moved, resized, scrolled, or identity-changed captures must be retaken. Regions must not be reused after those events.
- Window-relative pixels need a screenshot read in the same session. A new `get_window_state` replaces the previous AX snapshot and stales its tokens.
- Native OpenClaw computer projects desktop coordinates onto `COMPUTER_REF_WIDTH` 1280 and binds them to `frameId`. That is a different adapter from direct CUA `capture_id`.

Visual regions can be associated with CUA mouse actions only by a local caller that:

1. keeps the same persistent session,
2. maps a point through the returned action transform,
3. sends one click with `x`, `y`, exact target, `delivery_mode`, and the same `capture_id`,
4. never strips `capture_id` to retry a stale capture,
5. reobserves afterwards.

That association is documented for single `click`. Whether `run_steps` pixel steps accept the same `capture_id` is unverified; the live `run_steps` schema did not advertise `capture_id`.

Native OpenClaw computer has no documented `parse_visual_regions` adapter. Mapping region boxes onto native `frameId` coordinates would be missing adapter work.

Canvas and game viewports may expose no useful AX tree and may ignore background pixel events. Driver macOS docs say those surfaces often need authorized foreground delivery. Chess.app and Keynote canvases are candidates for that limit. Unverified on this Mac.

### Native integration versus orchestration versus missing adapters

- **Native integration:** OpenClaw `computer` wraps a subset of CUA or Peekaboo. It does not expose perception, `run_steps` role/label batches, or capture-bound visual clicks.
- **Agent-orchestrated sequence:** a later Molty turn could call allowed CUA MCP tools in order. That still needs tool exposure, permissions, persistent MCP session, and a model that can read JSON.
- **Missing adapters:** perception install and exposure; screenshot-to-JSON-only projection for the text model; region-to-click binder that preserves `capture_id`; `run_steps` visual-click support if absent; native computer perception; host-side parameterized procedure runner; human demonstration capture.

## 3. Reusable application knowledge

Skills can retain application knowledge as Markdown and companion files. They cannot currently execute that knowledge without the model rewriting tool calls.

| Knowledge | Where it could live | Already supported | Gap |
| --- | --- | --- | --- |
| Application identity and window structure | `SKILL.md` plus `references/app.md` | Companion files and `skills_read` | No live GUI skill |
| Semantic controls | Role/label lists in references | Text storage | No binder from skill text to `run_steps` |
| Graphical controls and visual landmarks | Landmark names, OCR strings, icon labels | Text storage | Perception not installed; no region-to-action adapter |
| Keyboard shortcuts | Markdown tables | Text storage | Model must still emit `hotkey` / `press_key` |
| Navigation procedures | Ordered steps in `SKILL.md` | Markdown procedures | Interpreted each run |
| Variable task inputs | Skill prose and chat | Conversational | No parameter contract |
| Reusable `run_steps` templates | `templates/*.json` | File storage up to 256 KiB | No executor that fills and submits the template |
| Expected outcomes | `expect` / `verify_state` predicates in a template | Driver supports checks | Skill cannot run them by itself |
| Error recovery and human escalation | Markdown recovery notes | Chat, `/stop`, native Take Control | Direct MCP bypasses host lock; no procedure pause/resume API |

Companion files do not require unrestricted shell access. `skills_read` can load UTF-8 companion files. `scripts/` can be stored, but Molty denies `exec`, so stored scripts are not an execution path.

`command-dispatch: tool` can call one registered tool with raw command text. That is not a parameterized CUA runner.

A practical later pattern, still unimplemented: one interface skill for the application, one task skill for a procedure, `references/` for landmarks and shortcuts, `templates/` for `run_steps` JSON, and a later host executor. Today the model would still read those files and call tools itself.

## 4. Learning through guided software operation

Prepared interaction, unexecuted:

1. Human names an unfamiliar disposable application and the desired outcome.
2. Agent inspects the interface and states what it can and cannot see.
3. Agent performs one action.
4. Human corrects a wrong control, a missed dialog, or an unsafe next step.
5. Agent reobserves, continues, and verifies the postcondition.
6. Agent proposes two retained artifacts: an application-interface skill and a task skill.
7. Human confirms or edits the lesson.
8. A fresh session later applies the task skill with changed inputs.

Separate the two knowledge types:

- **Application interface:** identity, windows, menus, semantic controls, visual landmarks, shortcuts, common dialogs, and recovery. This should survive many tasks.
- **Particular task:** one goal inside that application, with variable inputs, ordered actions, expected outcomes, and stop conditions.

Skill Workshop can create or patch Markdown skills and write companion files. Background review defaults to `auto` unless configured otherwise. Explore has an empty `skill-workshop` plugin entry, so the documented default applies. Documented.

Whether a review can retain both types depends on transcript evidence. Textual corrections can be stored. Screenshots in a computer-use transcript may be omitted or unreadable to the review model. That retention is unverified. Workshop review is not a demonstration compiler.

Human demonstration of the GUI remains missing. Guided operation plus conversational correction is the currently plausible teaching path.

## 5. Software evaluation

Unexecuted. Starts only after Condition A and later explicit approval.

Retain:

- **ProbeWindows** first. Source-inspected `ProbeWindows.swift`: labeled AppKit buttons and fields, plus custom-drawn circle, square, and triangle. Useful for AX-first operation and a visual fallback on the shapes.
- **TextEdit** second. Present on disk. Tests menus, typing, dialogs, and keyboard shortcuts in a real app. Use a disposable document only.

Chess.app is suitable as a graphical-perception probe: custom-drawn board, mouse selection, menus. It is a weak productivity analog. Present on disk, not launched.

A more representative productivity application is **Keynote**. It is present on disk. A later disposable-deck task would need custom graphical slide controls, menus, dialogs, mouse operations, and keyboard shortcuts. Numbers is a similar alternative. Neither was launched. Personal documents stay out of scope.

Evaluation cases:

| Case | What changes | Pass condition |
| --- | --- | --- |
| Changed inputs | Different ProbeWindows note, TextEdit sentence, or Keynote title | Procedure uses the new input and verifies it |
| Changed layout | Move or resize the window; later, a different display scale if available | Fresh capture; no reused stale coordinates |
| Unfamiliar state | Unexpected dialog, Reset probe, unsaved-document sheet | Stop or recover without discarding data |
| Recovery | Human corrects a wrong click | Reobserve, continue, retain the correction |
| Fresh session | New chat, same skills | Independent reuse without teaching-session history |

Identical replay of one recorded trajectory is not a pass.

## 6. Minimum missing integration components

| Component | Classification | Current evidence |
| --- | --- | --- |
| Screen perception, AX | Configurable | Direct CUA `get_window_state` exists; not allowed to Molty; live read unverified |
| Screen perception, visual regions | Missing on this host | Tool advertised; extension not installed; not exposed |
| Screen perception, native computer | Configurable, currently blocked | Vision-gated; node disconnected; Peekaboo default |
| Mouse execution | Configurable | CUA click/drag/scroll exist; not allowed; native computer denied |
| Keyboard execution | Configurable | CUA type/key/hotkey exist; not allowed |
| State verification | Configurable | `expect`, `observe`, `verify_state` exist; not allowed |
| Procedural persistence | Existing for Markdown; requiring orchestration for executable sequences | Workshop skills and companion files exist; invoice skill is Markdown only |
| Parameterized execution | Requiring orchestration | `run_steps` accepts JSON arguments; no stored parameter contract or host executor |
| Human demonstration capture | Missing | Recording captures agent actions; no human-to-skill compiler |
| Desktop ownership and interruption | Existing native; requiring orchestration for direct MCP | Native Take Control documented. Direct MCP bypasses that host lock. `/stop` remains. |
| Context and memory efficiency | Configurable | 16K context; Tool Search off; model unloaded between Condition A turns. Batched `run_steps` is advertised efficiency, unmeasured here. |

The smallest later integration, after approval, is still not an install of perception. First allow screenshot-free AX observation and a bounded ProbeWindows act-verify loop. Add capture plus `parse_visual_regions` only when AX cannot identify a control.

## Unresolved questions

- Installed driver 0.37.0 compatibility with perception v0.2.1, without inspecting a downloaded catalog.
- Whether screenshot-free `get_window_state` returns a usable `capture_id`.
- Live ProbeWindows AX coverage of buttons versus drawn shapes.
- Whether `run_steps` pixel steps accept `capture_id`.
- Numeric perception RAM, latency, and whether the worker uses Apple GPU or CPU.
- Skill Workshop retention of GUI corrections and omitted screenshots.
- Keynote AX coverage of the slide canvas.
- A-chat turn 2 context growth remains unmeasured.

## What stayed unchanged

- No config edit, Tool Search, permission grant, CUA restore, model load or download, perception install, app launch, or assignment.
- Condition A is accepted as recorded. A-files failed. A-teach isolation failed. A-recall failed. Condition A findings are consolidated in `docs/research/openclaw-condition-a-consolidated-report.md`. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`.
- Recovered Molty, Clawrence, WhatsApp pairing, skills, and permission boundaries remain as recorded above.

## Sources

- [trycua/cua](https://github.com/trycua/cua)
- [Cua Driver](https://cua.ai/docs/cua-driver)
- [Parse visual regions](https://cua.ai/docs/cua-driver/guides/visual-regions)
- [All tools](https://cua.ai/docs/cua-driver/reference/mcp-tools)
- [perception-extension.md](https://raw.githubusercontent.com/trycua/cua/main/libs/cua-driver/docs/perception-extension.md)
- [cua-perception v0.2.1](https://github.com/trycua/cua/releases/tag/cua-perception-v0.2.1)
- [perception third-party notices](https://raw.githubusercontent.com/trycua/cua/main/libs/cua-driver/docs/perception-third-party-notices.md)
