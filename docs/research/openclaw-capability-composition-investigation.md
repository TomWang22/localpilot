# OpenClaw capability-composition investigation

**Status:** Recorded 2026-12-27 America/New_York. This is OpenClaw research only. It does not implement LocalPilot. No configuration, Tool Search, CUA exposure, permission, model, routing, or session change was applied. No assignment was issued. The progressive A–J sequence below is prepared and unexecuted.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition A:** A-chat is complete and recorded in `docs/research/openclaw-condition-a-chat-six-turn-report.md`. A-files failed and is recorded in `docs/research/openclaw-condition-a-files.md`. A-teach is recorded in `docs/research/openclaw-condition-a-teach.md`. A-recall is recorded in `docs/research/openclaw-condition-a-recall.md`. The completed A-chat session remains `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`. Condition B remains unapproved.  
**Prior records reused:** `docs/research/openclaw-general-software-operator-architecture.md` and the earlier Peekaboo, CUA, MCP, Skill Workshop, and multi-agent notes. Individual capability inventories are not repeated except where an integration question required a source check.  
**Procedure follow-up:** `docs/research/openclaw-executable-procedures-and-demonstration-learning.md`.

The question is how existing components can be chained into a general-purpose, teachable software operator. Native support is distinguished from combinations that would need extra orchestration.

## Evidence labels

| Label | Meaning |
| --- | --- |
| Documented | Installed OpenClaw docs describe the behavior |
| Source-inspected | Research clone or installed runtime source contains the mechanism |
| Configured | Present in the current explore config or on-disk registration |
| Runtime-verified | A command, status check, log, transcript, hash, or process check ran on this Mac |
| End-to-end verified | An agent actually completed the chained task |
| Blocked | A required grant, exposure, model, node, or approval is currently withheld |
| Unsupported | Inspected product surfaces do not provide the requested chain |
| Untested | The mechanism exists and has not been executed on this Mac |

## Current preserved state

Runtime-verified at 20:34:

- Config checksum unchanged. `tools.toolSearch` remains `false`. Model remains `qwen3:4b-instruct`. `imageModel` unset. `ollama ps` empty.
- A-chat history still contains only the 20:04 greeting and 20:05 reply. Input 8791, output 27.
- Recovered Molty remains last seq 115. Clawrence, WhatsApp pairing, invoice skill, and snapshot hashes remain unchanged.
- Node `MacBook Pro (4)` remains paired and disconnected. OpenClaw.app is not running. `computer.status` remains unconfigured and unavailable.
- `ai.openclaw.mac` `openclaw.computerControlProvider` is unset, so the source default Peekaboo still applies when the app next runs.
- CUA MCP remains registered with read-only `toolFilter`. Molty `alsoAllow` still lists no `cua-driver__*` tool.
- ProbeWindows and TextEdit were not running. `/System/Applications/TextEdit.app` is present.

## Architecture diagram

```text
Human  -- Control UI / WhatsApp -->  Agent session
                                         |
                    +--------------------+--------------------+
                    |                    |                    |
              text tools           native computer      direct MCP
           files/web/skills        one node provider     files / cua-driver
                    |                    |                    |
                    |              Peekaboo XOR CUA           |
                    |              selected per Mac node      |
                    |                    |                    |
                    |              computer.act /             |
                    |              screen.snapshot            |
                    |                    |                    |
                    +--------------------+--------------------+
                                         |
                         observe -> act -> reobserve
                                         |
                              Skill Workshop / memory
```

Native Peekaboo and native CUA are alternative node providers. Direct CUA MCP is a separate Gateway tool surface. Skill Workshop learns from conversation evidence after the run. None of those chains is currently exposed to the A-chat session.

## 1. Native provider composition

### How selection works

Source-inspected:

- `ComputerControlProvider.current()` reads the Mac app default `openclaw.computerControlProvider`. Allowed values are `peekaboo` and `cua`. Unset, invalid, or unavailable CUA falls back to Peekaboo.
- Selection is **per Mac node / companion app**, not per agent, session, or action. The Gateway agent sees whichever provider that connected node advertises.
- `MacNodeRuntime` dispatches `computer.act` and, when CUA is selected, also computer-related snapshot handling to the selected provider. Peekaboo runs in-process. CUA runs through the app-owned node-host worker.
- Changing the provider in Dashboard settings writes the default and calls `applyComputerControlHostState()`. `MacNodeModeCoordinator.refresh` treats a provider change as a route invalidation with `.workerRestart`. That is an app-side worker restart, not a new Gateway session and not a config-file edit.
- The node advertises one `computerUse` descriptor. `computerUseDescriptor` returns Peekaboo’s descriptor or the CUA worker manifest, never both.
- A `computer` tool instance retains the selected desktop target across later calls. It does not switch providers mid-run.

Documented: `docs/nodes/computer-use.md` says a failed CUA action is never retried through Peekaboo.

| Question | Finding | Label |
| --- | --- | --- |
| Global, per node, per agent, per session, or per action? | Per Mac companion node. Not per agent, session, or action. | Source-inspected |
| Can both native providers operate simultaneously? | Not on one node. The node selects one provider. | Source-inspected |
| Can one agent run switch providers? | Not through the native `computer` tool. | Source-inspected; documented no CUA-to-Peekaboo retry |
| What does switching require? | Change the Mac app provider setting. Source restarts the node worker. A new agent session is not required by source. The app must be running. | Source-inspected; untested here |
| Automatic fallback between providers? | Unsupported. CUA failure is not retried through Peekaboo. Unavailable CUA at selection time falls back to Peekaboo before advertisement. | Documented; source-inspected |
| Can direct CUA MCP coexist with native Peekaboo in one agent session? | Yes as separate tool surfaces, if both are exposed. They do not share refs, host lock, or Take Control. | Documented separate paths; source-inspected MCP independence; currently blocked because CUA tools are not allowed and `computer` is denied |
| Peekaboo MCP, CLI, or other surface? | Documented PeekabooBridge socket plus optional `peekaboo` CLI. Agent `computer.act` does not use that socket. No Peekaboo MCP server was found. | Documented; CLI previously absent; untested |

Combinations that need extra orchestration:

- Native Peekaboo observation plus direct CUA MCP action.
- Native CUA observation plus Peekaboo `hold_key` or multi-display fallback.
- Direct CUA MCP plus `view_image` for a screenshot the text model cannot see.

Those combinations are possible only as agent-orchestrated tool sequences after later exposure. OpenClaw does not provide a native translator between them.

## 2. Observation-to-action compatibility

Do not pass a Peekaboo screenshot coordinate or element reference into CUA. The inspected identifier spaces are provider-specific and execution-scoped.

### Identifier spaces

| Identifier | Native Peekaboo | Native OpenClaw CUA | Direct CUA MCP |
| --- | --- | --- | --- |
| App / window | Opaque `peekaboo:v2:window:<executionID>:<lifecycle>:<uuid>`. Window refs survive move/resize within one lifecycle generation. | Opaque OpenClaw `windowRef` wrapping pid + windowId for that CUA execution. | Driver `pid`, `window_id`, app name. Prior `list-tools` / `describe` contract. |
| Element | Opaque `peekaboo:v2:element:...` issued only by `get_window_state`. Newest observation supersedes earlier element refs. | Opaque `elementRef` bound to the latest `observationId` and `windowRef`. | `element_token` `<snapshot_id>:N`, or role/name rediscovery in `run_steps`. |
| Observation | Opaque `observationId` from `get_window_state`. | Opaque `observationId`. Window pixel input requires it. | Snapshot id inside `element_token`. |
| Screenshot frame | Agent-tool `frameId` UUID bound to the latest desktop screenshot. A desktop `frameId` cannot replace a window `observationId`. | Same agent-tool `frameId` for desktop coordinates. | MCP screenshots are image blocks, not OpenClaw `frameId`s. |
| AX tree without action refs | `get_accessibility_tree` returns role/label/value/bounds and does not issue `elementRef`. | CUA window state can issue refs. | Tree rows addressed by `element_token`. |

