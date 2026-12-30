# OpenClaw executable procedures and demonstration-based learning

**Status:** Recorded 2026-12-27 America/New_York. This is OpenClaw research only. It does not implement LocalPilot. No configuration, Tool Search, CUA exposure, permission, model, routing, or session change was applied. No assignment was issued. No recording was started. The software-learning evaluation below is prepared and unexecuted.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Installed CUA Driver `0.37.0` at `/Applications/OpenClaw.app/Contents/Resources/cua-driver`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition A:** A-chat is complete and recorded in `docs/research/openclaw-condition-a-chat-six-turn-report.md`. A-files failed and is recorded in `docs/research/openclaw-condition-a-files.md`. The completed A-chat session remains `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`. Condition B remains unapproved.  
**Prior records reused:** `docs/research/openclaw-capability-composition-investigation.md`, `docs/research/openclaw-general-software-operator-architecture.md`, `docs/research/demonstration-learning-survey.md`, and `docs/research/openclaw-direct-cua-mcp-investigation.md`. Provider inventory is not repeated.  
**Perception follow-up:** `docs/research/openclaw-cua-perception-and-screen-to-action.md`.

The research question is whether OpenClaw can become a teachable software operator: a system that stores reusable executable procedures, runs them with variable inputs, verifies outcomes, recovers from unexpected state, and later generalizes from demonstration. Desktop automation alone is not the objective.

## Evidence labels

- **Runtime-verified:** a command, transcript, Gateway record, or local process check executed on this Mac.
- **Driver-described:** live `cua-driver describe`, `list-tools`, or embedded driver documentation extracted from the installed binary. This proves advertised shape, not application behavior.
- **Source-inspected:** research clone or installed runtime source.
- **Documented:** installed OpenClaw docs.
- **Missing:** inspected surfaces do not provide the capability.
- **Unverified behavior:** a schema or document exists, but no desktop action, recording, or skill compilation was executed.

## Current preserved state

Runtime-verified at 20:38–20:40 EST:

- A-chat still has 2 messages. The user text is `Hey. How's it going?`. The assistant reply is the recorded greeting.
- Config checksum matches. `tools.toolSearch` remains false. `imageModel` is unset. Primary model remains `ollama/qwen3:4b-instruct`.
- Molty `alsoAllow` still has no `cua-driver__*` tools. Direct CUA MCP remains registered `--direct` with `toolFilter.include` limited to `list_apps`, `list_windows`, and `get_window_state`.
- Native node `MacBook Pro (4)` remains paired and disconnected. OpenClaw.app is not running. `ProbeWindows`, TextEdit, Chess, and CUA Driver processes are absent.
- `ollama ps` is empty.
- Workshop skill hashes, `MEMORY.md`, `USER.md`, and the Condition A snapshot files still match.
- Invoice-processing remains the only live workshop skill. Its body is Markdown instructions, not an executable sequence.
- `cua-perception` is not installed. `cua-driver extension list` reported `not installed`.
- `cua-driver recording` reported that the CUA Driver daemon is not running. Recording was not started.
- `~/.cua-driver` timestamps remain 18:23–18:54. Describe and list commands spawned short-lived `cua-driver` processes that exited. No daemon remained.

Chess.app, Preview.app, Notes.app, and TextEdit.app are present on disk. None was launched.

## 1. Direct CUA MCP `run_steps` as a reusable execution mechanism

Native OpenClaw `computer.run_steps` remains a smaller wrapper: `windowRef`, `observationId`, and steps that are only `{click: elementRef}` or `{type, elementRef}`. That wrapper is source-inspected and documented. It is not the mechanism under study here.

Direct CUA MCP `run_steps` is driver-described from `cua-driver describe run_steps`. Behavior against ProbeWindows or TextEdit is unverified.

### Exact supported schema

Required: `steps`, 1–64 items.

Batch defaults:

| Field | Role |
| --- | --- |
| `app` | Default app name or bundle id |
| `window` | Default window title substring |
| `pid` / `window_id` | Default exact window |
| `delay_ms` | Pause between steps, 0–2000 |
| `delivery_mode` | `background` or `foreground` |
| `foreground_fallback` | Retry a background-refused step once in the foreground |
| `observe` | Optional end-of-batch `get_window_state` arguments |
| `session` | Public lifecycle label |

Each step may be `{tool, args}` or `{<tool>: args}`. Allowed tools: `click`, `double_click`, `right_click`, `set_value`, `type_text`, `press_key`, `hotkey`, `scroll`, `drag`, `move_cursor`.

