# OpenClaw interactive desktop access and efficient operation

**Status:** Investigation recorded 2026-12-27 America/New_York. No software was installed. No model was downloaded or loaded. No macOS permission was granted. No configuration was changed.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Config checksum remained `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`.  
**App:** `/Applications/OpenClaw.app` `2026.12.21`, connected attach-only. Bundled `cua-driver` is present at `/Applications/OpenClaw.app/Contents/Resources/cua-driver`.

This record covers OpenClaw only. It does not implement LocalPilot. Screen recording and continuous capture are outside the objective.

## Evidence labels

- **Documented:** installed OpenClaw docs.
- **Source-inspected:** research clone or installed app source.
- **Runtime-verified:** a command or node advertisement executed on this Mac during this investigation.
- **Blocked:** a grant, provider switch, or model change was withheld on purpose.
- **Prior:** earlier authorized evidence, labeled as such.

## Preserved state

Runtime-verified:

- Explore, eval, onboard, personal, and invoice-skill checksums unchanged.
- Gateway PID `26105` still listens on loopback `18792`.
- Native app remains connected to the explore Gateway.
- Node `MacBook Pro (4)` remains paired and connected.
- Node permissions remain Accessibility false, Screen Recording false, Event Posting false, Computer Control true.
- Node `computerUse` advertisement is Peekaboo: recording false, observations `image` and `accessibility`, no `run_steps`.
- `defaults read ai.openclaw.mac openclaw.computerControlProvider` is unset, so the source default Peekaboo applies.
- `computer.status` with `probe: false`: `configured: false`, `available: false`.
- Agent `computer` remains excluded by the minimal profile and `tools.deny`.
- Explore model remains text-only `ollama/qwen3:4b-instruct` with `"input": ["text"]`.
- `ollama show qwen3:4b-instruct`: capabilities `completion` and `tools`. No vision capability.
- `ollama ps` was empty. `qwen3-vl:2b` stayed unloaded.
- WhatsApp remained linked, connected, and healthy. Routing remains Molty only.
- Disposable `ProbeWindows` PID `70677` remained running.

## Objective

The useful loop is on-demand inspection, semantic action, mouse and keyboard fallback, verification, and reuse. Continuous screenshot capture is not the product.

## Provider comparison

| Question | Peekaboo, current provider | CUA, bundled but not selected | OpenClaw integration limit |
| --- | --- | --- | --- |
| Inspect current app state on demand | `list_apps`, `list_windows`, `get_window_state`, `get_accessibility_tree` | Same discovery actions, plus browser state | `computer` tool currently denied; text-only model would also omit it |
| Structured AX without a screenshot | `get_accessibility_tree` returns role, label, value, bounds. It does **not** issue `elementRef` | `get_window_state` with `includeScreenshot: false` returns labeled elements and `elementRef` | Peekaboo refuses `includeScreenshot: false` |
| Read labels, fields, menus, buttons, window contents | AX tree and window state. Menus via `invoke_menu` | Window tree, `tree_markdown` / `displayText`, menus | Model receives at most 200 elements from the agent tool |
| Semantic UI actions without coordinates | `elementRef` click, type, `set_value`, `invoke_menu`, after a window observation | Same element path, plus `run_steps` | Refs expire with the observation |
| Mouse and keyboard fallback | Screen coordinates, drag, mouse down/up, `hold_key` | Pixel fallback. No `hold_key`. Drag has no element target | Coordinates still need a current frame or observation |
| Visual observation only when needed | `get_window_state` always captures | Capture can be skipped when labels suffice | After a single window mutation, OpenClaw follow-up `get_window_state` omits `includeScreenshot: false`, so the default recapture happens |
| Verify without a full screenshot | Follow-up window observation includes an image | `run_steps` reobserves with `include_screenshot: false` | Single CUA actions still trigger the default follow-up capture |
| Batch familiar sequences | One action per call | `run_steps`, up to 64 labeled steps; stops before typing after a click | Peekaboo does not advertise `run_steps` |
| Reuse learned procedures | Skills can name labels and steps | Skills plus `run_steps` | Live `elementRef` values cannot be stored; skills must rediscover labels |

Peekaboo can read accessibility text without a screenshot. It cannot turn that screenshot-free tree into actionable `elementRef` values. Semantic Peekaboo clicks require `get_window_state`, and Peekaboo always attaches the window image to that observation.

CUA is the only inspected provider that can observe labeled controls, act on `elementRef`, batch those actions, and reobserve without an image. That path is implemented and currently unselected.

## Vision-model gate

OpenClaw still requires a vision-capable session model before any `computer` path is offered.

Source-inspected:

- `src/agents/openclaw-tools.ts` constructs `createComputerTool` only when `modelHasVision !== false`.
- `attempt-tool-prepare.ts` sets `modelHasVision` from `attempt.model.input?.includes("image") ?? false`.
- `loadPairedComputerUseAvailabilityForSurface` returns nothing when `modelHasVision === false`.
- Explore config records `qwen3:4b-instruct` as `"input": ["text"]`.

