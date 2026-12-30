# OpenClaw multi-agent operation, conversation, and skill acquisition

**Status:** Investigation recorded 2026-12-27 America/New_York. No configuration, routing, permission, MCP, model, or skill change was made. No agent assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Config checksum remained `bb0ba4f48eedb471ecafd1f67d15aea01b17b4f617220e1d0245003d88444981`.  
**Assignment pack:** `docs/research/openclaw-multi-agent-assignment-pack.md`.

This record covers OpenClaw only. It does not implement LocalPilot. The objective is a multi-agent environment in which Molty, Clawrence, and later agents can acquire capabilities, learn procedures, communicate, and perform authorized work.

## Evidence labels

- **Documented:** installed OpenClaw docs.
- **Source-inspected:** research clone or installed runtime source.
- **Configured:** present in the current explore config or on-disk state.
- **Runtime-verified:** a command or status check executed on this Mac during this investigation.
- **Blocked:** a grant, routing change, permission expansion, or user-issued assignment was withheld on purpose.
- **Unsupported:** the inspected product surface does not provide the capability.

Prior runtime evidence is labeled **Prior**.

## Preserved state

Runtime-verified:

- Explore config checksum `bb0ba4f48eedb471ecafd1f67d15aea01b17b4f617220e1d0245003d88444981`.
- Invoice skill checksum `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7`.
- Eval, onboard, and personal config checksums remained `3aa2dc69…`, `a44c363e…`, and `127765e6…`.
- Gateway PID `26105` still listens on loopback `18792`.
- WhatsApp remained enabled, linked, connected, and healthy.
- Molty (`main`) still has one WhatsApp routing rule: `accountId=*`.
- Clawrence (`research`) still has zero routing rules.
- MCP servers remain `files` and `cua-driver`.
- `cua-driver` remains tool-filtered to `list_apps`, `list_windows`, and `get_window_state`.
- Native `computer`, `browser`, `exec`, and `message` remain denied.
- Node `MacBook Pro (4)` permissions remain Accessibility false, Screen Recording false, Event Posting false, Computer Control true.
- `ollama ps` was empty. No model was loaded.
- Disposable `ProbeWindows` PID `70677` remained running.
- No leftover `cua-driver` process remained after inspection.

Configured:

- WhatsApp `selfChatMode: true`, `groupPolicy: disabled`, `responsePrefix: "🦞 Molty: "`.
- `tools.profile: minimal`. `tools.fs.workspaceOnly: true`.
- Global `alsoAllow` lists filesystem, web, memory, skill, and `files__*` tools.
- Molty `alsoAllow` copies that global list and adds the three CUA read tools. Per-agent `alsoAllow` replaces the global list.
- Clawrence `tools.deny` includes `cua-driver__*`. Clawrence has no per-agent `alsoAllow`, so it inherits the global list.
- `messages`, ack reactions, status reactions, block streaming, and skill-workshop plugin config are unset, so product defaults apply.
- Skill Workshop for `main` is mode `auto` and lists `invoice-processing` with `uses=4`.
- Skill Workshop for `research` is mode `auto` and lists no learned skills.
- Personal skill library is empty. `openclaw skills library list --scope mine` returned `profileId: gateway-owner` and `entries: []`.
- Molty workspace has `USER.md` and `MEMORY.md`. Clawrence workspace has `USER.md` and no `MEMORY.md`.

## 1. Agent-independent capabilities

OpenClaw exposes shared capabilities as Gateway-global tools and MCP servers. Each agent then receives a filtered subset through profile, `alsoAllow`, and `deny`. Desktop, filesystem, web, and skill tools do not need a second copy of the infrastructure when a second agent should use them.

### Shared infrastructure versus per-agent assignment

Documented and source-inspected:

- `mcp.servers` is Gateway-global. See `docs/cli/mcp/registry.md`.
- `minimal` does not implicitly allow `bundle-mcp`. MCP tools appear only when `alsoAllow` lists the prefixed names. `coding` and `messaging` do allow `bundle-mcp`. See `docs/gateway/config-tools/tool-policy.md`.
- `src/agents/agent-tools.policy.ts` sets `profileAlsoAllow = agentTools?.alsoAllow ?? globalTools?.alsoAllow`. A per-agent list replaces the global list.
- Session MCP runtimes are keyed by `sessionId`. See `src/agents/agent-bundle-mcp-manager.ts`. Static stdio servers such as `files` and `cua-driver` are not requester-scoped. See `partitionMcpServersByConnectionScope` in `src/agents/mcp-connection-resolver.ts`.

