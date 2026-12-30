# OpenClaw empirical integration test plan

**Status:** Adjusted 2026-12-27 America/New_York after Condition A was accepted and the Condition B baseline was investigated. Phase 1 evidence archival is accepted as complete and is recorded in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion is recorded in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. This is an implementation-free experiment plan. Nothing was installed, granted, restored, or assigned. LocalPilot was not implemented. Desktop testing has not begun. Condition B remains unapproved.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Installed CUA Driver `0.37.0`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition A:** A-chat is complete and recorded in `docs/research/openclaw-condition-a-chat-six-turn-report.md`. A-files failed and is recorded in `docs/research/openclaw-condition-a-files.md`. The completed A-chat session remains `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`. The failed A-files session remains `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` / `ac09d765-4625-4157-b8d4-bf50db4fb86c`. Condition B remains unapproved.  
**Prior records reused:** `docs/research/openclaw-cua-perception-and-screen-to-action.md`, `docs/research/openclaw-executable-procedures-and-demonstration-learning.md`, `docs/research/openclaw-capability-composition-investigation.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`, `docs/research/openclaw-condition-a-chat-turn-1.md`, `docs/research/openclaw-condition-a-chat-turn-2.md`, `docs/research/openclaw-condition-a-chat-turn-3.md`, `docs/research/openclaw-condition-a-chat-turn-4.md`, and `docs/research/openclaw-condition-a-chat-six-turn-report.md`.

The objective is a general-purpose, teachable software operator. Screen perception, mouse control, keyboard control, persistent application knowledge, and reusable task procedures should be available independently of any one agent identity. This plan prepares empirical tests of the already identified components. It does not add another capability inventory.

## Evidence labels

- **Runtime-verified:** a command, transcript, or local process check executed on this Mac while preparing this plan.
- **Driver-described:** live `cua-driver describe` or `extension status`.
- **Official documentation:** CUA docs or release pages fetched earlier on 2026-12-27.
- **Source-inspected / documented:** OpenClaw source or installed docs.
- **Prepared:** a later test design. No result is claimed.

## Current preserved state

Runtime-verified at 21:16 EST after failed A-files:

- Config checksum matches. `toolSearch` remains false. Primary model remains text-only `ollama/qwen3:4b-instruct`. `contextTokens` remains 16384.
- A-chat last seq remains 22. A-files last seq is 22 in a separate isolated session. Recovered Molty last seq remains 115. Clawrence last seq remains 79.
- Snapshot hashes still match. Workshop skills remain `invoice-processing` only.
- Molty `alsoAllow` still has no `cua-driver__*` tools. Global deny still includes `computer`. Clawrence still denies `cua-driver__*`.
- Files MCP remains read-only against the probe directory. CUA MCP remains registered `--direct` with filter `list_apps`, `list_windows`, `get_window_state`.
- WhatsApp remains bound to `main`. Invoice-processing hashes still match. Workshop skills remain agent-local: Molty has `invoice-processing`; Clawrence has none.
- `cua-perception` remains uninstalled. The earlier inspection lock at 20:39:29 is unchanged. No perception bundle was installed.
- Desktop testing has not begun. After A-files, `ollama ps` at 21:15:44 still showed `qwen3:4b-instruct` loaded under keep-alive. At 21:16:56 the model was no longer listed. That leftover is conversational, not a desktop-test start.

## Design rules for every later test

1. One separately approved stage at a time.
2. Isolated Control UI sessions. Do not use recovered Molty or Clawrence history.
3. Sequential desktop ownership. Only one agent may hold CUA input tools during a desktop stage.
4. Direct CUA MCP is the initial integration candidate. Peekaboo is an alternative provider, not a mixed first path. Native `computer` stays denied unless a later stage explicitly needs Take Control.
5. Semantic desktop operation and visual perception are independently testable tracks.
6. The basic AX, mouse, and keyboard experiment must not depend on installing `cua-perception`.
7. The perception extension is needed for the later graphical fallback experiment.
8. Screenshot-free AX first. Screenshots only when a stage authorizes capture.
9. Do not expose the full CUA schema set together.
10. Record actual tokens, tool calls, latency, and resource use. Do not treat driver advertisements as measurements.
11. Roll back config, skills, and processes after each stage unless the next approved stage needs the same bounded surface.

## 1. cua-perception installation and evaluation plan

Do not execute this section without separate approval.

### Installation plan

