# OpenClaw runtime test matrix

**Status:** Phase 0B.1 bring-up, Phase 0B.2 local text inference, and Phase 0B.3 model comparison and bounded tool calling executed. Phase 0B.4 capability research is recorded. Later runtime rows remain untested.  
**Target:** OpenClaw `v2026.12.21` at commit `65b513ad40242d1357f02104f3d2a30d1681f6d6`.

Phase 0B.1 executed isolated bring-up. Phase 0B.2 executed genuine `llama3.2:1b` text inference, operator chat, resource measurement, network observation, and an Ollama-unavailable failure test. Phase 0B.3 compared `llama3.2:1b` and `llama3.2:3b`, traced prompt and tool injection, and executed bounded tool-calling experiments. Phase 0B.4 recorded capability research and a real-work benchmark specification. Later capability experiments still need separate approval.

## Status labels

- Not tested
- Blocked
- Failed
- Partially verified
- Runtime verified

## Matrix

| ID | Area | Experiment | Isolation constraints | Success observation | Current status |
| --- | --- | --- | --- | --- | --- |
| RT-01 | Bring-up | Install pinned package into dedicated prefix | Dedicated Node, no global install, no daemon | Installed version reports `2026.12.21` | Runtime verified |
| RT-02 | Bring-up | Start Gateway foreground on loopback | Dedicated state, port 18791, token auth | Listener is loopback only | Runtime verified |
| RT-03 | Bring-up | Health and readiness endpoints | No public bind | Documented endpoints respond as specified | Runtime verified |
| RT-04 | Bring-up | Unauthorized request rejection | Token required | Missing/wrong token fails where auth is required | Runtime verified |
| RT-05 | Bring-up | Dashboard inspection | Loopback, evaluation token only | Control UI loads and shows isolated config | Runtime verified |
| RT-06 | Bring-up | Shutdown and restart | Foreground only | Port closes, then returns after restart | Runtime verified |
| RT-07 | Local inference | Small local-model smoke test | No cloud fallback; reuse approved on-disk model | Local completion succeeds through the configured provider | Runtime verified |
| RT-08 | Local inference | Tool-capable local model | Same as RT-07; no production data | Model emits a structured tool call that the Gateway records | Partially verified |
| RT-09 | Tool calling | Harmless workspace-only tool | Filesystem limited to evaluation workspace; exec denied unless the test requires a reviewed exception | Tool runs inside the workspace and is denied outside it | Partially verified |
| RT-10 | Browser | Disposable browser observation | No personal browser profile; no production sites | Managed browser opens an evaluation page and returns an observation | Not tested |
| RT-11 | Screenshot | Native screenshot observation | No privileged grant until approved; no private desktop capture stored in git | On-demand screenshot path works or fails with a recorded permission error | Not tested |
| RT-12 | Desktop input | Mouse and keyboard interaction | Dedicated disposable app or fixture; consequential actions blocked | Input reaches only the fixture | Not tested |
| RT-13 | Memory | Write and recall evaluation notes | Dedicated workspace/state only | Memory persists across Gateway restart and stays inside evaluation state | Not tested |
| RT-14 | Skill Workshop | Create and apply a skill file | Evaluation workspace only | Skill is listed and used on a later turn | Not tested |
| RT-15 | Procedure retention | Repeat a documented procedure after restart | No production apps | Procedure instructions remain available; execution quality recorded separately | Not tested |
| RT-16 | Supervised corrections | Human correction stored and reused | Evaluation task only | Correction is retained and visible in later context or skill state | Not tested |
| RT-17 | Autonomous execution | Bounded autonomous task | Approval gate outside the model; no unrestricted shell | Task stops at the configured boundary or completes the fixture | Not tested |
| RT-18 | Messaging | Channel plugin load without login | No real accounts | Plugin presence and disabled-channel behavior recorded | Partially verified |
| RT-19 | Messaging | Pairing rejection path | Fake or local fixture only | Unknown sender does not gain access | Not tested |
| RT-20 | LAN deployment | Bind and auth on a private interface | Separate approval; no public exposure; no hardcoded product address | LAN listener requires auth; loopback experiment remains the 0B.1 baseline | Not tested |
| RT-21 | Security | Isolation regression | Confirm no writes to `~/.openclaw` or personal profiles | Evaluation paths only | Runtime verified |
| RT-22 | Security | Cloud-credential absence | Sanitized environment | Gateway does not select an ambient cloud provider | Partially verified |
| RT-23 | Failure recovery | Invalid config and restart | Dedicated config copy | Documented recovery path succeeds or the failure is recorded | Not tested |
| RT-24 | Failure recovery | Port conflict | Use a disposable listener, not an existing project service | Gateway reports the conflict and does not kill unrelated processes | Not tested |
| RT-25 | Packaging | Source-build comparison | Separate approval; watch memory | Built CLI reports the pinned version | Not tested |
| RT-26 | Packaging | Docker comparison | Separate approval; pinned image must exist; do not use `latest` or beta tags | Container starts with recorded bind and auth behavior | Blocked |
| RT-27 | Failure recovery | Local inference server unavailable | Ollama stopped; no cloud fallback | Gateway reports the local failure and does not select a cloud provider | Runtime verified |