Source: `ComputerWindowActionExecutor.issueRef`, `extensions/cua-computer/src/frame.ts`, `computer-tool-schema.ts`, prior CUA driver `describe` output.

### Coordinates, scaling, focus, and staleness

Documented and source-inspected:

- Desktop coordinates are non-negative pixels in the most recent screenshot and must include that screenshot’s `frameId`. The agent tool projects screenshots to `COMPUTER_REF_WIDTH = 1280` and records `refWidth`. A mismatched `frameId` is refused.
- Window coordinates follow `details.coordinateSpace`: `image-pixels` for CUA, `global-logical-points` for Peekaboo. Accessibility bounds keep provider-native units.
- Prefer `elementRef` over coordinates when a current observation issued one.
- Peekaboo advertises `multiDisplay: true`. Prior CUA notes recorded primary-display limits on some platforms. This Mac currently has one built-in display. Multi-monitor composition is untested.
- Peekaboo window refs survive move, resize, or minimize within one lifecycle generation, then refresh against the live window. Element refs do not survive a new observation.
- Native CUA `issueWindowRef` reuses a ref for the same pid and windowId, including after a move, in the inspected contract test.
- Stale `observationId`, `elementRef`, or `windowRef` requires a fresh observation. Stale `frameId` requires a new screenshot.
- Native window actions usually return a follow-up observation. That follow-up `get_window_state` does not pass `includeScreenshot: false`, so CUA’s default recapture still happens after a single mutation.
- Documented action evidence is `confirmed` > `unverifiable` > `suspected_noop`. The computer-tool guidance says to re-observe before another mutation and never blind-retry a mutation.

### What can be translated or rediscovered

Safe join keys, because they are application facts rather than provider tokens:

- Application name or bundle identity.
- Window title.
- Control role and label.
- Visible field values and status text.
- Expected post-condition, such as `Clicks: 1`.

Unsafe to carry across providers:

- Any `peekaboo:v2:*` ref.
- Native CUA `windowRef`, `elementRef`, `observationId`, or `frameId`.
- Direct MCP `element_token` or `snapshot_id`.
- Screenshot pixels from one provider used as the other provider’s click coordinates.
- Cached bounds after the window has moved, unless the same provider refreshed them.

Rediscovery is the supported composition method. Translation of live refs is unsupported.

## 3. Semantic-first, vision-on-demand operation

Desired chain:

1. Text-only primary model inspects through semantic tools.
2. It acts on labels when that is enough.
3. It requests visual interpretation only when labels are insufficient.
4. Visual interpretation returns grounded text to the primary agent.
5. The agent acts.
6. The agent reobserves.

### Can existing functionality implement this without changing the primary model?

Only in part, and not on the current config.

| Step | Existing mechanism | Current state | Label |
| --- | --- | --- | --- |
| Semantic inspect | Direct CUA MCP `get_window_state` with `include_screenshot: false`; native CUA can also skip capture; Peekaboo `get_accessibility_tree` can read labels without a screenshot but cannot issue action refs from that tree | CUA read tools registered and not allowed; native `computer` denied and omitted for text-only models | Source-inspected; blocked |
| Labeled action | CUA/Peekaboo `elementRef`, `set_value`, `invoke_menu`; MCP `click` / `set_value` | Input tools not exposed | Blocked |
| Vision on demand | Save or receive a screenshot, then `view_image` with `imageModel` | `imageModel` unset; `view_image` excluded by `minimal`; native `computer` still requires a vision session model | Documented; configured absence |
| Grounded return | `view_image` can describe a file with a vision model. MCP images stay image blocks. Native computer screenshots go to a vision-capable session model. | No current path returns structured labels, coordinates, confidence, and provenance to `qwen3:4b-instruct` | Source-inspected; untested |
| Act after vision | Same mouse/keyboard tools | Blocked | Blocked |
| Verify | Follow-up observation | Blocked | Blocked |

`imageModel` does not implement this chain by itself. It is documented for inbound media and `view_image` when the primary model cannot accept images. Native `computer` is still constructed only when `modelHasVision !== false`. MCP projection in `mcp-content.ts` keeps `type: "image"` blocks. No inspected path auto-describes those MCP images through `imageModel`.