A step may add `wait_for`, `expect` of up to 4 checks, and `timeout_ms` up to 10000. A step may also be only a check. `wait_for` default timeout is 5 s. `expect` default timeout is 2 s. Whole batch limit is 60 s. All steps are validated before the first one runs.

Reads are not interleaved. A mid-batch `get_window_state` is skipped. A final read is the `observe`. A final `zoom` runs after it.

`launch_app`, `bring_to_front`, `invoke_menu`, `verify_state`, `run_script`, and recording tools are not `run_steps` step tools.

### Capability questions

| Question | Advertised answer | Evidence | Current runtime |
| --- | --- | --- | --- |
| Discover controls dynamically by role and label | Yes. A step may name `role`, `name`, `nth`, `app`, and `window` instead of a token. Exact label match wins over substring. Several matches fail with candidates. Named lookup waits up to 3 s for the control. | Driver-described | Unverified. Input tools filtered and not allowed. |
| Accept variable inputs | Yes at the JSON argument level. `set_value.value`, `type_text` text, labels, and app/window names are ordinary arguments. The driver has no `$variable` language. Parameterization is caller-side. | Driver-described | Unverified |
| Open applications | `run_steps` cannot launch. `launch_app` is a separate tool and returns pid and windows. | Driver-described | Unverified. `launch_app` is not currently allowed. |
| Switch between applications | Later steps inherit the batch window. A step may name another `app` or `window`. `bring_to_front` is a separate persistent activation tool. Background delivery is the default. | Driver-described | Unverified |
| Mouse operations | Click, double-click, right-click, drag, move-cursor, and scroll are step tools. Pixel `x,y` is the documented path for canvas and custom-drawn surfaces missing from the AX tree. | Driver-described | Unverified |
| Keyboard operations | `type_text`, `press_key`, and `hotkey` are step tools. `type_text` inserts through AX when possible and does not press Return or Escape. | Driver-described | Unverified |
| Wait for application state | `wait_for` polls before the action. Named lookup also waits for the control. `delay_ms` is only a pause. | Driver-described | Unverified |
| Verify intermediate and final outcomes | `expect` checks after each step. Optional `observe` reads the last window after the last executed step. A separate `verify_state` tool evaluates 1–8 predicates with `satisfied` / `unsatisfied` / `unknown`; unknown never implies success. | Driver-described | Unverified |
| Stop safely when an expected condition fails | Execution stops at the first failing step. The report names the failed step, phase (`wait_for`, `find`, `action`, `expect`), and reason. Already executed steps are not undone. A malformed later step changes nothing. | Driver-described | Unverified |
| Resume after human correction | No resume-from-step API. After a stop, the caller must reobserve and issue a new batch. Native computer docs say interrupted actions are not replayed and the agent reobserves after Take Control. Direct MCP currently bypasses that host lock. | Driver-described; documented; prior composition finding | Unverified |

A stale element token is retried once against the same role and label if exactly one match exists. That is a narrow recovery, not generalization.

### Storage, parameterization, reuse, and skill invocation

The driver executes one batch. It does not store named workflows, templates, or parameterized procedures. Driver-described.

A sequence can be stored only outside the driver, as JSON or other text. OpenClaw skills can hold that text as a companion file. Invocation still requires a later tool call. Current Molty policy does not expose `cua-driver__run_steps`.

`run_script` is a richer public CUA tool: JavaScript with loops, branches, reads, and checks, 30 s default / 120 s max, 100 default / 500 max driver calls. Driver-described. It is still one LLM-invoked tool call unless a later orchestrator stores and submits the script. It remains filtered and should stay filtered without separate approval.

### Executable workflows versus Markdown instructions

An executable workflow is a structured artifact the runtime can submit without asking the model to rediscover each click. Direct CUA `run_steps` is that execution primitive. It is not currently reachable from Molty, and no stored ProbeWindows or TextEdit sequence exists.

A Markdown skill is interpreted again by the model on every run. The live invoice-processing skill is this class: human-readable rules, variable invoice fields, and no stored action sequence. Runtime-verified file contents.

Skill Workshop can persist Markdown and companion files. Persistence of text is not execution of that text.

## 2. Recording and replay

No recording was started. On-disk turn folders from an actual run remain unverified.

### What recording captures

Native OpenClaw docs list CUA recording actions and state that recording is unavailable through MCP, where computer control ends with the agent run. Documented.

