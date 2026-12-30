# OpenClaw execution architecture after the supervised demonstration-and-reuse failure

**Status:** Accepted 2026-12-28 America/New_York. The supervised demonstration-and-reuse failure is preserved. These findings closed standalone OpenClaw computer-use research. LocalPilot Phase 1 later implemented the recommended thin execution controller. The Phase 1 report is `docs/research/phase-1-execution-controller-report.md`.  
**Parent result:** `docs/research/openclaw-supervised-teach-reuse-result.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/supervised-teach-reuse-prep-20261228/run/`  
**Runtime:** OpenClaw `2026.12.21`, git SHA `4378512`, `/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/openclaw`  
**Research clone:** `/Users/tom/localpilot-upstream/openclaw` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Readable TypeScript is cited from that clone only where the installed `2026.12.21` dist contains the same mechanism.  
**Ollama:** `0.22.0`  
**Config checksum after restoration:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

## Evidence labels

- **Runtime-verified:** preserved assignment transcript, trajectory, prompt report, independent postflight, restored config checksum, lease absence, and Ollama `/api/ps`.
- **Source-inspected:** installed OpenClaw `2026.12.21` dist and docs; research-clone Ollama and incomplete-turn sources; installed Ollama `0.22.0` binary tags.
- **Documented:** installed OpenClaw docs for goals, progress cards, skills, Workboard, standing intents, Ollama, and local-model `tool_choice`.
- **Unverified:** whether a later Goal, progress-card, or `tool_choice` path would change this model's live behavior. Those paths were not executed.

## Accepted failure

The taught live assignment remains a failure. Preconditions passed. Molty replied `Checking the Calculator first.` Stop reason was `stop`. Output tokens were 6. `assistantTurns` was 1. `successfulToolNames` was empty. Calculator remained `\u200e0`. `calc-note.txt` remained empty. The run status was `ok` / `completed`.

That outcome matches the earlier offline teaching gap in which some follow-up cells described the next desktop step and made no structured call.

## How OpenClaw distinguishes conversation from task execution

OpenClaw treats a structured tool call as actionable work and a visible assistant text with stop reason `stop` as a completed turn.

On the assignment turn, the trajectory recorded assistant content `Checking the Calculator first.` with `stopReason: "stop"`. The session then ended with `finalStatus: "success"`. No `desktop__observe` or `desktop__act` call ran.

The live system prompt already contained:

- Tool Call Style: `Before each tool batch, tell the user in one short sentence what you are doing next (e.g. "Checking the config first.")`.
- Injected `AGENTS.md`: `If a request needs a tool, call it in this turn. Do not stop after saying you will.`

Those instructions did not keep the turn open. The model produced the announcement sentence and stopped.

Installed incomplete-turn recovery retries a turn only in narrower cases. In `dist/tool-terminal-outcome-DM2qG5vy.mjs`, recovery for a missing tool call requires `stopReason === "toolUse"` and no settled tool call. A visible `stop` reply with positive output tokens returns no retry. The assignment therefore ended after one assistant turn.

Text-tool-call recovery also did not apply. The reply was ordinary prose, not tool-call JSON or markup.

## Existing modes that can require a structured action

No currently supported OpenClaw mode on this Ollama path requires a structured desktop action after a visible prose stop.

| Mechanism | What it does | Why it did not and would not by itself fix this failure |
| --- | --- | --- |
| Default embedded runner | Continues only after a structured tool call | A visible `stop` ends the turn |
| `strict-agentic` | Plan tracking and non-visible turn recovery | Source and schema help limit it to supported OpenAI/OpenAI Codex GPT-5-family runs. Setting it on Ollama/`qwen3:4b-instruct` is documented as inert |
| Incomplete-turn retry | Recovers empty, reasoning-only, text-tool-call, or `toolUse` without a call | The assignment stop reason was `stop`, the reply was visible, and output tokens were 6 |
| Tool Call Style and `AGENTS.md` | Prompt the model to announce, then call | Runtime-verified insufficient on this assignment |

`strict-agentic` also does not independently verify Calculator or TextEdit state.

## Ollama constrained action selection

The live provider path is native Ollama `/api/chat` with `api: "ollama"`. Installed docs warn that the OpenAI-compatible `/v1` URL breaks tool calling.

Installed `dist/stream.runtime-By8u-4s1.mjs` builds the native chat request with `messages`, `stream`, `tools` when present, `options`, and top-level `keep_alive` / `truncate` / `shift`. That builder contains no `tool_choice` or `toolChoice` field. Research-clone `extensions/ollama/src/stream.runtime.ts` has the same request shape.

OpenClaw does map `toolChoice` / `tool_choice` in the Ollama tool-name alias wrapper. That mapping rewrites names if a payload already contains those fields. It does not add a required tool choice to the native request.

Installed local-model docs describe `params.extra_body.tool_choice: "required"` for OpenAI-compatible local proxies. Ollama advanced docs say tool calling is not reliable in legacy `openai-completions` mode. The live config uses native `api: "ollama"`.

