# OpenClaw human-operator substitution and skill acquisition

**Status:** Investigation recorded 2026-12-27 America/New_York. No macOS permission was granted. Agent `computer` tools remain denied. Explore model remains `ollama/qwen3:4b-instruct`. WhatsApp routing was not changed. A–J agent assignments were not executed.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Runtime `/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/openclaw`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID `26105`. Config checksum remained `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`.  
**App:** `/Applications/OpenClaw.app` `2026.12.21`, attach-only to `ws://127.0.0.1:18792`.

This record covers OpenClaw only. It does not implement LocalPilot. It does not complete Molty or Clawrence assignments.

## Evidence labels

- **Documented:** installed OpenClaw docs.
- **Source-inspected:** research clone or installed app source.
- **Runtime-verified:** a command, screenshot, or model call executed on this Mac during this investigation.
- **Blocked:** a required grant, policy change, or model switch was withheld on purpose.
- **Unsupported:** inspected product surfaces do not provide the requested behavior.
- **Prior:** earlier authorized evidence, labeled as such and not re-executed.

## Preserved state

Runtime-verified:

- Explore, eval, onboard, personal, and invoice-skill checksums unchanged.
- Gateway still listens only on loopback `18792`.
- Native app remains connected to the explore Gateway.
- Node `MacBook Pro (4)` remains paired and connected. Device ID `e7cf290eb170c7dd1651c16e7fa5604ce60ba38fd7907bef9605d27e8cb79da2`.
- Node perms remain `accessibility=no`, `screenRecording=no`, `eventPosting=no`, `computerControl=yes`.
- `computer.status` with `probe: false`: `configured: false`, `available: false`.
- `tools.profile` remains `minimal`. `workspaceOnly` remains true. Deny list still includes `computer`, `nodes`, `message`, `browser`, `exec`, `automations`, and `cron`.
- Agents remain Molty (`main`, WhatsApp `*`) and Clawrence (`research`, 0 routing rules). Clawrence `subagents.allowAgents` remains `[]`.
- MCP `files` remains read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe`.
- Invoice skill checksum remained `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7`.
- Disposable `ProbeWindows` PID `70677` remained running. Investigator screenshots of those two windows were captured outside OpenClaw.
- After the bounded vision check, `ollama ps` was empty and `qwen3-vl:2b` was stopped.
- WhatsApp default remained configured, linked, running, connected, and healthy.

## Capability inventory

| Capability | Product surface | Current explore state | Evidence |
| --- | --- | --- | --- |
| Screen observation | `computer` `screenshot` via `screen.snapshot` | Blocked: Screen Recording ungranted; `computer` denied; text-only model | Documented; runtime blocked |
| Mouse move, click, drag, scroll, select | Peekaboo V1 pointer actions | Blocked | Source-inspected descriptor |
| Keyboard type, key, hold, shortcuts | `type`, `key`, `hold_key` | Blocked | Source-inspected |
| App and window switching | `list_apps`, `list_windows`, `launch_app`, `bring_to_front`, `kill_app` | Blocked | Source-inspected Peekaboo actions |
| Semantic accessibility | `get_accessibility_tree`, `get_window_state`, `set_value`, `invoke_menu`, `elementRef` | Blocked. Investigator `osascript` AX dump also failed without assistive access | Documented; runtime blocked |
| Post-action verification | Input returns a fresh screenshot or "screen unchanged"; docs say check the visible change | Blocked | Documented |
| Recovery from unexpected UI | Model re-observes; no native GUI recovery planner | Unexecuted | Documented loop is observe-act-observe |
| Human interruption | Desktop **Take control**; WhatsApp `/stop`; disable Computer Control; deny `computer.act`; lock Mac | `/stop` documented; WhatsApp `/stop` not runtime-tested this turn | Documented |
| Combined operation | One `computer` tool covering observe, pointer, keyboard, windows | Implemented in product; not enabled here | Documented and source-inspected |
| WhatsApp task assignment | Inbound message to bound agent | Ready for Molty only | Runtime config |
| Progress and completion | Ordinary WhatsApp replies; typing indicator during a turn | Ready for Molty replies. Screenshots never enter chat | Documented |
| Clarification / approval | WhatsApp has no `ask_user`; agent asks in plain text. Exec/plugin approvals can use reactions | `ask_user` excluded by minimal profile. Computer actions have no per-action confirmation after pairing | Documented |
| Interrupt ongoing desktop work | `/stop` aborts the run. Default queue mode is `steer`, so a later message can enter the active run | Not runtime-tested | Documented |
| Long-running work after chat turn | Agent loop continues until the run ends. Computer use is inside the agent run | Unexecuted | Documented |
| Individually address agents | Bindings map a conversation to one agent | Only Molty is bound. Clawrence is not addressable on WhatsApp | Runtime config |
| Molty delegates to Clawrence | `sessions_spawn` / `sessions_send` / `allowAgents` | Both tools excluded by minimal profile. Main has no `allowAgents`, so the default is self-only. Clawrence allowlist is empty | Runtime policy |
| Share results between agents | Separate workspaces; learned skills are per agent | Unconfigured | Documented |
| Shared-desktop lock | `COMPUTER_HOST_BUSY` when another execution owns the computer | Unexecuted. One Mac, one interactive desktop | Source-inspected |
| Learn from natural-language instruction | `SKILL.md`, `/learn`, Skill Workshop | Available. Invoice skill already exists from earlier work | Runtime artifact |
| Observe a human desktop demonstration | None found | Unsupported | Source and docs search |
| Capture human mouse and keyboard | None found. CUA recording records agent actions | Unsupported on Peekaboo (`recording: false`). CUA is not the current provider | Source-inspected |
| Convert demonstration to procedure | None found | Unsupported | Docs and source absence |
| Save computer-use workflow as skill | Workshop can save instructions after work | Available in principle; not executed for GUI work | Documented |
| Revise skill from correction | Workshop patch and version restore | Available. Default autonomous mode is `auto` unless overridden; explore config does not set workshop mode | Documented default |
| Automatic skill retrieval | Learned skills always visible to that agent. `skills_search` excluded by minimal. `skill_library` not in session preview | Partial | Runtime tool policy |
| Generalize to new documents | Depends on skill text plus model | Unexecuted | Plan only |
| Recover from layout change | Re-observe; Peekaboo always requires an image | Unexecuted | Documented |
| `run_steps` batching | CUA only | Unavailable on current Peekaboo provider | Documented; source shows Peekaboo has no `run_steps` |
| Deterministic automation | `automations` and `cron` | Denied | Runtime config |
| Local VL computer operation | Vision model plus `computer` | `qwen3-vl:2b` failed bounded structured observation | Runtime-verified this turn |

## Architectural findings

### Integrated computer operation

OpenClaw implements combined desktop operation as one `computer` tool. Observation uses `screen.snapshot`. Input uses `computer.act`. The current Mac provider is Peekaboo. Its advertised actions cover screenshot, pointer, keyboard, window listing, accessibility tree, launch, focus, `set_value`, and `invoke_menu`. Peekaboo requires an image on every observation. Coordinates must use the current `frameId`. After input, the tool returns a new screenshot or reports that the screen is unchanged. Screenshots go to the model and are not posted to chat.

CUA adds browser actions, `run_steps`, and recording/replay. Those extras are not on the current Peekaboo path.

Once pairing, tool exposure, and macOS grants exist, `computer.act` stays available with no expiry and no per-action confirmation. That is the opposite of the current staged research posture.

Human takeover in the Desktop panel pauses agent input. The agent can still observe. Resume uses `take_control`. Capture and input require an unlocked desktop.

### WhatsApp supervision

WhatsApp can be the assignment and reply channel for Molty. The current binding sends every WhatsApp conversation to `main`. The configured prefix is `🦞 Molty: `. Clawrence has a separate workspace and no channel binding, so the human cannot currently address Clawrence on WhatsApp.

Text commands work on WhatsApp. `/stop` is documented to abort the current run. Plain language such as `stop` is an ordinary message. Default inbound queue mode is `steer`, so a second WhatsApp message during a run is injected into the active runtime rather than waiting for a later turn. That can redirect work. It is not the same as an abort.

WhatsApp does not expose `ask_user`. The agent must ask in ordinary text. Computer use itself does not prompt per click. Exec and plugin approvals can use WhatsApp reactions, but those paths are not the computer-use confirmation path.

A turn can keep running after the human has sent the assignment. Typing indicators show while the automatic turn runs. When the turn ends, the WhatsApp reply is the completion or error report unless a later wake is configured. `message` is denied, so unsolicited outbound from another session is blocked. Sub-agent announce-back is also unavailable under the current minimal profile.

Supported multi-agent routing exists in product docs: separate bindings, separate accounts, or `sessions_spawn` to another `agentId`. None of that is configured for Clawrence. Even if spawn were allowed, Molty cannot currently target Clawrence because `allowAgents` is unset on `main` and empty on `research`.

### Learning lifecycle

OpenClaw can persist procedures as Markdown skills. Sources include conversation, files, URLs, `/learn`, Control UI history learning, foreground Workshop writes, and a background review after 10 iterations. Human corrections can patch a learned skill. Later sessions can load that skill. This is instruction and procedural memory. It does not update model weights.

No inspected surface records a human performing a desktop task, captures the human mouse and keyboard stream, binds those events to intent, and compiles a reusable procedure. CUA recording, when selected, records the agent's own computer-tool turns. Driver docs say replay re-invokes recorded arguments and is not a semantic planner. Peekaboo advertises `recording: false`. Session trajectory export is a debug bundle.

Native learning-by-demonstration is missing. Stage E of the benchmark therefore uses instruction.

### Repeated execution

Mechanisms that can reduce rediscovery:

- Learned skills, if the agent actually loads and follows them.
- Memory files for facts, not for click traces.
- Peekaboo `elementRef` and `set_value`, which avoid some coordinate clicks after Accessibility is granted.
- CUA `run_steps` and `includeScreenshot: false`, unavailable on Peekaboo.
- CUA trajectory replay, which still needs the original layout.

Mechanisms that currently add cost:

- Peekaboo requires a screenshot on every observation.
- Each pointer or key action is a separate tool call.
- The current 2B vision model spent about a minute per screenshot and emitted no answer.
- `skills_search` is excluded by the minimal profile, so retrieval depends on prompt-visible skills and ordinary reads.

Automations and cron could repeat a known workflow without a chat turn. They are denied and were not enabled.

A successful desktop action trace does not currently become a Workshop skill by itself. The agent would have to write instructions from the conversation.

### Local model suitability

Explore agents remain on text-only `qwen3:4b-instruct`, which cannot drive computer use.

This turn loaded existing `qwen3-vl:2b` only for a direct Ollama check against investigator screenshots of the two disposable ProbeWindows. OpenClaw's model was not switched. `num_ctx` was 8192 and `num_predict` was 4096. `think: false` did not disable thinking.

| Window | Seconds | Content | Thinking | Required strings in content | Verdict |
| --- | --- | --- | --- | --- | --- |
| Probe 1 | 78.7 | empty, `done_reason=length` | 16077 chars | 0 / 13 | fail |
| Probe 2 | 61.0 | empty, `done_reason=length` | 15120 chars | 0 / 8 | fail |

Thinking traces recovered most visible labels, including `WR-4419` and `$186.40`, and all second-window codes. Window 1 thinking never named `OPENCLAW COMPUTER PROBE`. Thinking also considered guessing Confirm-receipt coordinates as `(100, 200)` after stating that pixel positions were unknown. Thinking is not an answer. No coordinate was emitted in content.

Free memory fell from 59% to 30% during the check. The model was unloaded afterward.

Prior Phase 0B.6 already found unreliable structured screenshot understanding and coordinate grounding on different disposable screens. This turn repeats that failure on the native probe windows.

`qwen3-vl:2b` can sometimes OCR a disposable window inside a thinking trace. It did not produce usable structured observation, and it did not demonstrate computer operation. Semantic accessibility could reduce the coordinate burden later, but that path is blocked and was not available to this model check.

No other vision model is on disk. `qwen3:4b-instruct`, `qwen3:4b`, `llama3.1:8b`, `llama3.2:3b`, and `llama3.2:1b` are text models. An alternative vision model would be necessary for reliable operator substitution, and it must not be downloaded or selected without approval. Apple M2 Pro with 16 GB unified memory remains the constraint.

### Security and supervision

`tools.fs.workspaceOnly` restricts `read`, `write`, `edit`, and `apply_patch`. It does not sandbox the desktop. After computer use is enabled, the agent can operate any unlocked application the logged-in user can operate, including Finder save dialogs, TextEdit, Mail, and browsers. That is an application-level bypass of the file-tool boundary.

The node already advertises `computer.act`. Agent policy currently denies `computer` and `nodes`. macOS Screen Recording, Accessibility, and Event Posting remain ungranted. Those three layers are the present isolation.

There is no separate agent desktop on this Mac. Peekaboo and CUA drive the interactive user session. Isolation from personal applications is operational: close personal windows, keep only disposable apps visible, and stay present to take control.

Two agents cannot safely share this desktop. Source throws `COMPUTER_HOST_BUSY` when another execution owns the computer. Even with that lock, both agents would see and affect the same mouse, keyboard, focused window, and clipboard if they took turns. Clawrence currently cannot receive WhatsApp work, which is the present coordination limit.

Screen content is untrusted and can carry prompt injection. Personal data, real accounts, external communications, and destructive operations remain outside the test scope.

## Missing features

1. Native human demonstration capture and demonstration-to-skill compilation.
2. A Peekaboo recording or `run_steps` path equivalent to CUA.
3. Per-action computer-use confirmation after pairing.
4. WhatsApp `ask_user` structured questions.
5. Current WhatsApp addressing of Clawrence.
6. Current Molty-to-Clawrence delegation tools and allowlist.
7. A vision model on this host that emits reliable structured observation and grounding.
8. Desktop isolation from personal applications beyond operational supervision.
9. Automatic conversion of successful computer-use traces into reusable skills.
10. Runtime proof that a saved GUI skill reduces later tool calls. That proof waits on the A–J runs.

## Concrete testing plan

Prepared fixtures live in `/Users/tom/localpilot-upstream/openclaw-computer-probe/benchmark/`. The human operator runs every stage. Stages remain unexecuted.

Keep the current staged gates:

1. Observation only: grant Screen Recording; keep Accessibility and Event Posting off; expose screenshot only after a later approval.
2. Input: grant Accessibility and Event Posting; expose the rest of `computer`.
3. Vision model: switch the test agent only after a later approval. The current 2B check failed.
4. WhatsApp stage J only after A–I have records.
5. Multi-agent routing and delegation only after a separate approval.

Then run A–J as written in `benchmark/PLAN.md`:

- A observe ProbeWindows
- B click, type, verify
- C combined mouse, keyboard, and screen
- D TextEdit plus ProbeWindows office workflow on set A
- E teach by instruction
- F save `office-probe-workflow`
- G repeat set B in a fresh session
- H mismatch stop and skill correction
- I independent repeat of the corrected workflow
- J WhatsApp initiation and `/stop`

Record tool calls, screenshots, state transitions, accuracy, elapsed time, tokens, human interventions, and skill artifacts in `benchmark/RECORDING.md`.

Do not complete those assignments on the agent's behalf.

## Evidence files

- Investigator screenshots: `docs/research/operator-substitution-evidence/screenshots/`
- Vision raw results and score: `docs/research/operator-substitution-evidence/vl/`
- AX dump failure: `docs/research/operator-substitution-evidence/ax-probe.txt`