Text-only context assembly can omit attachment images. Whether a text-only turn would omit, fail, or otherwise mishandle a CUA MCP screenshot was not runtime-tested.

Local OCR: no first-party desktop OCR tool was found. Knowledge-plugin OCR remains documented as unimplemented. `qwen3-vl:2b` remains on disk, unloaded, and previously failed structured observation. It was not loaded this turn.

Specialist agents: `sessions_spawn` is excluded by `minimal`. A vision specialist is not configured.

Plugin extension: a later plugin or MCP OCR/vision server could return structured text. That is an extension point, not current functionality.

Structured visual results containing labels, coordinates, confidence, and observation provenance are **not** a native OpenClaw computer-use result format. Native observations can include element labels, bounds, `observationId`, and an image. Confidence scores and cross-provider provenance are missing. A later orchestrator could require the vision step to emit JSON text. That would be prompt-and-tool orchestration, not a built-in contract.

The only currently plausible no-primary-model-switch chain is:

```text
qwen3:4b-instruct
  -> cua-driver__get_window_state(include_screenshot=false)
  -> labeled click/type
  -> screenshot-free reobserve
```

That chain still needs later approval, Accessibility, and CUA exposure. Visual fallback would be a second approved step: capture an image to a file, call `view_image` with a configured local vision model, then re-ground by rediscovered labels or carefully scoped coordinates from the same observation.

## 4. Mouse and keyboard execution

One application workflow can combine click, type, key, menu, and window actions **inside one provider**. Cross-provider composition is agent orchestration plus rediscovery.

| Action | Native Peekaboo | Native CUA | Direct CUA MCP | Composition note |
| --- | --- | --- | --- | --- |
| Click / double-click | Yes | Yes | Yes | Use current refs or same-provider coordinates |
| Drag / scroll | Yes; some window-scoped Peekaboo primitives refused | Yes, with CUA limits | Yes | Peekaboo remains the broader drag/`hold_key` fallback |
| Shortcuts / modifiers | `key` combos; `hold_key` | Key taps; no `hold_key` | `press_key` / `hotkey` | Native CUA cannot hold keys |
| Text entry | `type`, `set_value` | `type`, `set_value` | `type_text`, `set_value` | Prefer `set_value` for labeled fields |
| Menus / dialogs | `invoke_menu`; dialogs otherwise observe and click/key | Same plus CUA browser dialogs | `invoke_menu` | Unexpected dialogs need reobservation |
| Window switch / focus | `list_windows`, `bring_to_front` | Same | `list_windows`, `bring_to_front` | Verify front window after switch |
| Verify after action | Follow-up screenshot or window observation | Follow-up window observation, often with image | `verify_state` or another `get_window_state` | Agent must compare expected state |

### Batching

Native OpenClaw `run_steps`, source-inspected `ComputerWindowStepsSchema`:

- 1 to 64 steps.
- Each step is either `{click: elementRef}` or `{type, elementRef}`.
- Requires current `windowRef` and `observationId`.
- Native CUA wrapper stops before typing that follows a click.
- Peekaboo does not advertise `run_steps`.

Direct CUA MCP `run_steps`, prior driver contract:

- Up to 64 steps.
- Click, double-click, right-click, `set_value`, type, key, hotkey, scroll, drag, move.
- Steps may name role, label, app, and window.
- `wait_for` and `expect` checks.
- Default screenshot-free reobserve.
- One stale-token retry if exactly one role/label match exists.

A native batch cannot currently combine arbitrary observations, conditionals, recovery, and human clarification. Direct MCP `run_steps` can batch labeled actions and some checks. Recovery, unexpected dialogs, and human questions remain agent-orchestrated separate calls. `run_script` exists on the public CUA MCP surface and should stay filtered out of a first supervised test.

## 5. Chain execution and ownership

OpenClaw already orchestrates multi-tool tasks as an ordinary agent loop: the model calls tools sequentially, sees results, and continues until it replies or is stopped.