| Item | Prepared rule | Evidence now |
| --- | --- | --- |
| Artifact | Official macOS arm64 bundle from a `cua-perception-v<version>` GitHub release. Latest fetched release is v0.2.1, archive `cua-perception-0.2.1-aarch64-apple-darwin.tar.gz`, catalog beside it. | Official documentation |
| Driver compatibility | Installed driver is 0.37.0 and reports perception protocol 1. The v0.2.1 release gate used cua-driver 0.29.1. Compatibility of 0.37.0 with 0.2.1 is unverified until `extension inspect` of the exact catalog. | Runtime-verified driver version; official release notes |
| Integrity | Download catalog and archive only after approval. Verify publisher signature, catalog version/target, archive size, and SHA-256 before unpack. Stop if inspect cannot present authenticated metadata. | Official documentation |
| Install location | Official docs: bundle lives in `perception` under Driver home `~/.cua-driver`, or `CUA_DRIVER_RS_HOME`. Current home already exists from earlier driver inspection. | Official documentation; runtime-verified home directory |
| Licensing | Driver remains MIT. OmniParser detector is AGPL-3.0-only. PP-OCR is Apache-2.0. ONNX Runtime is MIT and CPU-only in the reviewed notices. Read the exact artifact notices before install. Private on-machine evaluation does not by itself settle later LocalPilot redistribution. | Official documentation; driver-described `VISUAL.md` |
| Offline operation | Install requires a network download unless the approved catalog and archive are already local. After install, parse is local and the macOS worker denies network. Evaluation after install can be offline. | Official documentation |
| Removal | `cua-driver perception remove` or `cua-driver extension remove cua-perception`. Confirm `extension status` returns not installed. Leave unrelated `~/.cua-driver` telemetry files in place unless a later cleanup is approved. | Official documentation |
| Resources | Compressed macOS archive listed at 406.3 MB; official guide says about 425 MB. Unpacked size, peak RAM, CPU, and swap are unmeasured. Do not assume CPU-only inference is inexpensive on this 16 GB host. | Official documentation; runtime-verified host memory 16 GB |

Prepared install sequence, unexecuted:

1. Reconfirm checksum, sessions, and `not installed`.
2. Download only the approved catalog and archive into a disposable directory.
3. `cua-driver extension inspect cua-perception --catalog <catalog.json>`.
4. Record version, target, sizes, hashes, licenses, and destination.
5. Install only if inspect matches the approved artifact.
6. `cua-driver extension status cua-perception --self-test`.
7. Keep OpenClaw tool exposure unchanged during the isolated driver evaluation.

### Isolated perception evaluation

This evaluation can run against the driver CLI after install, before any OpenClaw tool exposure. It must not use personal windows.

Fixtures, prepared:

- Synthetic PNGs with known strings, icon-like marks, and measured boxes.
- Later, disposable ProbeWindows captures, including drawn circle/square/triangle and labeled AppKit controls.
- Ground truth from `/Users/tom/localpilot-upstream/openclaw-computer-probe/EXPECTED.md` plus independently measured pixel boxes.

| Measurement | Method | Pass evidence | Failure |
| --- | --- | --- | --- |
| OCR accuracy | Compare returned `text` regions with fixture strings after case and whitespace normalization | Required ProbeWindows strings recovered, with confidence recorded | Missing banner, button, or field text |
| Icon detection accuracy | Score `icon` regions against drawn shapes and known toolbar marks | Each target shape has one matching region | Shape missed or merged into background |
| Bounding-box accuracy | IoU or pixel-edge error against measured boxes | Boxes cover the labeled control or shape without large overflow | Box misses the clickable center |
| Structured JSON | Validate `schema == cua.visual_regions_v1` and required fields | Parse succeeds and validates | Invalid schema, duplicate ids, out-of-bounds boxes |
| Capture identity and transforms | Parse a live `capture_id`; map one region center through the returned action transform | Same `capture_id`; mapped point stays inside the source box after transform | Need to rescale by hand, or stale/mismatched capture accepted |
| Cold-start latency | First parse after install or after worker absence | Record wall time; no pass threshold yet | Crash, timeout, or partial result treated as success |
| Warm latency | Repeat parse of the same fixture | Record wall time separately from cold start | Warm path slower without explanation, or result drift |
| Peak RAM, CPU, swap | Sample `memory_pressure`, process RSS/CPU, and swap before, during, and after parse, with Qwen unloaded and later with Qwen loaded | Record peaks; stop if swap grows sharply or the host becomes unresponsive | Unmeasured resource claim, or continued testing under memory collapse |
| Text-only Qwen reasoning | Give `qwen3:4b-instruct` only the JSON regions, no pixels, and ask it to name the `Confirm receipt` target and a shape label | Correct target choice from JSON | Model needs pixels, invents coordinates, or fails under 16K context |

