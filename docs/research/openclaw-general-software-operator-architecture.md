# OpenClaw general-purpose software-operator architecture

**Status:** Recorded 2026-12-27 America/New_York after Condition A-chat turn 1. This is OpenClaw research only. It does not implement LocalPilot. No configuration, Tool Search, context, permission, CUA exposure, model, or routing change was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition A:** A-chat is complete and recorded in `docs/research/openclaw-condition-a-chat-six-turn-report.md`. A-files failed and is recorded in `docs/research/openclaw-condition-a-files.md`. The completed A-chat session remains `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`. Condition B remains unapproved.  
**Composition follow-up:** `docs/research/openclaw-capability-composition-investigation.md`.  
**Procedure follow-up:** `docs/research/openclaw-executable-procedures-and-demonstration-learning.md`.  
**Perception follow-up:** `docs/research/openclaw-cua-perception-and-screen-to-action.md`.  
**Prior records reused, not re-executed:** native computer-use investigation, Phase 1 infrastructure, Phase 2A observation prep, human-operator substitution, interactive desktop operation, direct CUA MCP investigation, CUA MCP Phase 1, multi-agent operation, demonstration-learning survey, learning/memory, messaging, filesystem permission lifecycle, Phase 0B.6 vision results, Condition A-chat turn 1.

This investigation treats OpenClaw as a candidate general-purpose, teachable software operator. The operator must be able to perceive a graphical application, act with mouse and keyboard, verify the result, learn a reusable procedure from ordinary human interaction, and later repeat that procedure under authorization. Office documents are one application class, not the whole objective.

## Evidence labels

These labels are not interchangeable.

| Label | Meaning |
| --- | --- |
| Documented | Installed OpenClaw docs describe the behavior |
| Source-inspected | Research clone or installed runtime source contains the mechanism |
| Configured | Present in the current explore config or on-disk registration |
| Runtime-verified | A command, status check, log, transcript, hash, or process check ran on this Mac during this inspection or a cited earlier inspection |
| End-to-end verified | An agent actually used the capability to complete a supervised task |
| Blocked | A required grant, exposure, model, node, or approval is currently withheld |
| Unsupported | Inspected product surfaces do not provide the requested behavior |
| Untested | The mechanism exists or is documented, and has not been executed on this Mac |

A documented or installed capability is not claimed as working until a runtime or end-to-end check exists.

## Current preserved state

Runtime-verified at 20:29–20:31:

- Explore config checksum unchanged. `tools.toolSearch` remains `false`. Model remains text-only `ollama/qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384. `imageModel` is unset. Model allowlist contains only `qwen3:4b-instruct`.
- `ollama show qwen3:4b-instruct` reports `completion` and `tools`. It does not report vision.
- `ollama ps` is empty. `qwen3-vl:2b` remains on disk and unloaded. No model was loaded or downloaded.
- Gateway host desktop is disabled. `computer.status` with `probe: false` returned `configured: false`, `available: false`.
- Node `MacBook Pro (4)` is known, paired, and approved, and currently **disconnected**. Nodes: Known 1, Paired 1, Connected 0. Stored perms remain `accessibility=no`, `screenRecording=no`, `eventPosting=no`, `computerControl=yes`.
- `/Applications/OpenClaw.app` is present. No OpenClaw.app or `openclaw-node-worker` process was running. This inspection did not relaunch the app.
- Native `computer`, `browser`, `nodes`, `message`, `view_image`, and `pdf` remain excluded. Molty `alsoAllow` lists the five `files__*` tools and does not list any `cua-driver__*` tool.
- MCP servers remain `files` and `cua-driver`. CUA `toolFilter.include` remains `list_apps`, `list_windows`, and `get_window_state`. Clawrence still denies `cua-driver__*`. No leftover `cua-driver` process remained.
- A-chat `tools.effective` lists files MCP tools and does not list CUA tools. `skill_library` and `skills_read` are marked unavailable in the session preview. The stored A-chat turn-1 prompt still injected those two skill tools, so prompt injection remains the experimental measure.
- WhatsApp default remains enabled, linked, connected, and healthy. Binding remains Molty only. Last recovered WhatsApp inbound remains 19:24:49. Recovered session `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` remains last seq 115, last update 19:24:54, input 9179.
- Clawrence remains `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`, status `done`.
- A-chat history still contains only the 20:04 greeting and 20:05 reply. Input 8791, output 27, run `dc478881-f90a-4298-98dd-dff3a6fb9632`.
- Skill and memory hashes still match the pre-Condition-A snapshot. Workshop list remains `invoice-processing` only. Clawrence has no learned skills.
- After the 20:05:10 flush, no later Ollama `/api/chat` occurred through 20:30. No A-chat skill review ran.
- Disposable `ProbeWindows` binary remains on disk. The process was not running.
- Host memory free percentage 72%. Swap about 3.2 GB used of 4 GB. Apple M2 Pro, 16 GB remains the constraint.

## Broader objective, connected to Condition A

Condition A is measuring whether the current 20-tool conversational surface can stay usable on this hardware. A-chat turn 1 succeeded as ordinary conversation and still cost 8,791 actual input tokens, a 13,926-token estimate, `route=compact_only`, and 49 seconds inbound-to-reply. Most of that wait was Git assembly and first-turn prompt evaluation, not the 27-token reply.

The software-operator objective depends on that same surface remaining responsive after more capabilities are added. Screen, mouse, keyboard, filesystem, research, and messaging should be shared infrastructure. They should appear when a task needs them. They should not silently enlarge every greeting.

The current experiment therefore stays first:

1. Finish Condition A on the current config, including later A-chat turns in the same isolated session.
2. Keep Condition B unapproved until Condition A is recorded.
3. Only after that context and Tool Search comparison, run a separately approved software-operation experiment on disposable applications and synthetic data.

Desktop tools, permissions, vision models, and demonstration capture stay out of Condition A.

## Architecture summary

OpenClaw already has most of the *pieces* of a software operator. It does not yet have a verified, efficient, teachable operator on this Mac.

```text
Human
  Control UI / WhatsApp
        |
        v