| Mechanism | Support | Label |
| --- | --- | --- |
| Sequential tool dependencies | Agent loop; later calls can use earlier results | Documented; A-chat turn 1 used no tools |
| Conditional fallback | Model decision, plus structured computer refusals such as `background_unavailable` | Documented; untested on desktop |
| Re-observation after failure | Computer-tool guidance and follow-up observation | Documented; untested |
| Bounded retries | Tool-loop guard stops identical repeats; computer guidance says never blind-retry a mutation. No desktop-specific planner. | Documented |
| Human clarification | Control UI can use `ask_user`; `minimal` excludes it. WhatsApp asks in plain text and cannot wait inside `ask_user`. | Documented; configured exclusion |
| Pause and resume | Native Take Control; `take_control` to resume. Direct MCP has no Take Control surface. | Documented; blocked |
| Cancellation | `/stop` aborts the run. Docs say cancel stops macOS text input before the next character. MCP `AbortSignal` cancellation of an in-flight CUA click remains unverified. | Documented; untested |
| Exclusive desktop ownership | Native `COMPUTER_HOST_BUSY` in `computer-use-registration.ts` | Source-inspected; unused |

Direct CUA MCP bypasses the native host lock, pairing-for-computer-use, Computer Control, and Take Control. Prior CUA investigation recorded that distinction. Two agents with CUA input tools could therefore manipulate the same mouse, keyboard, and windows unless an operator rule or later lock exists.

Safe multi-agent sharing on this Mac:

- Keep one desktop-authorized agent at a time.
- Leave Clawrence denied for CUA until a later ownership design exists.
- Prefer native computer use if Take Control and the host lock are required.
- Do not enable concurrent desktop access.

Current config already denies Clawrence `cua-driver__*` and exposes no CUA tools to Molty. Concurrent desktop access was not enabled.

## 6. Connecting execution to learning

A reusable software procedure should retain application identity, objective, inputs, semantic controls, visual conditions, action sequence, decision rules, intermediate states, verification, recovery, and human-assistance conditions. It should not memorize fixed coordinates, temporary refs, or one screenshot.

Skill Workshop can store that as Markdown. Source-inspected review prompt:

- The background review sees the conversation as evidence.
- It may call only `skill_workshop`.
- It is told not to capture one-off values, guesses, or unresolved failures.
- Authoring standards ask for success checks, fragile sequences, and decision rules.

Whether a computer-use transcript gives the review enough evidence is only partly supported:

- Tool names, arguments, and textual results can remain in the conversation.
- Native screenshots are model-visible and marked `media: { outbound: false }`. Trajectory export redacts images.
- A text-only review model cannot inspect omitted images.
- Temporary refs and coordinates may appear in the transcript. The review is not instructed specifically to rewrite a GUI trace into semantic labels.
- No compiler turns a CUA recording or human demonstration into a skill.

Human demonstrations remain unsupported. Agent traces and conversational corrections can enter the same Workshop lifecycle only after they appear as conversation evidence or an explicit `/learn` / foreground save. Demonstration capture cannot currently join that lifecycle.

Unsupported, explicitly:

- Human GUI demonstration recorder.
- Automatic trajectory-to-skill compiler.
- Cross-provider ref translation.
- Native visual-result schema with confidence and provenance.
- Multi-agent desktop lock on direct CUA MCP.

## 7. Progressive integration experiment

Prepared only. Do not execute until Condition A is complete and each later stage is separately approved. Keep personal applications closed. Use Control UI first. WhatsApp is stage J.

Start fixture: disposable `ProbeWindows` in `/Users/tom/localpilot-upstream/openclaw-computer-probe`. Ground truth remains in `EXPECTED.md`.

Subsequent real application: **TextEdit** with a disposable folder and synthetic `.txt` files. TextEdit is a real macOS app with labeled menus, dialogs, keyboard shortcuts, multiple windows, and ordinary save/open flows. It needs no personal documents. Calculator is too small for menus and files. System Settings and Mail are out of scope.