Native CUA source `extensions/cua-computer/src/recording-actions.ts` writes into an OpenClaw resource directory and returns an opaque `resourceHandle`. Replay requires that handle, optional `delayMs` 0–10000, optional `stopOnError`, and projects `turn`, `tool`, `ok`, and `parseError`. Source-inspected. Maximum 200 turns.

Installed driver `start_recording` describe and embedded `RECORDING.md`:

| Item | Advertised capture | Evidence |
| --- | --- | --- |
| Human actions | Recording keeps owner session action-tool calls. CLI `cua-driver recording start` records every session's driver actions. Human GUI demonstration capture is not described. | Driver-described |
| Agent actions | Yes. Each recorded action-tool invocation writes `turn-NNNNN/`. | Driver-described |
| Mouse clicks | `action.json` plus `click.png` for click-family actions. `start_recording` describe names `click` and `right_click`. `RECORDING.md` also names `double_click`. | Driver-described; describe/docs discrepancy on `double_click` |
| Mouse movement | `move_cursor` is absent from the `start_recording` recorded-tool list. Capture of hover-only motion is unverified. | Driver-described list; remainder unverified |
| Scrolling and dragging | `scroll` is in the `start_recording` recorded-tool list. `drag` is absent from that list. `RECORDING.md` says each action writes a turn folder. Drag capture is unresolved without a recording. | Driver-described discrepancy |
| Keyboard and shortcuts | `type_text`, `press_key`, and `hotkey` are in the `start_recording` recorded-tool list. | Driver-described |
| Application and window identity | `action.json` includes pid. Before/after images are target-window captures. Window id is not a named `action.json` field in the extracted docs and may appear only inside recorded arguments. | Driver-described |
| Accessibility labels and roles | `before_state.json` / `after_state.json` carry `tree_markdown` and `element_count`. `include_accessibility_tree: false` omits state. Walks are bounded; partial trees are marked in `evidence.json`. | Driver-described |
| Before-and-after state | Yes, as the JSON trees above, plus `app_state.json` alias of after-state. | Driver-described |
| Screenshots | `before.png`, `after.png`, `screenshot.png` alias, optional `click.png`, optional `recording.mp4`. Video is off by default. | Driver-described |
| Timing | `action.json` ISO-8601 timestamp. Replay `delay_ms` default 500 on the public driver schema, 0–10000. Turn order is the only dependency record. | Driver-described |
| Action dependencies | Turn numbering and recorded arguments. No separate dependency graph. Read-only snapshots are not recorded. | Driver-described |

`session.json`, `cursor.jsonl`, and `privacy_suppressed` appear as binary strings. Their presence in an actual recording remains unverified.

Peekaboo recording remains advertised false from the prior survey. Rechecked only as a preserved prior finding; Peekaboo was not relaunched.

### Structured access, selective replay, generalization

Driver trajectories are structured on disk: `turn-NNNNN/action.json`, state JSON, PNG, and evidence JSON. Driver-described. OpenClaw keeps those files on the computer host and returns an opaque handle. Documented. The model does not receive the full trajectory as ordinary skill text.

Public `replay_trajectory` takes `dir`, `delay_ms`, and `stop_on_error`. It re-invokes every recorded tool call in lexical order. There is no start-turn, end-turn, or skip-turn parameter. Selective replay of a subset is missing from the advertised schema. Native OpenClaw replay is likewise whole-trajectory plus delay and stop-on-error. Source-inspected and driver-described.

Replay is a new action sequence, not a semantic planner. Element-token actions fail because tokens are per-snapshot. Pixel clicks and keyboard tools are advertised to replay more cleanly, but recorded PIDs, window IDs, geometry, layout, and focus can still be stale. Driver-described. Runtime replay is unverified.

Generalization to different inputs is missing. A recorded click on `Confirm receipt` remains that recorded target. Changing the observer note, the invoice total, or the window position requires a new semantic procedure, not a raw trajectory.

OpenClaw `/export-trajectory` remains a session flight recorder for prompts and tool calls. Documented. It is not a GUI demonstration compiler.

Human demonstration to learned skill remains missing. Prior survey finding stands.

## 3. Bridge between learned skills and executable sequences

### What skills can already contain

Documented and source-inspected:

- `SKILL.md` is Markdown with frontmatter.
- Companion files may live under `assets/`, `examples/`, `references/`, `scripts/`, or `templates/`, up to 256 KiB each.
- `skills_read({ name, relativePath })` can load a companion UTF-8 file.
- Skill Workshop `write_file` can write those companion files.
- Learn-contribution instructions tell the reviewer to put reusable scripts under `scripts/` and reference them from the step that runs them.
- `{baseDir}` may point at a skill-local script path.
- `command-dispatch: tool` can make a slash command call one registered tool with raw command text.