Runtime-verified:

- `tools.effective` for `agent:main:main` listed configured MCP servers `cua-driver` and `files`, with notice `mcp-not-yet-connected`.
- `tools.effective` for `agent:research:main` listed only `files`.
- Both sessions currently preview the same core tools: `ls`, `read`, `write`, `edit`, `apply_patch`, `web_search`, `web_fetch`, `memory_search`, `memory_get`, `presence`, `session_status`, `gateway`, and `skill_workshop`.
- `skill_library` and `skills_read` are marked unavailable in the session preview: `Not included in the session preview`.
- `message`, `computer`, `browser`, `progress_card`, `ask_user`, `sessions_send`, and `sessions_spawn` are excluded by the `minimal` profile. `message` and `computer` are also denied.

Configured assignment already proves the intended pattern for read-only CUA: one `cua-driver` server, Molty allowed three tools, Clawrence denied `cua-driver__*`. The same pattern can later assign input tools to a selected agent without registering a second driver.

Runtime capability revocation is a config or policy change: remove a name from `alsoAllow`, add a deny, or shrink `toolFilter`. Live revocation during an already running turn was not executed.

### Capability matrix

| Capability | How OpenClaw exposes it | Current explore state | Label |
| --- | --- | --- | --- |
| Shared MCP registration | Gateway `mcp.servers` | `files` and `cua-driver` registered | Configured, runtime-verified |
| Per-agent MCP tools | `alsoAllow` / `deny` of prefixed names | Molty has three CUA read tools; Clawrence denied | Configured, runtime-verified at policy layer |
| Local filesystem | Native workspace tools plus `files` MCP | Workspace-only writes; probe directory read-only | Configured; live agent use this turn blocked |
| Document processing | Read tools plus skills | Invoice skill present for Molty | Configured; reuse this turn blocked pending user test |
| Web research | `web_search`, `web_fetch`, Parallel Free | Allowed | Configured; live search this turn not issued |
| Native desktop `computer` | Node computer-use, pairing, Take Control, `COMPUTER_HOST_BUSY` | Denied; text-only model; node Accessibility and Screen Recording false | Configured, blocked |
| Direct CUA MCP inspection | Ordinary MCP tools | Registered read-only for Molty | Configured; live Molty call blocked pending assignment and Accessibility |
| Direct CUA MCP mouse and keyboard | `click`, `set_value`, `type_text`, `press_key`, `hotkey` | Filtered out of OpenClaw exposure | Blocked pending approval |
| Runtime grant to a selected agent | Change that agent's `alsoAllow` / `deny` | Already used for CUA read tools | Configured |
| Native desktop ownership | Computer-use host lock | Applies only to native `computer` | Source-inspected; current path denied |

### Desktop ownership, concurrency, and interruption

Source-inspected:

- Native computer use serializes the physical computer. `src/plugins/computer-use-registration.ts` throws `COMPUTER_HOST_BUSY: another provider execution owns this computer` when a second execution id tries to act.
- Native docs also describe Take Control: human takeover pauses agent input; the agent may still observe.
- Direct CUA MCP is ordinary Gateway MCP. It does not enter `computer.act`, pairing for computer use, Take Control, or `COMPUTER_HOST_BUSY`. Prior investigation `docs/research/openclaw-direct-cua-mcp-investigation.md` recorded that distinction.

Documented:

- `/stop` aborts the active run. See `docs/tools/slash-commands.md`.
- MCP `AbortSignal` cancellation of an in-flight CUA click remains unverified. Prior record.

Runtime-verified this turn:

- A direct `cua-driver mcp --direct` process started from this investigation host, outside the Gateway.
- `check_permissions` with `prompt: false` reported Accessibility not granted.
- The same check reported Screen Recording granted, with `source.attribution: host` and responsible parent Python from this investigation shell.
- OpenClaw node status still reports Screen Recording false for `MacBook Pro (4)`.
- Therefore the host-attributed Screen Recording result does not prove that a Gateway-launched `cua-driver` has Screen Recording.

Implication for later tests:

- Assigning desktop tools to Molty or Clawrence does not require duplicating CUA.
- Two agents with CUA input tools could contend for the same mouse, keyboard, and foreground windows. Direct MCP currently has no inspected native ownership lock.
- Coordinated desktop access therefore needs an operator rule, a later native computer-use path, or a later verified lock. It is not available as a supported runtime test today.