Gateway agent session  ---- Skill Workshop / memory
        |
        +-- text tools: files, web, memory, skills
        |
        +-- optional perception
        |     AX / window tree
        |     screenshot
        |     view_image / imageModel
        |
        +-- optional action
              mouse / keyboard / menus / windows
              browser DOM
              filesystem
        |
        v
Verification: reobserve, then tell the human
```

The missing product loop is not “add a screenshot tool.” The missing loop is:

1. Perceive the current application cheaply.
2. Act through semantic controls when possible, and through mouse or keyboard when needed.
3. Verify the change.
4. Ask the human when the UI is unfamiliar or unsafe.
5. Persist a reusable procedure that names labels, states, and stop conditions.
6. Repeat that procedure later without storing expired coordinates or live element tokens.

## 1. Three fundamental computer interfaces

Screen perception, mouse control, and keyboard control are separate capabilities. A useful operator needs all three, plus a verification step after each action.

### Shared desktop-control paths

Documented in `docs/platforms/mac/peekaboo.md` and `docs/nodes/computer-use.md`. Four paths stay separate:

| Path | Role | Current explore state |
| --- | --- | --- |
| PeekabooBridge | OpenClaw.app hosts a local socket for the `peekaboo` CLI | App installed; CLI previously absent; app currently not running |
| Agent `computer` | One Gateway tool for screenshot, pointer, keyboard, windows, and advertised extras | Denied; text-only model would also omit it; node disconnected |
| Codex Computer Use | Codex harness owns its own plugin | Plugin previously absent from this registry; unsupported here |
| Direct `cua-driver mcp` | Ordinary MCP server with CUA schemas | Registered; read tools filtered; not currently allowed to Molty |

These paths are agent-independent infrastructure. Per-agent `alsoAllow` and `deny` decide who may call them. Registering a server does not expose it.

### Screen perception

| Item | Finding | Label |
| --- | --- | --- |
| Native screenshot | `computer` `screenshot` via node `screen.snapshot`. Peekaboo requires Screen Recording. | Documented; source-inspected; blocked |
| CUA window observation | `get_window_state` can return a tree, and with `include_screenshot: false` can omit the image | Documented from prior driver contract; live call untested |
| Accessibility tree | Peekaboo `get_accessibility_tree`; CUA tree in `get_window_state` | Source-inspected; blocked. Prior investigator AX dump failed without assistive access |
| OCR | No first-party desktop OCR tool. Vision models can attempt OCR. Knowledge plugin OCR is documented as unimplemented. | Documented absence; untested as a desktop operator path |
| Visual grounding | Native computer use expects a vision-capable session model and a current `frameId` | Documented; source-inspected |
| App and window state | `list_apps`, `list_windows`, `get_window_state`, `get_cursor_position` | Source-inspected; untested through an agent |
| Change detection | Native input returns a new screenshot or “screen unchanged.” CUA `verify_state` and `run_steps` `expect` checks exist on the driver. | Documented or prior driver contract; agent use untested |
| Logbook | Optional periodic screenshot journal. Disabled. Requires a node, Screen Recording, and Codex auth for structured extraction. | Documented; configured disabled; not a demonstration recorder |
| `view_image` | Inspects a local image. Text-only models use `imageModel` or another vision route. | Documented; source-inspected `image-tool.ts`; currently excluded by `minimal` |
| Browser snapshots | Managed browser can snapshot, screenshot, and answer from page text | Documented; plugin loaded; tool denied |

Model requirements:

- Native `computer` is constructed only when `modelHasVision !== false`. Source: `src/agents/openclaw-tools.ts`. Current `qwen3:4b-instruct` cannot receive this tool.
- Direct CUA MCP is not gated by `modelHasVision`. A text-only model can receive MCP tools if policy allows them. Prior CUA investigation recorded that distinction.
- MCP image blocks are projected as `type: "image"` in `src/agents/mcp-content.ts`. No source path was found that automatically sends those MCP images through `imageModel`.
- `agents.defaults.imageModel` is documented for inbound media and `view_image` when the primary model cannot accept images. It does not enable native computer use, and it does not by itself describe CUA screenshots.

Permission requirements:

- Native Peekaboo observation needs the running Mac node, Computer Control, and Screen Recording. Actionable Peekaboo window state also needs Accessibility.
- Native CUA observation currently needs Accessibility as well as Screen Recording because of node admission, even if a later call skips capture. Prior interactive-desktop record.
- Direct CUA MCP bypasses Computer Control, pairing, Take Control, and `COMPUTER_HOST_BUSY`. Accessibility is still required for AX. Screen Recording is required for screenshots. TCC identity for `--direct` is the driver process, not OpenClaw.app.

Dynamic discovery:

- Tool Search can defer large catalogs. It is currently off. Condition B remains unapproved.
- Native `computer` is not dynamically offered to a text-only session, even if the human later needs a screenshot.
- MCP tools appear only when `toolFilter` and `alsoAllow` name them. Current A-chat prompt injected files schemas and no CUA schemas.

Runtime-verified on this Mac:

- App installed, node paired, Computer Control on, Accessibility / Screen Recording / Event Posting off. Prior Phase 2A UI inspection.
- Current inspection: node disconnected, app not running, `computer` unavailable.
- `qwen3-vl:2b` failed bounded structured observation of disposable screens in Phase 0B.6 and again on ProbeWindows. Thinking traces sometimes contained OCR. Content answers were empty.

Untested:

- Live `get_window_state` with `include_screenshot: false`
- Agent screenshot of ProbeWindows
- Hybrid `view_image` plus CUA MCP
- Whether a text-only turn would omit, fail, or describe a CUA screenshot if one were returned

### Mouse control

| Item | Finding | Label |
| --- | --- | --- |
| Native pointer | `mouse_move`, click variants, `left_click_drag`, mouse down/up, `scroll` | Documented; source-inspected; blocked |
| Semantic click | `elementRef` click after a current window observation | Documented; blocked |
| CUA MCP pointer | `click`, `double_click`, `right_click`, `scroll`, `drag`, `move_cursor` | Prior driver contract; filtered out of current exposure |
| Peekaboo window-scoped limits | Window path refuses `mouse_move`, `left_click_drag`, mouse down/up, and `hold_key`. Screen-coordinate path keeps them. | Source-inspected prior |
| Browser pointer | Managed `browser` click/drag/select | Documented; denied |
| Agent-independent | Same node or MCP server can later be assigned to Molty or Clawrence | Configured pattern previously used, then CUA names withdrawn from Molty `alsoAllow` |
| Dynamic activation | Possible later by adding names to `alsoAllow`. Not available on demand today. | Configured absence |

Authorization: native mouse needs Accessibility, Event Posting for Peekaboo, Computer Control, pairing, tool exposure, and currently a vision model. Direct CUA click needs Accessibility and an explicit MCP allow. After native authorization, docs say `computer.act` stays available with no per-action confirmation.

Runtime-verified: no agent mouse action has been executed on this Mac.

### Keyboard control

| Item | Finding | Label |
| --- | --- | --- |
| Native keyboard | `type`, `key`, `hold_key` | Documented; blocked |
| CUA keyboard | `type_text`, `press_key`, `hotkey`. CUA cannot hold keys. | Prior driver contract; filtered out |
| Semantic field write | `set_value` | Documented; blocked |
| Menus and dialogs | `invoke_menu`; dialogs otherwise need observation plus click or key | Source-inspected prior |
| Shortcuts | Native `key` combos such as `cmd+shift+t` | Documented; untested |
| Drag and drop | Native `left_click_drag`; CUA `drag` | Documented / prior contract; untested |
| Clipboard | No agent clipboard tool. `cmd+c` / `cmd+v` would require keyboard input. | Source-inspected prior |

Runtime-verified: no agent keyboard action has been executed.

### Cooperating loop

Documented native loop: observe, act, reobserve. One `computer` action per call. Coordinates require the current `frameId`. After input, the tool returns a new observation or reports that the screen is unchanged. Screenshots go to the model and are not posted to chat. Source: `computer-tool.ts` marks computer screenshots `media: { outbound: false }`.

CUA `run_steps` can batch up to 64 labeled steps and reobserve with screenshots off by default. Native OpenClaw CUA `run_steps` is narrower and still needs current `elementRef` values. Peekaboo does not advertise `run_steps`.

A complete workflow therefore needs:

1. Identify the app and window.
2. Read semantic controls if they exist.
3. Use a screenshot only when labels are missing or a semantic action fails.
4. Act by `elementRef`, `set_value`, or menu path when possible.
5. Fall back to coordinates, drag, or shortcuts.
6. Reobserve and compare expected state.
7. Stop and ask the human on mismatch.

That loop is implemented in product surfaces. It is not end-to-end verified here.

## 2. Screen perception architecture

These layers must stay distinct.

| Layer | What it provides | Cheap for a text model? | Current OpenClaw path |
| --- | --- | --- | --- |
| Raw screenshot | Pixels of a screen or window | No. Needs vision or a specialist. | Native `screenshot`; CUA default `get_window_state`; browser screenshot |
| Accessibility / semantic tree | Roles, labels, values, bounds, sometimes `elementRef` | Yes, if the tree is returned as text | Peekaboo AX; CUA window tree |
| OCR | Text that exists only as pixels | Only after a vision or OCR pass | No dedicated desktop OCR tool found |
| Visual grounding | Map a described control to coordinates | No | Native computer use with a vision model |
| App and window state | Which apps and windows exist, titles, focus | Yes | `list_apps`, `list_windows`, `get_window_state` |
| Post-action change | Whether the intended control, value, or window changed | Yes if the tree or `verify_state` is enough | Follow-up observation; CUA `verify_state` / `expect` |

### Can a text-only primary model use semantic perception?

In principle, yes. A labeled AppKit or standard macOS window can often be operated from roles and labels: “Confirm receipt”, “Observer note”, “Clicks: 0”. That is the ProbeWindows fixture.

On current OpenClaw evidence, that architecture is only partly available:

- Direct CUA MCP can return labeled state as text. Prior driver contract: `include_screenshot: false`. This was not runtime-executed.
- Native `computer` is withheld from the current text-only model, so the text model cannot use native AX through that tool.
- Peekaboo can read an accessibility tree, but actionable Peekaboo `elementRef` values require `get_window_state`, and Peekaboo always attaches the window image.
- Custom-drawn controls, canvas UI, and unlabeled icons will not yield usable AX labels. Those cases still need vision, a human, or an application-specific integration.
- Current A-chat and recovered prompts do not include any desktop perception tool.

So the desired policy is sound: keep `qwen3:4b-instruct` as the conversational and tool-calling model, use semantic reads for ordinary labeled operations, and request visual interpretation only when semantic information is insufficient. OpenClaw does not currently implement that policy automatically.

### Can visual interpretation be delegated?

Partly, and not through `imageModel` alone.

Documented and source-inspected:

- `view_image` can send a file to a configured vision model when the session model cannot accept images. `image-tool.ts` uses `imageModel` on that path.
- Inbound attachments can be described before the reply model sees them. `docs/nodes/media-understanding.md`.
- Native `computer` still requires the *session* model to accept images. `imageModel` does not lift that gate.
- MCP screenshot results are image content blocks. No inspected path auto-describes them with `imageModel`.
- A specialist agent could later inspect an image if session tools and a vision model were allowed. Current `minimal` profile excludes `sessions_spawn` and `sessions_send`. Clawrence `allowAgents` is empty. A vision specialist is not configured.
- Sub-agent docs allow a cheaper or different sub-agent model. That is a later configuration, not a current capability.

Hardware implication: `qwen3-vl:2b` loaded at 3.4 GB in Phase 0B.6 and still failed structured observation. Loading it beside `qwen3:4b-instruct` was not attempted. `OLLAMA_NUM_PARALLEL` is 1, so a vision call would occupy the only runner and delay the conversational model.

Do not treat `imageModel` as a complete hybrid computer-use design.

## 3. General-purpose software operation

The operator must handle unfamiliar graphical software, including applications with no API.

| Application class | Likely perception | Likely action | Current support | Remaining gap |
| --- | --- | --- | --- | --- |
| Accessible labeled controls | AX / CUA tree | `elementRef`, `set_value`, `invoke_menu` | Provider-supported; agent use blocked | Need a text-safe observation path and later input grants |
| Custom or inaccessible graphics | Screenshot, OCR, grounding | Coordinate click, drag | Native computer use; vision model required | Current 2B vision model failed; unlabeled UI untested |
| Menus, dialogs, shortcuts | Menu tree, dialog labels, focused window | `invoke_menu`, `key`, `type` | Documented actions; untested | Unexpected dialogs have no native recovery planner |
| Drag and drop | Start and end targets or coordinates | `left_click_drag` or CUA `drag` | Documented; Peekaboo window path refuses some drag primitives | Untested |
| Multiple windows | `list_windows`, titles, `bring_to_front` | Focus, then act | Documented; ProbeWindows already has two windows | Agent multi-window operation untested |
| No API or integration | Desktop loop above, or later browser DOM if the app is web | Combined observe/act/verify | Browser plugin exists and is denied; native computer denied | First tests must use disposable apps, not personal software |
| Browser software | DOM snapshot, page text, screenshot | Browser click/type, or desktop fallback | Phase 0B.7 managed-browser CLI control worked; 3B agent turn failed | Local-model browser operation remains unproven |
| Files and documents | Filesystem MCP and workspace tools | Read, later write if authorized | Files MCP read-only is configured and was used in earlier authorized tests | Desktop save dialogs can bypass workspace-only file policy |

A complete software-operation workflow is already the documented computer-use loop. Reliability depends on:

- stable labels rather than stored coordinates
- rediscovery of windows and controls on every run
- mismatch stops
- human supervision while permissions remain broad
- a model that can follow the loop without inventing UI state

Current `qwen3:4b-instruct` has completed ordinary conversation and earlier bounded tool use. It has not operated a GUI.

## 4. Human-guided software teaching

Saving conversation history is not learning a reusable skill. A reusable skill is an inspectable procedure that a later session can load and follow on a new input.

### Four learning methods

| Method | Native functionality | Partial support | Possible extension | Missing |
| --- | --- | --- | --- | --- |
| Natural-language procedural instruction | Human writes `SKILL.md`; agent can `skill_workshop` create/patch; `/learn`; Control UI Learn from history | Workshop mode `auto` can save after hard work or a 10-iteration review | Teach in ordinary conversation, then inspect files | Whether `qwen3:4b-instruct` actually persists a GUI procedure from ordinary teaching is untested. Condition A-teach is reserved for that, after A-chat and A-files |
| Interactive questions and corrections | Agent can ask in plain text; Workshop can patch a skill that misled it; human can restore versions | WhatsApp has no `ask_user`. Control UI can use `ask_user`, but `minimal` excludes it. Corrections today are textual. | Keep a human in the loop; later enable `ask_user` on Control UI | No structured pause-and-correct GUI teaching flow |
| Human demonstration with real mouse and keyboard | None found | CUA recording records *agent* action-tool turns if CUA recording is later enabled. Peekaboo advertises `recording: false`. Session trajectory export is a debug bundle. Logbook samples screenshots, not HID events. | A later recorder could capture HID, AX, window identity, and before/after state | Human demonstration capture, association with intent, and compilation into a skill |
| Learning from agent execution traces | Trajectory export; CUA replay of recorded agent arguments | Agent could be asked to write a skill from a successful transcript | Supervised extraction of labels and stop conditions into Workshop | Automatic, validated conversion of a desktop trace into a reusable skill. Replay is not a semantic planner and goes stale when layout or tokens change |

### Can OpenClaw observe a human operating software?

Not on inspected evidence.

A screenshot or screen recording is not demonstration learning. Demonstration learning would need, at minimum:

- the human’s pointer and keyboard events
- the target application and window
- the semantic control or coordinates acted on
- the before and after application state
- the human’s intent, usually from speech or text
- a compiled procedure that survives a new window position and a new input value

Prior demonstration-learning survey: CUA recording, when available, records the recording owner’s agent actions. Driver docs say a recording keeps only its owner’s actions. Human GUI demonstration capture is not described. Peekaboo recording is false. Logbook is a work journal. Session history is a transcript.

This inspection rechecked Skill Workshop, self-learning, computer-use, and Logbook docs. No human-demonstration compiler was found.

### Can experience become a Workshop procedure, and can it generalize?

Workshop can store Markdown procedures. Molty already has `invoice-processing`. A GUI skill could later store app name, window title, control role and label, field mappings, verification text, and mismatch stops. It must not store expired `elementRef` values or fixed coordinates as the primary procedure.

Generalization to different inputs, window positions, application states, and unexpected dialogs is untested. It would require rediscovery on every run and a stop when the expected control is missing. Conversation history alone cannot provide that.

## 5. Supervised-to-independent lifecycle

| Stage | Current OpenClaw support | Label |
| --- | --- | --- |
| 1. Human introduces an unfamiliar software task | Control UI and WhatsApp can carry the request. WhatsApp currently reaches only Molty. | Runtime-verified channels; desktop task unissued |
| 2. Agent observes the application | Native and CUA observation exist in product. Currently blocked by policy, model gate, disconnected node, and ungranted permissions. | Blocked |
| 3. Human teaches or demonstrates | Teaching by instruction is supported. Demonstration is unsupported. | Documented / unsupported |
| 4. Agent performs the task under supervision | Possible later with computer or CUA input tools and a present human. Not currently exposed. | Blocked |
| 5. Human corrects mistakes | Ordinary follow-up messages; default queue mode `steer`; `/stop` abort. Workshop patch after a correction. | Documented; live GUI correction untested |
| 6. Agent persists the improved procedure | Skill Workshop, memory files, `/learn`. Default `auto` writes without a separate approval. | Configured; GUI persistence untested |
| 7. Agent repeats with different input | Fresh session can load workshop skills. Invoice skill reuse happened in earlier work. GUI repeat untested. | Partial prior evidence; GUI untested |
| 8. Agent operates independently within authorized boundaries | After native authorization, computer actions do not ask one by one. Current policy still denies desktop tools. Workspace-only files do not sandbox the desktop. | Documented risk; blocked |
| 9. Agent requests clarification or assistance | Plain-text questions work. WhatsApp cannot wait inside `ask_user`. Computer use has no per-click confirmation. | Documented |

OpenClaw can already support stages 1, 5, 6, and 9 in text form. Stages 2, 4, 7, and 8 for graphical software remain blocked or untested. Stage 3 is instruction-only. Demonstration learning is missing.

## 6. Multi-agent capability architecture

Screen, mouse, keyboard, filesystem, web, and skills are Gateway or MCP infrastructure. They are not Molty-owned or Clawrence-owned.

| Concern | Current OpenClaw mechanism | Current explore state | Label |
| --- | --- | --- | --- |
| Per-agent authorization | Profile, `alsoAllow`, `deny`, MCP `toolFilter` | Molty has files MCP; Clawrence denies CUA; neither currently has CUA `alsoAllow` | Configured; runtime-verified |
| Shared capability discovery | One `mcp.servers` registry; later Tool Search directory | Files and CUA registered; Tool Search off | Configured |
| Exclusive desktop ownership | Native `COMPUTER_HOST_BUSY` | Applies only to native computer use; currently unused | Source-inspected |
| Direct MCP concurrency | No inspected native host lock | Two agents with CUA input tools could contend | Prior source finding; untested |
| Skill sharing | Workshop skills are per agent. Managed/library share is operator-mediated. | Invoice skill is Molty-only | Runtime-verified |
| Specialist delegation | `sessions_spawn`, sub-agents, optional cheaper model | Session tools excluded by `minimal`; Clawrence allowlist empty | Configured; documented |
| Human selection through messaging | Bindings map a conversation to one agent. Separate accounts or bindings can address another agent. | WhatsApp bound to Molty only. Prefix `🦞 Molty: `. | Configured; runtime-verified |
| Progress, clarification, correction, interruption, completion | Typing, final replies, plain-text questions, `steer`, `/stop`. `message` denied. Block streaming default off. WhatsApp `ask_user` unsupported. | Ready for ordinary Molty replies. Mid-turn progress and structured questions are limited. | Documented; live WhatsApp conversation tests reserved and not issued this turn |

WhatsApp should remain a natural human-agent channel: short turns, questions, corrections, `/stop`, and completion. It is currently used as a Molty-only conversation path. Clawrence is not addressable there. Unsolicited outbound remains denied, matching `USER.md`.

Two agents must not share this Mac’s interactive desktop without an ownership rule. Native computer use serializes the host. Direct CUA MCP does not.

## 7. Hardware and context efficiency

Preserve 16 GB. Current evidence already shows the cost of capability availability.

| Cost | Current evidence | Implication for software operation |
| --- | --- | --- |
| Tool-schema injection | A-chat turn 1 injected 20 tools, including files schemas. Actual input 8791. Estimate 13926. `schemaChars` 10107. | Adding computer, CUA, `view_image`, or browser schemas to every greeting would worsen the same pressure. Condition A/B must finish before that expansion. |
| Repeated screenshots and vision | Peekaboo requires an image on actionable window observation. Native follow-up often recaptures. `qwen3-vl:2b` spent about a minute per screenshot and failed. | Prefer semantic text reads. Capture only on demand. Do not keep a vision model loaded beside the 4B conversational model without a later memory measurement. |
| Model loading and switching | Keep-alive 5 minutes. A-chat turn 1 cold-loaded. At 20:30 the model is unloaded again. `OLLAMA_NUM_PARALLEL=1`. | A later vision specialist would add load/unload cost and block the conversational runner. |
| Rediscovery of procedures | Skills can name labels and steps. Live refs cannot be stored. | Persist semantic procedures. Rediscover windows each run. |
| Conversational context | Isolated A-chat runtime context was 4,232 characters against 2,037 on recovered WhatsApp. Estimate remains conservative. | Keep software-operation transcripts from mixing with recovered history. Compact only when measured. |
| Background competition | A-chat flush lasted 1.8 s and made no file change. Recovered baseline later ran a skill review. Parallelism is 1. | A flush or review during a GUI loop would stall perception and action. |

Token reduction is not the goal. The goal is a greeting that stays cheap, a files request that can discover or receive only the needed tools, and a desktop task that observes semantically before spending a screenshot or a second model.

Tool Search is the current OpenClaw mechanism for deferred discovery. It remains unmeasured here because Condition B is unapproved.

## 8. Consolidated capability matrix

| Area | Capability | Evidence | Current state |
| --- | --- | --- | --- |
| Perception | Native screenshot | Documented; source-inspected | Blocked: node disconnected, permissions off, `computer` denied, text-only model |
| Perception | Semantic AX / window tree | Documented; prior driver contract | Untested live; CUA read tools not currently allowed to Molty |
| Perception | OCR | No desktop OCR tool found; prior VL thinking sometimes read labels | Unsupported as a first-party operator tool; VL failed as an answerer |
| Perception | Visual grounding | Documented native computer use | Untested; blocked by model gate and permissions |
| Perception | App/window enumeration | Documented; CUA tools filtered in config | Configured registration only; not exposed to the current A-chat prompt |
| Perception | Post-action change detection | Documented observe-act-observe | Untested |
| Perception | `imageModel` / `view_image` delegation | Documented; source-inspected | Unset / excluded. Does not enable native `computer` |
| Perception | Browser page text and snapshots | Documented; plugin loaded | Denied |
| Perception | Filesystem probe reads | Configured; earlier authorized agent use recorded | Available to Molty; not part of A-chat turn 1 |
| Mouse | Native click, drag, scroll | Documented; source-inspected | Blocked; never end-to-end verified |
| Mouse | Semantic `elementRef` click | Documented | Blocked |
| Mouse | CUA MCP click/drag | Prior driver contract | Filtered out |
| Keyboard | Type, key, hold, shortcuts | Documented; CUA has no hold | Blocked |
| Keyboard | `set_value`, menus | Documented | Blocked |
| Teaching | Natural-language Workshop skills | Documented; invoice skill exists | Conversational GUI teaching untested; A-teach reserved |
| Teaching | Interactive correction | Documented textual correction and Workshop patch | GUI correction untested |
| Teaching | Human demonstration | Surveyed absence | Unsupported |
| Teaching | Agent-trace learning | Trajectory and CUA recording exist as logs | Not a skill compiler; untested |
| Procedural memory | Workshop Markdown, versions, per-agent isolation | Documented; runtime-verified invoice skill | GUI skill absent |
| Procedural memory | Cross-agent share | Documented operator share | Not done |
| Independent execution | Repeat a saved procedure in a new session | Documented; invoice reuse prior | GUI repeat untested |
| Independent execution | Operate within authorization | Policy, pairing, TCC, workspace-only files | Desktop currently denied; files remain workspace-only plus read-only probe |
| Multi-agent | Shared MCP and per-agent allow/deny | Configured; runtime-verified | CUA registered, not currently assigned |
| Multi-agent | Desktop lock | Source-inspected native lock | Direct MCP lock absent |
| Multi-agent | WhatsApp human channel | Runtime-verified Molty binding | Clawrence unreachable on WhatsApp |
| Multi-agent | Specialist vision or research delegation | Documented sub-agents | Excluded by current profile |
| Human communication | Control UI isolated sessions | Runtime-verified A-chat turn 1 | Turn 2 not yet sent |
| Human communication | WhatsApp questions, `/stop`, completion | Documented | Live software-operation supervision untested |
| Efficiency | Direct 20-tool injection | Runtime-verified A-chat turn 1 | Usable conversation; expensive first turn |
| Efficiency | Tool Search deferral | Documented | Unapproved; unmeasured |
| Efficiency | Semantic-first desktop observation | Prior CUA contract | Untested |
| Efficiency | Background flush/review vs interactive work | Runtime-verified A-chat flush; recovered review | Can occupy the only Ollama runner |

End-to-end verified on this Mac, relevant to this objective:

- Isolated Control UI conversation, A-chat turn 1.
- Recovered WhatsApp conversation baseline.
- Earlier authorized filesystem probe reads and invoice-skill persistence, recorded in prior notes.

Not end-to-end verified:

- Any agent screenshot, AX read, click, type, menu, drag, or multi-window GUI task.
- Any human demonstration capture.
- Any GUI skill save, correction, or independent repeat.
- Any two-agent desktop coordination.
- Condition B Tool Search.

## Smallest meaningful software-operation experiment

Do not start this experiment until Condition A is complete. Do not apply it now.

After the context investigation, the smallest meaningful next experiment is **supervised semantic observation of one disposable application**, not a click test and not a teaching test.

Proposed later experiment, requiring separate approval:

1. Keep `qwen3:4b-instruct`, 16384 context, Tool Search as left by the completed A/B comparison, and the current deny list for `computer`, `browser`, and exec.
2. Relaunch the already-installed OpenClaw.app attach-only only if a native path is chosen. Direct CUA MCP does not need the node.
3. Start the existing disposable `ProbeWindows` fixture. Keep personal applications closed.
4. Grant only the permission required for a screenshot-free labeled read, after checking which TCC identity macOS attributes. Do not grant Event Posting for this first observation.
5. Expose only `cua-driver__list_apps`, `cua-driver__list_windows`, and `cua-driver__get_window_state` to Molty. Require `include_screenshot: false`.
6. Human sends one Control UI observation request in a fresh session. The agent must report ProbeWindows labels from tool results, not from a guess.
7. Record injected schemas, actual tokens, latency, whether a screenshot was returned, and whether the text-only model used the tree.

Why this is the smallest useful step:

- It tests the first software-operator requirement: perceive an unfamiliar graphical application.
- It uses an existing disposable fixture with known ground truth.
- It can keep the current text model if CUA returns text.
- It measures the context and hardware cost of adding three desktop schemas.
- It does not yet risk mouse or keyboard side effects.

It is still blocked today: Accessibility is ungranted, CUA tools are not in Molty `alsoAllow`, ProbeWindows is not running, and Condition A is unfinished.

A click, type, demonstration, or independent-repeat test is larger and should wait until observation works.

## Unresolved questions

- Whether live CUA `get_window_state` with screenshots off returns usable labels to `qwen3:4b-instruct`.
- Whether a returned CUA screenshot would be omitted, fail, or silently dropped for the text-only model.
- Which TCC identity a Gateway-launched `cua-driver --direct` actually uses on first Accessibility use.
- Whether `qwen3:4b-instruct` can complete a labeled ProbeWindows click-and-verify loop without vision.
- Whether ordinary conversational teaching will persist a GUI procedure without naming `skill_workshop`.
- Whether a later Workshop skill reduces rediscovery on a moved window or a changed field value.
- Whether Tool Search can keep desktop schemas available without injecting them into greetings.
- Whether a local vision model other than the failed `qwen3-vl:2b` can ground unlabeled controls on this 16 GB host. No new model was downloaded.
- When and why OpenClaw.app disconnected after the earlier paired session. This inspection did not relaunch it.
- A-chat turn 2 warm-prefill and context growth remain unmeasured.

## What stayed unchanged

- No config edit, Tool Search enablement, context increase, permission grant, CUA `alsoAllow` restore, model download, or app relaunch.
- Recovered Molty history, Clawrence, WhatsApp pairing, invoice skill, and snapshot hashes remain as recorded above.
- No assignment was issued. Condition A is accepted as recorded. A-files failed. A-teach isolation failed. A-recall failed. Condition A findings are consolidated in `docs/research/openclaw-condition-a-consolidated-report.md`. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`. The Condition B script stays identical and unapproved.