CUA screenshot-free labeled interaction is a provider capability. OpenClaw still withholds the whole `computer` tool from a text-only model. `agents.defaults.imageModel` can describe images for other tools. Prior research found no `imageModel` path on the `computer` tool.

`qwen3:4b-instruct` can call tools. It cannot operate any supported OpenClaw desktop-control path, because the tool-registration layer never exposes `computer` to a text-only session model. Accessibility data cannot substitute while that gate remains.

Direct `cua-driver mcp` is a separate documented path. It is not configured. Enabling it would be a later config change and was not done.

## On-demand observation versus capture

The node still advertises both `computer.act` and `screen.snapshot`. Source requires both before a computer-use descriptor is published.

macOS node admission for `computer.act` currently requires Accessibility, Event Posting, Screen Recording, and Computer Control. That admission check applies even when a later CUA call would skip the screenshot. Peekaboo `screen.snapshot` requires Screen Recording only.

This is an OpenClaw integration requirement. The CUA driver itself can return accessibility without an image. Runtime CUA observation was not executed.

## Skill acquisition and reuse

| Method | What it retains | Efficient later execution? | Supported now? |
| --- | --- | --- | --- |
| Natural-language teaching | Human instructions in `SKILL.md` | Yes, if the skill names stable labels and stop conditions | Yes |
| Procedural skills | Workshop or workspace skills loaded into later sessions | Yes, for task order and verification, not for live refs | Yes. Molty already has `invoice-processing` |
| Semantic UI action sequences | Labels, roles, `set_value`, menu paths | Yes, after rediscovering current `elementRef` values | Provider-supported; agent use blocked |
| Agent trajectory recording and replay | CUA records the agent's own tool turns | Replay is brittle when windows, refs, or layout change | CUA only; Peekaboo recording false; not human demonstration |
| Batched operations | `run_steps` in one call | Yes, for familiar labeled sequences | CUA only |
| Correction-driven skill updates | Workshop patch and version restore | Yes | Documented; `skill_workshop` available |
| Human demonstration learning | None found | Not available | Unsupported |

A saved skill should store window titles, control labels, field names, verification text, and mismatch stops. It should not store screenshot coordinates or expired `elementRef` values.

Agent trajectory recording is not a human demonstration recorder. Prior demonstration-learning survey still holds: no native path captures a person performing a desktop task and compiles that demonstration into a skill.

## Model investigation

Prior this-day evidence: `qwen3-vl:2b` failed structured visual observation of the disposable ProbeWindows. Both replies were empty. Thinking traces recovered many labels and did not emit a usable answer.

Semantic interaction can reduce later vision inference. It cannot eliminate the current OpenClaw vision-model registration requirement.

If a later approved test still needs screenshots, local alternatives remain un-downloaded:

| Candidate | Disk artifact, prior survey | Host fit | Notes |
| --- | --- | --- | --- |
| `qwen3-vl:2b` already on disk | 1.9 GB; loaded 3.4 GB in Phase 0B.6 | Fits, failed structured observation | Do not reuse as the first computer-use model without a new approved test |
| `qwen3-vl:4b` | About 2.5 GB plus 839 MB projector | Likely the next local size to consider | Unmeasured here |
| `qwen2.5vl:7b` | 6.0 GB | Tight on 16 GB with OpenClaw and macOS | OpenClaw vision docs use this as an example; untested here |
| `qwen3-vl:8b` | 6.2 GB | 8B-class load previously deferred | Unmeasured |
| `gemma3:4b` | 3.4 GB | Possible size fit | Tool-calling and GUI grounding unverified; Gemma terms |
| Text models on disk | `qwen3:4b-instruct`, `qwen3:4b`, Llama tags | Fit | No vision; cannot pass the `computer` gate |

No latency or tool-calling measurement was taken this turn. Download and switch still require approval.

## Practical recommendation

For supervised office-work testing, the most efficient supported approach is:

1. Keep WhatsApp as the human supervision channel for Molty.
2. Keep the current Peekaboo provider until a later approval switches it.
3. When testing is approved, select CUA, because it is already bundled and is the only path that can inspect labeled controls, act by `elementRef`, batch `run_steps`, and reobserve without a screenshot.
4. Use screenshots only when labels are missing, a control is unlabeled, or a semantic action is refused.
5. Teach and save skills as semantic procedures, then correct those skills after supervised runs.
6. Do not expect `qwen3:4b-instruct` to drive the desktop through OpenClaw. A later computer-use test still needs a vision-capable session model, even if most observations stay textual.
7. Do not download a larger vision model until the CUA semantic path has been tried with an approved vision-capable model.

Peekaboo remains useful for hold-key, drag, and multi-display fallback. It is the weaker default for efficient labeled office work because every actionable window observation currently includes an image, and OpenClaw then tends to capture again after each mutation.

## Testing posture

No permission, provider, model, or routing change was applied. Later supervised tests should still use disposable ProbeWindows and synthetic documents, keep personal applications closed, and leave WhatsApp as the supervision channel.

## Unexecuted checks

- CUA provider selection
- Any `computer` call
- Screenshot-free `get_window_state`
- `run_steps`
- Text-only model turn with `computer` exposed
- Larger vision-model download