Installed Ollama `0.22.0` binary inspection found native API tags including `Tools.json:"tools,omitempty"` and `Think.json:"think,omitempty"`. `ToolChoice` / `tool_choice` tags appear beside OpenAI `ChatCompletionRequest` types. No live `/api/chat` request was sent for this inspection. Whether Ollama `0.22.0` would honor a required tool choice on native `/api/chat` for `qwen3:4b-instruct` remains unverified.

Even a later verified required tool call would still leave action selection, multi-step supervision, and completion claims to the model.

## Workflow runners, skills, and task-state controllers

OpenClaw has task and guidance surfaces. None of them is a desktop workflow controller that independently verifies application state.

- **Skills / Skill Workshop:** Markdown instructions that teach the model how to use tools. Persistence of a skill is not execution. The assignment prompt report recorded skill `promptChars` 0. The restricted trial denied `skill_workshop`, `skills_read`, and `skills_search`. The demonstration lived in conversation text, not as a saved skill.
- **`progress_card`:** a model-maintained plan and status card. An unfinished checklist can queue one follow-up after a normal answer. That follow-up is skipped for `openclaw agent` runs, does not guarantee completion, and was not on the two-tool assignment surface.
- **Goals:** durable session objectives. After a normal turn, OpenClaw can queue a hidden nudge to continue. No nudge follows an automatic turn that called no tools. The model marks a goal complete. Goal tools were not on the assignment surface. Goal continuation is additional model turns, not independent desktop verification.
- **Workboard:** optional Kanban dispatch of agent runs. Card workers can mark complete or blocked. It does not observe Calculator or TextEdit.
- **Standing intents:** event-conditioned future instructions. They are not a current-task executor.

Cua `run_steps` remains a possible later execution primitive, recorded earlier in `docs/research/openclaw-executable-procedures-and-demonstration-learning.md`. It was not exposed to Molty on this trial and is not an OpenClaw taught-workflow controller.

## Resume without uncontrolled retries or fabricated completion

OpenClaw can resume an unfinished session with a later user or Gateway turn. That is conversation continuation, not a bounded desktop task controller.

The preserved A1-F same-session follow-up already showed the failure mode: a later turn made no tool call and repeated an unverified completion claim. Goals and unfinished progress cards can also queue automatic follow-up turns. Those mechanisms rely on the model to continue and to declare completion.

A safe resume therefore needs an external record of task state: what was independently observed, which mutation is unresolved, and whether the assignment remains incomplete. OpenClaw session history alone did not provide that on the failed assignment. The assignment ended as a successful visible reply.

## Learned procedures without hardcoded application solutions

Learned procedures can guide desktop execution as Markdown skills or demonstration text. They cannot currently execute themselves.

The supervised demonstration already described observe, click current Calculator rows, reobserve, write TextEdit, and verify. The live model still stopped after an intent sentence. A skill would be interpreted again by the same model on every run.

Hardcoding Calculator button sequences would violate the taught-workflow objective. A later LocalPilot controller should keep procedures as guidance: required observations, allowed applications, verification checks, and stop conditions. The model can still choose the next structured `desktop__observe` or `desktop__act` call. The controller, not the skill text, should decide whether the task is complete.

## OpenClaw versus a LocalPilot execution controller

**Already supported by OpenClaw on this Mac, subject to policy:**

- Native Ollama tool schemas and structured tool-call continuation
- Prompt, `AGENTS.md`, and demonstration text as guidance
- Markdown skills and Skill Workshop persistence
- Session history and later user-turn continuation
- Goals, progress cards, Workboard, and standing intents as general task/status surfaces
- Incomplete-turn recovery for empty, text-tool-call, and `toolUse`-without-call cases

**Would require a custom LocalPilot execution controller:**

- Treat a desktop assignment as incomplete until independent application and file checks pass
- Refuse to accept a prose-only `stop` as completion of an unfinished desktop task
- Require or elicit a structured next action, then stop after a bounded continuation if no action occurs
- Record unresolved mutations and resume from observed state rather than from the model's last claim
- Keep learned procedures as guidance rather than as hardcoded Calculator or TextEdit scripts
- Enforce lease, allowlist, and approval outside the model

## Architectural recommendation

The simplest credible path is a thin LocalPilot execution controller around the existing OpenClaw chat and desktop-tool runtime.

Keep `qwen3:4b-instruct`, native Ollama tool calling, the current desktop adapter, and learned procedures as Markdown or demonstration guidance. Do not switch to OpenAI-compatible Ollama, do not rely on `strict-agentic`, and do not use Goals, progress cards, or Workboard as the desktop supervisor.

The controller should:

1. Start a desktop task only with explicit preconditions, lease, and allowed tools.
2. Treat a visible prose stop with no structured tool call as incomplete.
3. Permit at most one bounded continuation that asks for the next structured action.
4. Independently observe Calculator, TextEdit, and disk before any completion claim.
5. Stop and report incomplete rather than retrying without bound.

These findings were later accepted. LocalPilot Phase 1 implemented the recommended controller foundation. Skill persistence, another live trial, and a new model comparison remain unauthorized.

## What this record does not authorize

- A follow-up turn on the teaching session
- Another supervised trial, Phase 2 unguided live trial, skill persistence, adapter change, model download, Peekaboo connection, screenshot, or LocalPilot implementation