Blocked:

- Accessibility grant.
- Screen Recording grant for the OpenClaw/Gateway path.
- Expansion of CUA `toolFilter` and `alsoAllow` to input tools.
- Any live desktop assignment.

## 2. Natural WhatsApp conversation

WhatsApp can carry assignments and replies. It is a linked-device chat channel with chunking, typing, optional reactions, and session queueing. It is not a token-streaming messenger, and it does not expose structured `ask_user` questions.

### Feature support

| Need | Current support | Layer | Label |
| --- | --- | --- | --- |
| Immediate acknowledgment | Typing during an automatic turn. Ack reaction exists but default scope is `group-mentions`, so self-chat DMs do not get it unless `messages.ackReactionScope` is changed. Status reactions are off unless enabled. | Configuration | Documented; current config unset, so defaults apply |
| Multiple short messages during one task | Block streaming can emit completed blocks as channel messages. Default `blockStreamingDefault` is `off`. WhatsApp has no preview-streaming row in `docs/concepts/streaming.md`. Long finals still chunk at `textChunkLimit` 4000. | Configuration and channel | Documented; current default is one final reply unless chunking is required |
| Streaming or block-streaming | No true token-delta streaming to channels. Block streaming is the channel path. WhatsApp preview edit streaming is not documented. | Channel | Documented |
| Typing indicators | WhatsApp shows typing while an automatic turn runs. Clients may not show it continuously. | Channel | Documented; live WhatsApp observation this turn not issued |
| Meaningful progress updates | With `message` denied, source guidance says commentary may be hidden and pending answers belong in the final response. `progress_card` is excluded by `minimal`, and WhatsApp has no documented preview card. | Tool policy and channel | Source-inspected, configured |
| Agent-initiated clarification | WhatsApp does not expose `ask_user`. The agent asks in an ordinary message. | Channel | Documented |
| Pause while waiting for a human answer | On WhatsApp the agent must end or finish the turn with a question. `ask_user` wait-and-continue is documented for Discord, Slack, Telegram, and WebChat only. | Channel | Documented; WhatsApp wait-inside-run unsupported |
| Continue after the answer | The human reply starts or steers the next turn in the same session. | Queue and session | Documented |
| Human correction during an active run | Default queue mode is `steer`. A second message from the same requester is injected into the active run. Steering does not abort an already running tool. | Queue | Documented; live steer this turn not issued |
| Cancellation | `/stop` aborts the current run. Plain-language `stop` is an ordinary message. | Command | Documented |
| Completion after asynchronous work | The turn-end WhatsApp reply is the completion notice. Later unsolicited messages need `message`, cron, or automations, all currently denied or unavailable. `USER.md` also forbids unsolicited outbound. | Tool policy and preference | Configured |
| Ordering, queueing, duplicate prevention | Inbound path is routing, dedupe, debounce, queue, run, outbound. Dedupe cache is keyed by agent, route, and message id for 20 minutes or 5000 entries. WhatsApp has no default inbound debounce unless configured. | Documented | Documented; live duplicate test not issued |

### Message-tool deny

Runtime-verified: `message` is excluded for both agents by `minimal` and `tools.deny`.

Source-inspected:

- WhatsApp DM dispatch leaves `sourceReplyDeliveryMode` unset, so DMs use automatic reply delivery. Group and channel chats are the paths that consult `message_tool_only`. See `extensions/whatsapp/src/auto-reply/monitor/inbound-dispatch.ts`.
- When `message` is unavailable and replies are not tool-only, system guidance says: reply normally in the final assistant message; OpenClaw delivers it through the active source conversation. See `src/auto-reply/source-reply-delivery-mode.ts`.
- When `message` is available, `message(action=send, final=false)` is the documented progress path, and a current-chat send counts as the reply.
- Agent-initiated messages to another chat, unsolicited follow-ups, and extra mid-turn WhatsApp bubbles are the uses that need `message` or block streaming. Ordinary replies do not.

Therefore the current deny blocks unsolicited and extra outbound `message` calls. It does not block automatic WhatsApp replies. Enabling conversational progress on WhatsApp has two later options, both requiring approval: turn on block streaming, or allow `message` for current-chat progress sends.

### Narration, Markdown, and status

Configured:

- Molty `USER.md` already prefers short WhatsApp replies that fit a phone screen, concise answers, and no unsolicited outbound.

Documented:

- WhatsApp `markdown.tables` defaults to `bullets`.
- Response prefix `🦞 Molty: ` is prepended to automatic replies.
- Channel messages have no token streaming, so lengthy model narration arrives as one or more completed WhatsApp texts.

Model behavior remains the main source of repetitive summaries. Config can shorten delivery; it cannot by itself make `qwen3:4b-instruct` omit a report. Live observation of current reply style is reserved for the user-issued tests.

## 3. Multi-agent communication

Documented:

- Each agent has its own workspace, `agentDir`, and SQLite session store. See `docs/concepts/multi-agent.md`.
- Bindings map a channel account, and optionally a peer, to one agent. See `docs/concepts/agent-bindings.md`.
- WhatsApp supports multiple accounts / phone numbers. Each `accountId` can route to its own agent.
- Direct chats collapse into the agent's main session key.
- Cross-agent session tools are on by default in product policy, but they are excluded here by `minimal`.
- `docs/concepts/multi-agent.md` describes coordinator teams and `sessions_spawn` delegation. That is optional team wiring, not a requirement that Molty remain dispatcher.

Runtime-verified:

- Molty session store has 10 sessions, including `agent:main:main`.
- Clawrence session store has `agent:research:main`.
- Identities are distinct: Molty `🦞 Molty`, Clawrence `🔎 Clawrence`.
- WhatsApp currently routes only to Molty. The human cannot address Clawrence on WhatsApp without a routing or account change.

| Pattern | Independent histories | Individually identifiable on WhatsApp | Current explore state |
| --- | --- | --- | --- |
| Separate Control UI chats | Yes | Not on WhatsApp | Available now without routing change |
| Separate WhatsApp accounts or bindings | Yes | Yes, if each account is bound to one agent | Blocked pending approval; only one WhatsApp account is linked |
| Explicit agent addressing in one self-chat | No routing effect by itself | Prefix would still say Molty | Unsupported as a router. Bindings do not inspect message text |
| Dispatcher agent | Possible later with spawn/send tools | Human still talks to one WhatsApp identity unless accounts differ | Blocked: session tools excluded; Clawrence `allowAgents` empty |
| Agent-to-agent delegation | Possible later | Internal | Blocked by current tool profile |
| Shared WhatsApp group | Documented if groups are enabled | Mention patterns can distinguish agents | Blocked: `groupPolicy: disabled` |

Molty and Clawrence already maintain independent histories. They are individually identifiable in the Control UI and in config. They are not both reachable from the current WhatsApp self-chat.

Do not change existing WhatsApp routing without approval. Test E can start on the Control UI. WhatsApp two-agent reachability needs a later approved binding or second account. If Clawrence is later bound to WhatsApp, the current account-wide prefix `🦞 Molty: ` would mislabel that agent unless the prefix is also changed.

## 4. Conversational teaching and procedural learning

OpenClaw learning is instruction and skill persistence. It is not model training, and it is not a compiler from human GUI demonstration to an executable procedure.

### Distinctions

| Kind | Where it lives | How it is created | Current state |
| --- | --- | --- | --- |
| Temporary instructions | Current session transcript | Ordinary conversation | Documented; live test reserved |
| Persistent preferences | `USER.md`, `MEMORY.md`, daily notes | Agent `write` plus `memory_search` / `memory_get` | Configured; Molty already has WhatsApp style directives |
| Reusable procedural skills | Workshop `SKILL.md` | Foreground `skill_workshop`, `/learn`, background review | Configured; Molty has `invoice-processing` |
| Corrections to existing skills | Workshop patch plus `.archive` versions | Agent patch, human undo/restore | Documented; invoice archive exists from earlier work |
| Agent-specific knowledge | Per-agent workspace and workshop folder | Default isolation | Runtime-verified: Clawrence has no invoice skill |
| Shared organizational knowledge | Managed skills, workspace skills copied by an operator, or personal library share | Operator or later library share | Documented; not currently used for invoice skill |

### Automatic learning without `/learn`

Documented in `docs/tools/skill-workshop.md` and `docs/tools/self-learning.md`:

- During a turn, the agent can save a lesson after hard multi-step work and patch a skill that misled it.
- Background review runs after 10 accumulated model iterations, then waits for idle time. Default mode is `auto`.
- `/learn` is an explicit request, not a requirement for every lesson.
- Facts and preferences belong in memory. Recurring task guidance belongs in skills.
- Learned skills belong to one agent and bypass skill allowlists.
- Every change saves the previous version first.
- Channel notices for background learning are off by default.