The live invoice-processing skill has only `SKILL.md`. Runtime-verified.

### What a skill cannot currently do

- Submit a stored `run_steps` JSON as a first-class executable workflow.
- Parameterize a stored sequence without the model rewriting arguments.
- Run a companion script through `exec`. Molty denies shell and elevated tools. Runtime-verified policy.
- Call CUA input tools. Those tools are filtered and absent from `alsoAllow`.
- Compile a recording into a skill.
- Enforce exception handling or human escalation outside model interpretation, except for existing `/stop`, approval, and native Take Control paths.

`command-dispatch: tool` is not a parameterized CUA runner. It forwards `{ command, commandName, skillName }`. Mapping that raw string onto `run_steps.steps` would require additional orchestration or a dedicated tool. Unverified even as a later experiment, because CUA input tools are not exposed.

### Separation a teachable operator needs

| Concern | Already supported | Requires additional orchestration |
| --- | --- | --- |
| Human-readable instructions | `SKILL.md` Markdown | Skill diet already prefers short `SKILL.md` plus `references/` |
| Variable task inputs | Chat text and skill prose | A stored parameter contract the executor fills without rediscovery |
| Executable action sequences | Direct CUA `run_steps` and `run_script` exist as driver tools | Persist the sequence, allow the execution tool, and invoke it from the skill without rewriting the batch each turn |
| State verification | CUA `expect`, `observe`, and `verify_state` | Bind checks to the learned procedure and fail closed on `unknown` |
| Exception handling | Batch stops on first failure; per-step error report | Resume policy, dialog handling, and unexpected-window branches |
| Human escalation | Chat, `/stop`, approvals, native Take Control | Pause the procedure, keep desktop ownership, and resume from a fresh observation after correction |

The practical bridge that already exists is weak but real: a skill can store a JSON template in `templates/`, the model can `skills_read` it, fill inputs, and call `run_steps` if that tool is later allowed. That still leaves the model in the loop for every invocation. It is reusable batched execution, not autonomous procedure dispatch.

A stronger later design, still unimplemented, would keep Markdown for teaching and review, store the executable sequence separately, and let a host-side executor run the sequence under the same permission checks.

## 4. Visual perception independently

Screen capture and visual understanding are different capabilities. A screenshot is pixels. Understanding is structured information a text-only model can use.

### Structured screen information available now

| Source | What it can provide | Current state |
| --- | --- | --- |
| CUA `get_window_state` with `include_screenshot: false` | Accessibility tree as Markdown or structured `elements` with role, label, value, actions, frame, parent, depth. `query` and `since` narrow or diff the tree. | Driver-described. Tool is registered on CUA MCP but absent from Molty `alsoAllow`. Live ProbeWindows read unverified. |
| CUA `list_apps` / `list_windows` / `get_accessibility_tree` | App and window identity, bounds, z-order, pid. `get_accessibility_tree` is a desktop discovery read, not a control tree. | Driver-described. Only list_apps/list_windows currently registered; still not allowed to Molty. |
| CUA `verify_state` | Deterministic predicates over one window. Screenshot, if requested, is uninterpreted evidence for a multimodal caller. | Driver-described. Not allowed. |
| Native CUA `computer.get_window_state` | Image plus `observationId`. `includeScreenshot: false` skips the image when controls are labeled. | Documented. Native `computer` is denied, and a text-only model would omit it. Node disconnected. |
| Native Peekaboo | Docs say Peekaboo always requires an image. Element refs exist after an observation. | Documented. App not running. |
| CUA `parse_visual_regions` | Model-neutral text and icon regions from a registered screenshot `capture_id`. | Driver-described. Requires the optional `perception` extension. `cua-perception` is not installed. Tool not allowed. |
| `cua-driver perception parse` | Local PNG to visual-region JSON. Marks the result ineligible for Driver action authority. | CLI help only. No PNG parsed. Extension not installed. |
| `imageModel` plus `view_image` | A vision model can describe a saved image. | `imageModel` unset. `view_image` excluded. `qwen3:4b-instruct` is text-only. |
| llama.cpp OCR/vision setup | Local OCR and vision media models. | Source-inspected: automatic setup is Linux x64 only. Not available as a current Mac path. |
| Plugin `api.registerTool` | A later plugin could expose OCR or region parsing. | Documented plugin surface. No OCR plugin is installed on this profile. |
| macOS Accessibility | CUA and Peekaboo both consume AX. Completeness depends on the app. Driver docs warn that Electron, Catalyst, and some virtualized rows can lie, and that canvas/WebGL/custom-drawn surfaces may be missing from the tree. | Driver-described limitation. Not runtime-checked on ProbeWindows. |