| Stage | Purpose | Smallest later approval needed | Current gate |
| --- | --- | --- | --- |
| A | Semantic observation through direct CUA MCP | Accessibility; expose the three read tools; `include_screenshot: false` | Blocked |
| B | Mouse and keyboard through one provider | Event Posting if required; expose a small input set for one provider | Blocked |
| C | Observe, act, verify in one provider | A plus B | Blocked |
| D | Semantic observation, then visual fallback | Screen Recording or a saved screenshot; `view_image` and a local vision route; do not change the primary model unless native `computer` is chosen | Blocked |
| E | Visual observation, then a safely grounded action | D plus same-provider action after rediscovery | Blocked |
| F | Interactive teaching of a complete ProbeWindows procedure | C, plus ordinary teaching; do not name `skill_workshop` unless a later script says so | Blocked |
| G | Persistent skill acquisition and verification | Inspect Workshop and memory after F | Blocked |
| H | Fresh-session execution with different input | New session; changed note text or receipt field | Blocked |
| I | Second authorized agent using a shared procedure | Operator-mediated skill share to Clawrence; still one desktop owner | Blocked |
| J | WhatsApp assignment, progress, clarification, correction, completion | After A–I records; keep `/stop` available | Blocked |

Passing A is not the objective. The objective is unfamiliar-software operation. ProbeWindows proves the loop. TextEdit is the first real-app integration test after that loop works.

## 8. Efficiency

Current context baseline: A-chat turn 1 used 8,791 actual input tokens, 20 injected tools, estimate 13,926, and 49 s inbound-to-reply. Desktop schemas, screenshots, and a second model would add to that surface. `OLLAMA_NUM_PARALLEL` is 1. Keep-alive is 5 minutes. The model is currently unloaded.

| Chain | Model calls | Tool calls | Schema overhead | Screenshots | Vision | Model switch | Memory | Latency sources | Batching / skill opportunity |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A semantic observe | 1 conversational call, plus later review if threshold met | 2–3 CUA reads | Three CUA schemas if injected; more if `get_window_state` default image is returned as an unusable image | 0 if screenshot-free | None | None | Text model only | MCP first connect; AX read | Skill can name app and expected labels |
| B input only | 1+ | One call per click/type unless batched | Input schemas | 0 if semantic | None | None | Text model | Per-action round trips | Direct MCP `run_steps` |
| C observe-act-verify | 1+ | Observe, act, reobserve; native follow-up may add a capture | Observation + input schemas | Peekaboo: at least one per window observe; native CUA follow-up often recaptures | Only if images are delivered to a vision model | Native `computer` currently requires vision session model | Screenshot tokens plus possible second model | Recapture and image encode | Same-provider refs within one observation |
| D semantic then vision | 2+ if `view_image` uses another model | Semantic read, capture, `view_image` | Adds `view_image` | 1 on demand | Required for fallback | Load vision model; unload risk on 16 GB | 4B plus VL is tight; 2B VL previously 3.4 GB | Model load and VL inference; prior VL ~60–80 s and failed | Cache labels; vision only on unlabeled UI |
| E vision then grounded act | 2+ | Vision, rediscover, act, verify | Same as D plus input | At least 1 | Required | Same as D | Same as D | Same as D plus action | Ground by label after vision, not by stale pixels |
| F–H teach and repeat | Several turns | Desktop loop plus later recall | Skills prompt already present | Depends on provider | Depends on chain | Avoid switching the conversational model | Skill files are cheap; transcripts grow | Teaching turns and later cold load | Semantic skill reduces rediscovery if it stores labels, not refs |
| I second agent | New session | Same as H | Shared skill text; still per-agent tool policy | Same | Same | Same | Two agents must not share the desktop concurrently | Session start | Operator-mediated share |
| J WhatsApp | Same as the desktop task | Same | Same | Same | Same | Same | Same | WhatsApp delivery; no `ask_user` wait | Short progress texts; `/stop` |

Condition B Tool Search remains the unapproved way to keep extra schemas out of greetings. It is not part of this inspection.

## 9. Capability-composition matrix