CLI `perception parse` results are action-ineligible. Use them for OCR/icon/JSON scoring. Use MCP `parse_visual_regions` only in a later capture-bound stage.

Do not load `qwen3-vl:2b` for this evaluation.

## 2. End-to-end perception and execution stages

Direct CUA MCP remains the initial integration candidate because one registered driver already advertises accessibility, mouse, keyboard, screenshot, visual regions, and verification. Peekaboo remains an alternative provider: it is the current default native provider, it always requires an image, and its refs are incompatible with CUA. The initial tests should not mix providers.

Two tracks stay independently testable:

- Semantic desktop track: P1 AX inspection, P2 mouse, P3 keyboard, and AX re-read verification. This track does not require `cua-perception`.
- Visual perception track: screenshot capture, perception install, `parse_visual_regions`, and capture-bound coordinate action. Perception install is required for parse and graphical fallback. Screenshot capture itself can be measured before parse. This track does not have to wait for mouse or keyboard success.

Each stage needs its own approval. Later stages include earlier tools only if the earlier stage passed and context still fits. Do not begin either desktop track yet.

| Stage | Authorization | Tools to consider | Test | Separate from |
| --- | --- | --- | --- | --- |
| P0 | None now | Current read-only registration only | Schema-size and permission preflight | Any desktop action |
| P1 | Screenshot-free AX inspection | `list_apps`, `list_windows`, `get_window_state` with `include_screenshot: false` | Recover ProbeWindows labels and values from AX | Mouse, keyboard, screenshots |
| P2 | Semantic mouse | P1 plus `click` by role/name or `element_token` | Click `Confirm receipt`; verify `Clicks: 1` | Keyboard, visual parse |
| P3 | Keyboard | P2 plus `type_text`, `press_key`, `hotkey` | Type a disposable observer note; Escape or Tab only if needed | Screenshots |
| P4 | On-demand screenshot | P1 plus screenshot-enabled `get_window_state` | Capture ProbeWindows; confirm `capture_id`; do not send pixels to Qwen as the only evidence | Parsing and clicking |
| P5 | Visual-region parsing | P4 plus installed perception and `parse_visual_regions` | Parse the ProbeWindows capture; score JSON against ground truth | Coordinate clicks |
| P6 | Capture-bound coordinate action | P5 plus `click` with `x`, `y`, target, and the same `capture_id` | Click one drawn shape or unlabeled point; consume the capture; reobserve | AX-first path |
| P7 | Post-action verification | Semantic path: P2/P3 plus AX re-read. Visual path: P6 plus `verify_state` or AX re-read | Independent postcondition check | Combined fallback |
| P8 | Combined AX-first with graphical fallback | Only after the semantic track and the visual track pass separately | If AX finds the control, use AX. If not, capture, parse, click once, verify | First exposure of the whole chain |

Accessibility-first and graphical fallback stay separate until P8. P1–P3 and semantic P7 can be prepared and later approved without installing `cua-perception`. P5, P6, visual P7, and P8 need the perception extension. ProbeWindows is the first target because it has both labeled controls and drawn shapes.

TCC prerequisites, still ungranted for the OpenClaw/CUA identity:

- P1 likely needs Accessibility. Unverified for Gateway-launched `--direct`.
- P4–P6 need Screen Recording.
- Mouse and keyboard need the CUA input path that later permission checks report. Do not grant during this plan.

Rollback after any P-stage: restore the current tool filter and `alsoAllow`, deny leftover CUA tools, quit disposable apps, confirm no `cua-driver` daemon remains unless a later approved MCP session needs it.

## 3. Executable procedure experiments

Do not implement a custom workflow executor. First measure the limits of existing components.

Compare these five procedures on the same ProbeWindows task: click `Confirm receipt`, type a supplied note, verify `Clicks: 1` and the note.

| Experiment | Method | What it tests |
| --- | --- | --- |
| X1 | Individual model-selected actions | Baseline model calls, tool calls, and errors |
| X2 | One `run_steps` batch with role/name targets, `expect`, and `observe` | Existing batched execution |
| X3 | Saved Markdown skill containing a reusable `run_steps` template in `templates/` | Whether current skills can guide reuse without a custom executor |
| X4 | Fresh-session execution with a different note | Parameter change, not identical replay |
| X5 | Unexpected state: Reset probe, extra window, or moved window | Stop, reobserve, recover, human correction |

Measure for each:

- model calls
- tool calls
- actual input/output tokens and live estimate
- elapsed time, separately from tokens/sec
- accuracy against `EXPECTED.md` and a fresh AX read
- human interventions