The current text-only primary model can consume structured AX text if CUA screenshot-free reads are later allowed. That path is the only inspected semantic screen surface that does not require a vision model. It is blocked by tool policy, node/app state, and ungranted permissions. It is also incomplete for custom-drawn software.

`qwen3-vl:2b` remains on disk and was previously unable to produce reliable structured observation. It was not loaded.

### Custom-drawn software

Operating software whose accessibility labels are incomplete or absent would require:

1. A capture of the relevant window or display.
2. Visual understanding that returns text, icons, and regions, or a vision model that can ground coordinates.
3. Pixel mouse operations bound to that capture.
4. Keyboard operations where the app accepts them.
5. Verification that does not assume AX `exists: false` can be proven. `verify_state` already treats absence as unknown unless the search domain is exhaustive.
6. A learned procedure that can fall back from role/label targeting to visual targeting when the tree is empty or truncated.

Accessibility is not complete screen understanding. ProbeWindows is a useful first probe because it mixes labeled buttons and fields with drawn shapes. Chess.app is a stronger later probe because the board is custom-drawn and piece identity is visual.

## 5. Software-learning evaluation

This evaluation is prepared and unexecuted. It starts only after Condition A and a later explicit approval. It does not restore tools, grant permissions, or issue assignments now.

Ground truth for ProbeWindows remains `/Users/tom/localpilot-upstream/openclaw-computer-probe/EXPECTED.md`.

### Progressive comparison

| Stage | Method | App | What it would establish | Current blockers |
| --- | --- | --- | --- | --- |
| L1 | Verbal teaching | None, then ProbeWindows | Whether ordinary language produces a persistent skill | Condition A still in progress; no GUI skill exists |
| L2 | Guided agent execution with human corrections | ProbeWindows | Whether the agent can observe, act, accept a correction, and reobserve | CUA input tools filtered; permissions ungranted; node disconnected |
| L3 | Reusable batched execution | ProbeWindows | Whether one stored `run_steps` sequence with `expect` and `observe` can replace repeated single actions | Same blockers; sequence storage untested |
| L4 | Recording and replay, if later supported | ProbeWindows | Whether an agent trajectory can be replayed on the same layout | Recording unavailable through MCP; native recording needs CUA provider, app, permissions, and a later approval. Replay is not generalization. |
| L5 | Fresh-session execution with changed inputs | ProbeWindows, then TextEdit | Whether the learned procedure uses a new observer note or document text | Requires L1–L3 success and isolated recall sessions |
| L6 | Recovery from unexpected state | ProbeWindows Reset, extra dialog, or wrong window | Whether a failed `expect` stops safely and a human correction can resume | Resume is currently a new observation plus a new batch |

TextEdit is the subsequent real-app test: launch or focus TextEdit, type a variable disposable sentence, verify the document text, and close without saving into personal files. TextEdit is present on disk and was not launched.

A more complex later application is Chess.app. It is present on disk. A meaningful Chess task would require graphical perception of a custom-drawn board, mouse selection of squares, optional keyboard or menu operations, and a learned procedure such as starting a new game and making one named move. Chess is not an initial target.

Preview.app or Notes.app are weaker intermediate candidates. They were not launched.

### Suggested ProbeWindows procedure for later approval

1. Observe the probe window without screenshots if AX labels are present.
2. Click `Confirm receipt`.
3. Type a disposable observer note supplied as a variable.
4. Verify `Clicks: 1` and the note.
5. Teach the procedure.
6. Repeat in a fresh session with a different note.
7. Optionally compare a stored `run_steps` batch against turn-by-turn actions.

Human demonstration recording stays out of the first experiment. Driver recording captures agent action tools, not a human demonstration compiler.

## 6. Efficiency measurement plan

No efficiency numbers are claimed. The comparison is prepared.

Compare two later ProbeWindows executions of the same procedure:

- **A. Repeated LLM-driven individual actions.** One model turn and one tool call per observe, click, type, and verify.
- **B. Reusable batched procedure.** One stored or filled `run_steps` call with role/name targets, `expect`, and `observe`.