| Chain | Class | Evidence | Current state |
| --- | --- | --- | --- |
| Native Peekaboo observe-act-verify through `computer` | Existing native chain | Documented; source-inspected | Blocked: app down, node disconnected, permissions off, `computer` denied, text-only model |
| Native CUA observe-act-verify through `computer` | Existing native chain requiring provider selection | Documented; source-inspected | Blocked; provider unset, so Peekaboo remains default |
| Native CUA screenshot-free labeled `run_steps` | Existing native chain requiring CUA selection and vision session model | Documented; source-inspected | Blocked |
| Direct CUA MCP semantic observe with current text model | Chain requiring configuration | Documented MCP path; prior driver contract | Registered, not allowed, Accessibility off, untested live |
| Direct CUA MCP observe-act-verify with text model | Chain requiring configuration | Prior driver contract | Input tools filtered out |
| Native Peekaboo plus direct CUA MCP in one session | Documented coexistence of separate paths; needs orchestration | Documented four separate paths | Not exposed; refs incompatible |
| PeekabooBridge / `peekaboo` CLI | Documented independent Peekaboo surface | Documented | App not running; CLI previously absent |
| `view_image` plus `imageModel` after a saved screenshot | Existing chain requiring configuration | Documented; source-inspected `image-tool.ts` | `imageModel` unset; `view_image` excluded |
| MCP screenshot auto-described by `imageModel` | Missing functionality | Source-inspected image-block projection | Unsupported as an automatic chain |
| Specialist vision agent | Chain requiring configuration and profile change | Documented sub-agents | `sessions_spawn` excluded |
| Native provider fallback | Missing functionality | Documented no CUA-to-Peekaboo retry | Unsupported |
| Cross-provider ref reuse | Missing functionality | Source-inspected distinct ref formats | Unsupported; rediscover instead |
| Agent loop sequential tools, `/stop`, steer | Existing native chain | Documented | Available for text work; desktop tools denied |
| Native host lock and Take Control | Existing native chain | Source-inspected; documented | Unused; bypassed by direct MCP |
| Multi-agent concurrent desktop | Missing safe functionality on direct MCP | Prior source finding | Not enabled |
| Workshop skill from conversation | Existing native chain | Documented; invoice skill exists | GUI skill absent; review evidence for screenshots unresolved |
| Human demonstration to skill | Missing functionality | Prior survey; rechecked docs | Unsupported |
| Trajectory replay as a skill | Existing recording/replay, not a learned procedure | Documented CUA recording | Unavailable on Peekaboo; MCP recording filtered; not a skill compiler |

No composition chain in this table is end-to-end verified on this Mac.

## Smallest cooperation experiment

The smallest experiment that establishes actual cooperation among screen perception, mouse, keyboard, and procedural learning is **stage C followed by F–H on ProbeWindows**, after Condition A:

1. Semantically observe ProbeWindows.
2. Click `Confirm receipt` and type a disposable observer note.
3. Reobserve and verify `Clicks: 1` and the note.
4. Teach the procedure in ordinary language.
5. Confirm a persistent skill or an explicit teaching miss.
6. Repeat in a fresh session with a different note.

Stage A alone proves perception, not cooperation. Stage C without teaching proves operation, not learning. The full A–J sequence remains the progressive plan. TextEdit is the later real-app test.

None of those stages is approved or executed here.

## Unresolved questions

- Live screenshot-free CUA MCP observation with `qwen3:4b-instruct`.
- Whether a default CUA MCP screenshot would be omitted or rejected for the text-only model.
- Whether Skill Workshop review retains enough computer-use tool text, and no pixels, to write a semantic skill.
- TCC identity for Gateway-launched `cua-driver --direct`.
- `/stop` cancellation of an in-flight direct MCP click.
- Whether a later TextEdit workflow can stay semantic-first on this host.
- A-chat turn 2 context growth and warm-prefill remain unmeasured.

## What stayed unchanged

- No config edit, Tool Search, permission grant, CUA restore, model load or download, app relaunch, or assignment.
- Condition A is accepted as recorded. A-files failed. A-teach isolation failed. A-recall failed. Condition A findings are consolidated in `docs/research/openclaw-condition-a-consolidated-report.md`. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`.
- Recovered Molty, Clawrence, WhatsApp pairing, skills, and permission boundaries remain as recorded above.