Runtime-verified:

- `openclaw skills workshop list --agent main` reports mode `auto` and `invoice-processing`.
- `openclaw skills workshop list --agent research` reports mode `auto` and no learned skills.
- `skill_workshop` is available to both agents in `tools.effective`.

Whether `qwen3:4b-instruct` actually writes a skill from ordinary conversation, without `/learn`, is unverified until the user issues tests F and G.

### Sharing between agents

Documented:

- Workshop skills are visible only to the owning agent.
- Docs say to publish a Workshop skill to the managed library when several agents need it.
- Managed / local skills under `<state-dir>/skills` are visible to all agents using that state.
- `openclaw skills install <dir> --global` installs for all local agents.
- Personal library sharing needs an authenticated Gateway profile. A shared token does not identify a person. Current library listing used `gateway-owner` and contained no entries.

Current invoice skill is Molty-only. Clawrence `skills list --agent research` did not show `invoice-processing`. Sharing remains an operator-mediated later step after the user approves it. Test I is prepared, not executed.

### Desktop traces and demonstration learning

Documented and prior:

- Session trajectory export records agent prompts, tool calls, and results. It is a debug bundle.
- CUA recording, when available on the native computer path, records agent action-tool turns. Replay re-invokes recorded arguments. Recording actions are unavailable through ordinary MCP.
- Direct CUA MCP currently exposes only three read tools, so there is no agent desktop execution trace to convert.
- `docs/research/demonstration-learning-survey.md` found no supported compiler from a human GUI demonstration to a reusable semantic procedure.

Unsupported or missing:

- Human demonstration capture as a learning source.
- Automatic conversion of successful desktop traces into Workshop skills.
- Validation that a learned desktop procedure is safe to share.

A later experiment could export a successful agent trajectory and ask the agent to write a skill from that transcript. That would still be instruction extraction, not demonstration learning. It was not run.

## 5. Practical tests

The assignment texts are in `docs/research/openclaw-multi-agent-assignment-pack.md`. The human issues them. This investigation did not send them to Molty or Clawrence.

| Test | Ready to issue now | Blocked by |
| --- | --- | --- |
| A. Natural WhatsApp back-and-forth | Yes, Molty WhatsApp | None for a short conversation |
| B. Multiple messages and progress | Yes, as an observation of current defaults | Block streaming off; `message` denied; `progress_card` unavailable |
| C. Clarification then continuation | Yes | WhatsApp has no `ask_user`; expect a plain-text question and a later reply |
| D. Mid-task correction and cancellation | Yes | `/stop` for cancel; ordinary correction uses default `steer` |
| E. Two distinct agents | Partially: Control UI chats | WhatsApp still Molty-only |
| F. Teach a procedure in ordinary conversation | Yes, Molty | Model may or may not persist without `/learn` |
| G. Verify persistence | Yes, after F, by operator inspection | None |
| H. Reuse in a fresh session | Yes, after G | None |
| I. Share with Clawrence | Prepared | Requires later operator share; not automatic |
| J. Desktop semantic inspection, mouse, keyboard | No | Accessibility false; input tools not exposed; native `computer` denied |
| K. Coordinated desktop access | No | Same as J, plus no inspected multi-agent desktop lock on direct MCP |

After each issued test, inspect WhatsApp or Control UI messages, session transcripts, tool calls, Workshop files, and state transitions. Do not treat an agent claim of completion as evidence.

## Not done

- No WhatsApp routing change.
- No tool-permission expansion.
- No Accessibility or Screen Recording grant.
- No new MCP registration.
- No model download or load.
- No agent assignment.
- No skill share to Clawrence.
- No live WhatsApp conversation test this turn.
- No live CUA call through Molty.

## Later approvals that would unlock blocked tests

These are proposals only. None were applied.

1. Grant Accessibility, and Screen Recording if screenshots are required, to the identity macOS actually attributes for Gateway-launched `cua-driver`. Recheck with a later read-only observation assignment.
2. Expand `cua-driver` `toolFilter` and Molty `alsoAllow` to a small semantic input set, still denying Clawrence, before mouse and keyboard tests.
3. For WhatsApp two-agent reachability, add a second WhatsApp account or a distinct binding, and give each agent its own response prefix.
4. For mid-turn WhatsApp progress, either enable block streaming or allow current-chat `message` sends. Keep unsolicited outbound denied.
5. For skill sharing, copy or publish the learned skill into a managed location Clawrence can load, then verify with `skills list --agent research`.