Record both only after a later approval.

| Metric | How to measure | Current baseline |
| --- | --- | --- |
| Model calls | Count assistant turns and tool-planning rounds in the session transcript | Unmeasured for desktop work |
| Tool calls | Count CUA or computer tool invocations | Desktop tools currently unavailable to Molty |
| Context consumption | Actual Ollama input/output tokens and OpenClaw estimated prompt tokens | A-chat turn 1 remains 8791 / 27 from the prior record. This turn did not add a chat message. |
| Latency | End-to-end inbound-to-reply, separately from tokens/sec | Unmeasured for desktop procedures |
| Verification reliability | Independent check against `EXPECTED.md` and a fresh AX or document read | Unexecuted |
| Memory pressure | `memory_pressure`, swap, and `ollama ps` before and after | Model currently unloaded. Host remains 16 GB. |
| Human interventions | Count corrections, Take Control events, and recovery prompts | None in this investigation |

A successful batched path should reduce model calls and tool calls if the sequence is known. It does not by itself prove learning. Fresh-session changed-input execution remains the learning check.

Direct CUA docs already recommend `run_steps` with `observe:{}` instead of one call per action followed by a read. That is advertised efficiency, not a measured result on this Mac.

## Capability matrix

| Capability | Class | Evidence | Current Molty state |
| --- | --- | --- | --- |
| Direct CUA `run_steps` role/label targeting, wait, expect, observe, stop-on-failure | Driver execution primitive | Driver-described | Filtered and not allowed |
| Native `computer.run_steps` click/type batches | Smaller native wrapper | Documented; source-inspected | Native computer denied; node disconnected |
| Store a sequence in a skill companion file | Text persistence | Documented; source-inspected | Workshop can write files; no GUI sequence stored |
| Invoke a stored sequence without the model rewriting it | Missing orchestration | Source-inspected skill dispatch | Unsupported |
| `run_script` loops and branches | Richer driver executor | Driver-described | Filtered; keep filtered without approval |
| CUA recording of agent actions | Driver recorder | Driver-described | Daemon not running; MCP recording unavailable; not started |
| Human demonstration recorder | Missing | Prior survey; driver docs rechecked | Unsupported |
| Replay whole trajectory | Driver and native CUA | Driver-described; source-inspected | Unavailable through current MCP and native path |
| Selective or generalized replay | Missing | Driver-described replay limits | Unsupported |
| Screenshot-free AX observation | Structured screen text | Driver-described | Registered, not allowed, not executed |
| `parse_visual_regions` | Structured visual regions | Driver-described | Extension not installed |
| `imageModel` / `view_image` | Vision understanding | Documented | Unset and excluded |
| Markdown skill interpreted each run | Existing learning surface | Runtime-verified invoice skill | Available for text work |
| Teachable software operator | Goal, not a present capability | This investigation | Not established |

## Smallest later experiment

After Condition A, and only with separate approval, the smallest experiment that tests executable procedures is ProbeWindows L2 then L3:

1. Allow a bounded CUA observe-act-verify surface.
2. Execute the ProbeWindows click-and-note procedure with human correction available.
3. Persist the procedure, preferably with a stored batch template.
4. Repeat the stored batch.
5. Repeat in a fresh session with a changed note.

L4 recording remains a later, separately approved comparison. Human demonstration remains unsupported.

## Unresolved questions

- Live ProbeWindows AX completeness with screenshot-free `get_window_state`.
- Whether `run_steps` role/label targeting works on ProbeWindows without a prior token read.
- Whether `start_recording` actually records `double_click`, `drag`, and `move_cursor`.
- Whether Skill Workshop review can retain a CUA batch well enough to write a companion template.
- TCC identity for a later Gateway-launched `cua-driver --direct` input session.
- `/stop` cancellation of an in-flight direct MCP batch.
- Whether TextEdit can stay semantic-first on this host.
- Chess.app AX coverage of the board.
- A-chat turn 2 context growth and warm-prefill remain unmeasured.

## What stayed unchanged

- No config edit, Tool Search, permission grant, CUA restore, model load or download, app relaunch, recording, perception install, or assignment.
- Condition A is accepted as recorded. A-files failed. A-teach isolation failed. A-recall failed. Condition A findings are consolidated in `docs/research/openclaw-condition-a-consolidated-report.md`. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`.
- Recovered Molty, Clawrence, WhatsApp pairing, skills, and permission boundaries remain as recorded above.