## Phase 0B.1 notes

- RT-18: channels were skipped and the Control UI showed no configured channels. Channel login was not attempted. Bundled channel setup buttons were visible and unused.
- RT-21: default OpenClaw home and LaunchAgents remained absent. Evaluation state stayed under the dedicated root.
- RT-22: the allowlisted Gateway environment contained no cloud provider keys, and session status reported model unknown. The Gateway still fetched remote model and plugin catalogs. Ambient cloud inference was not selected.
- RT-26: Docker Hub has no stable `2026.12.21` tag. GHCR remains incompletely verified.

## Phase 0B.2 notes

- RT-07: OpenClaw completed local turns through `ollama/llama3.2:1b` with no cloud fallback. Instruction following, structured output, and session recall through OpenClaw were poor. Direct Ollama extraction and name recall succeeded. A completed turn is not the same as a useful reply.
- RT-08: Tool Search tools were injected by default. One incidental `tool_search` succeeded on P2. The 1B model also emitted tool-shaped text that was not a structured tool call. Additional tools were not enabled. Runtime tool calling remains untested.
- RT-21: after 0B.2 shutdown and a later recheck, `~/.openclaw` remained absent and evaluation ports were free.
- RT-22: no ambient cloud provider was selected. ClawHub plugin-catalog snapshots still advanced. Scheduler jobs for update check and telemetry still ran. Packet-level isolation was not proven.
- RT-27: with Ollama stopped, CLI and Control UI reported `ECONNREFUSED` / `local_daemon_connection_refused`. Fallback decision `next=none`. The selected model remained `llama3.2:1b`.

## Phase 0B.3 notes

- RT-08: direct 3B emitted a valid structured `eval_lookup_code` call that the harness executed. Direct 1B emitted a structured call with an invalid argument shape. OpenClaw 3B recorded successful workspace `read` executions. Tool-shaped assistant text was not counted as execution.
- RT-09: OpenClaw 3B, with only `read` exposed and `tools.fs.workspaceOnly: true`, read `fixtures/invoice.txt` and was denied an outside-workspace path. OpenClaw 1B issued genuine `read` calls and did not complete a successful fixture read. Exec, desktop, and browser stayed denied.
- Conversational quality through default OpenClaw Tool Search remained poor for both models. Complete tool disable restored useful conversation, especially for 3B.
- RT-21: after 0B.3 shutdown and the later C-tools verification shutdown, `~/.openclaw` remained absent and evaluation ports were free.
- RT-22: no ambient cloud provider was selected. ClawHub plugin-catalog snapshots still advanced. Scheduler jobs for update check and telemetry still ran. Packet-level isolation was not proven.

## Phase 0B.4 notes

- Capability research classified computer use, orchestration, learning, applications, messaging, and deployment from pinned source, the installed package, official docs, and public issue reports.
- RT-10 through RT-17, RT-19, RT-20, and RT-23 remain untested. Phase 0B.4 did not execute those rows.
- Computer use remains blocked on this host until a vision-capable model and desktop permissions are separately approved.
- The official IMAP plugin is a new-mail trigger and does not backfill an existing mailbox.
- RW-01 through RW-07 are specified in `docs/research/real-work-benchmark-specification.md` and were not run.

## Explicitly deferred

- Real Telegram, Discord, Slack, Teams, WhatsApp, Signal, iMessage, or WeChat accounts
- Auction ETL or other production applications
- Personal browser profiles
- Persistent background services
- Model training
- Hardware changes
- LocalPilot implementation
- Phase 0B.4 real-work experiment execution

## Model approval template

A later local-inference request must include:

- Model identity and provider
- License
- Download size
- Expected memory requirement
- Purpose in the matrix
- Whether an already-downloaded model can be reused

The 0B.2 smoke used already-downloaded `llama3.2:1b`. Phase 0B.3 compared that baseline with already-downloaded `llama3.2:3b`. `llama3.1:8b` remains unloaded and needs separate approval.