X3 passes only if a later session can reuse the skill with a changed note. A Markdown skill that the model reinterprets into fresh clicks is still useful evidence, but it is not a host-executed workflow.

`run_script` stays filtered. Recording/replay stays out of the first procedure comparison.

## 4. Application-learning experiments

Keep application knowledge separate from task knowledge.

| Application | Why | Interface knowledge | First task | Different later task |
| --- | --- | --- | --- | --- |
| ProbeWindows | Disposable, AX plus drawn shapes | Two windows, buttons, fields, shape labels, Reset | Confirm receipt and type a note | Match invoice, then Reset, without reteaching the window layout |
| TextEdit | Real menus, typing, dialogs, shortcuts | Document window, Format/Edit menus, save sheet, Command-N / Command-S | Type a disposable sentence in a new document | Change the sentence, then close without saving to a personal folder |
| Keynote | Representative graphical productivity app, installed, not launched | Slide canvas, toolbar, menus, inspector, dialogs, shortcuts | Create a disposable deck and set a title | Change the title and add one text box using previously learned Keynote navigation |

For each application, prepare four exercises:

1. **Supervised teaching.** Human explains the interface and the first task. Agent acts one step at a time.
2. **Correction.** Human corrects a wrong control, missed dialog, or unsafe next step. Agent reobserves and continues.
3. **Fresh-session recall.** New chat, same approved skills, changed input.
4. **Different task.** Use previously acquired application knowledge on a new goal. Do not reteach the whole interface unless the agent fails.

Success is reuse of application knowledge, not memorized click coordinates. Window moves and changed field values are required, not optional.

Teaching sessions must not use recovered Molty history. After a teaching experiment that writes skills, restore or isolate those skills before Condition A/B teaching baselines if those baselines still need the original snapshot.

## 5. Agent independence

Desktop operation and learned application knowledge must not become Molty-only.

Documented and currently configured:

- `mcp.servers` is Gateway-global. One `cua-driver` server can serve multiple agents.
- Per-agent `alsoAllow` / `deny` selects tools. Clawrence already denies `cua-driver__*`.
- Sessions and transcripts are per `agentDir`.
- Workshop skills live under `<agentDir>/workshop-skills` and are visible only to that agent.
- Docs say to publish a Workshop skill to the managed library when several agents need it. Managed skills under `<state-dir>/skills` are visible to all agents using that state.
- Main and research currently use different workspaces. They do not share `MEMORY.md`.

Prepared sharing rule:

- Keep conversation histories private.
- Share only approved application or task skills, by publishing a copy to the managed library or by copying selected skill files. Do not share `MEMORY.md` or transcripts.
- Grant the same approved CUA tools to a second agent only after the first agent's stage passes, and never to two agents at once for input tools.
- During testing, only the active test agent may receive mouse or keyboard tools. Other agents keep `cua-driver__*` denied or limited to reads if a later read-only coexistence test is approved.

Sequential ownership is an operator rule until a verified lock exists. Direct CUA MCP does not use the native `COMPUTER_HOST_BUSY` lock. Prior composition finding stands.

## 6. Context efficiency

Condition A and later approved Condition B continue unchanged. Desktop schemas stay out of those conversational turns.

A-chat conversational baseline, runtime-verified:

| Measurement | Turn 1 | Turn 2 | Turn 3 | Turn 4 | Turn 5 | Turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Actual input | 8791 | 9356 | 9990 | 10539 | 11108 | 11685 |
| Live estimate | 13926 | 13959 | 14594 | 15144 | 15713 | 16285 |
| Hard input limit | 14336 | 14336 | 14336 | 14336 | 14336 | 14336 |
| `promptBudgetBeforeReserve` | 12288 | 12288 | 12288 | 12288 | 12288 | 12288 |
| Injected tools | 20 | 20 | 20 | 20 | 20 | 20 |
| Report `schemaChars` | 10107 | 10107 | 10107 | 10107 | 10107 | 10107 |

Turn 1 compiled injected schema JSON was about 22,578 characters. Later A-chat turns regenerated the same 20-tool report. No CUA tools were injected. Desktop schemas stay out of later Condition A conversational turns. Turns 3 through 6 live estimates exceeded the reconstructed 14336 hard input limit; actual input stayed below it. Turn 6 estimate 16285 came within 99 tokens of the 16384 window.

Preparation measurement, runtime-verified from live `cua-driver describe` output. These character counts are driver describe compilations, not yet OpenClaw injected MCP schemas:

| Proposed set | Tools | Compiled describe chars |
| --- | ---: | ---: |
| S1 AX reads | 3 | 11854 |
| S2 AX + click | 4 | 17484 |
| S3 AX + click + keyboard | 7 | 30808 |
| S5 AX + parse | 4 | 13677 |
| Batch AX + `run_steps` | 4 | 20321 |
| Full candidate | 13 | 52369 |

`get_window_state` alone is 8478 compiled describe characters. `run_steps` is 8467. `parse_visual_regions` is 1823. The full 20-tool describe set is 74411 compiled characters.

Implication: exposing the full desktop and perception set together would add more schema text than the current entire injected tool surface. That is a context risk even before live OpenClaw schema wrapping is measured.

Prepared context sequence:

1. Finish Condition A conversational turns with the current tool set.
2. After separate approval, measure actual OpenClaw injected schema size for one CUA read tool, then for the P1 set, in an isolated session.
3. Compare actual tokens and estimate against the conversational baseline, currently 11685 / 16285 on A-chat turn 6.
4. Add mouse, keyboard, screenshot, and parse tools only one stage at a time.
5. If a stage estimate exceeds the hard limit or remaining headroom collapses, stop and reduce the presented surface. Do not raise `contextTokens` in this plan.
6. Keep Condition B as the Tool Search comparison. Desktop exposure is a separate later measurement, not a silent addition to Condition B.

## 7. Approval sequence

No stage below is approved by this document.

| Order | Approval needed | Prerequisites | Expected evidence | Failure | Rollback |
| --- | --- | --- | --- | --- | --- |
| A | None; continue Condition A chat | Current preserved state | Turn records, tokens, hashes | Context or isolation failure | Leave config unchanged |
| B | Condition B, still separate | Condition A complete; snapshot restored | Tool Search comparison | Same as assignment pack | Restore Condition A config |
| C | Isolated schema measurement | A/B conversational records done | Injected CUA schema chars and actual tokens for one read tool | Prompt overflow or estimate past hard limit | Remove the measured tool from `alsoAllow` |
| D | TCC for the acting CUA identity | Human grant only | Permission status for the Gateway-launched identity | Wrong identity granted, or prompt from inspect | Revoke grants if the human chooses |
| E | P1 screenshot-free AX | C measured; D if required | ProbeWindows AX text matches EXPECTED.md | Empty tree, wrong window, screenshot sent by default | Restore read filter; quit probe |
| F | P2–P3 semantic mouse and keyboard | E passed; sequential ownership | Click count and typed note verified | Wrong control, leftover input, competing agent | Deny input tools; Reset probe |
| G | Semantic P7 AX re-read | F passed | Independent postcondition after click and type | Unverified action | Deny input tools; Reset probe |
| H | Perception artifact inspect | Explicit download approval | Signed catalog, hashes, licenses, sizes | Integrity or license mismatch | Delete disposable download; do not install |
| I | Perception install and isolated evaluation | H passed; Qwen unloaded for resource baseline | Status installed; OCR/icon/JSON/latency/RAM results | Self-test fail, resource collapse, bad JSON | `perception remove`; confirm not installed |
| J | P4–P6 and visual P7 capture, parse, capture-bound click, verify | I passed; Screen Recording | `capture_id` continuity; one visual click; postcondition | Stale capture, bad transform, unverified click | Deny capture/parse/click; remove perception if evaluation ends |
| K | X1–X5 procedure comparison | F/G or J as required by the path under test | Tables of calls, tokens, time, accuracy, interventions | Fresh-session changed input fails | Restore skills snapshot if teaching wrote files |
| L | Application learning on ProbeWindows, TextEdit, then Keynote | K recorded | Interface skill plus task skill; different-task reuse | Agent only repeats one click sequence | Archive test skills; restore snapshot |
| M | Second-agent share of selected skills | L passed; histories remain private | Clawrence or another approved agent reads the published skill without Molty transcript | Skill leaked private chat, or two agents act at once | Unpublish skill; restore per-agent deny |

Condition A conversational turns remain outside this desktop sequence.

## What stayed unchanged

- No perception install or download.
- No permission grant, CUA tool restore, model change, Gateway config edit, or assignment.
- Sessions, WhatsApp pairing, skills, and filesystem MCP remain as recorded above.
- Desktop testing has not begun. Semantic AX/mouse/keyboard work remains independent of `cua-perception`.
- Condition A is accepted as recorded. A-files failed. A-teach isolation failed. A-recall failed. Condition A findings are consolidated in `docs/research/openclaw-condition-a-consolidated-report.md`. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`. Phase 1 evidence archival is in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion is in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. Condition B remains unapproved.
