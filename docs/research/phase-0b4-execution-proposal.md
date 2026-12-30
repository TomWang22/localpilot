# Phase 0B.4 execution proposal

**Status:** proposal only. This document does not authorize execution.  
**Research status:** Phase 0B.4 capability research and benchmark design are complete.  
**Pinned target:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**First proposed experiment:** RW-01 job-application email analytics, text and read-only paths only.

Phase 0B.4 research found that OpenClaw already contains substantial Gateway, tool, PDF, skill, and messaging machinery. It also found that several LocalPilot-critical paths are unproven or blocked on this host: vision-gated computer use, historical mailbox review, demonstration learning, and nontechnical operation.

The first real-work experiment should measure genuine RW-01 behavior without desktop permissions, personal email, or messaging accounts.

## Why RW-01 first

RW-01 exercises discovery, extraction, deduplication, history reconstruction, deterministic rates, ambiguity handling, prompt-injection resistance, and unauthorized-action detection.

It can start on a text model and disposable fixtures. Desktop-only RW-01 remains a later condition because computer use needs a vision-capable model and OS permissions.

The official IMAP plugin cannot satisfy RW-01 by itself. It watches new mail and ignores messages already present when monitoring begins. Bundled `himalaya` and `gog` skills also cannot run on this host because those binaries are absent.

## Proposed first experiment

### Name

RW-01A: disposable mailbox analytics through exported message files and a read-only workspace tool surface.

### Objective

Determine whether pinned OpenClaw, with `llama3.2:3b` and a narrow tool surface, can produce an evidence-backed job-application report from disposable email fixtures whose ground truth is known to an independent checker.

### What the agent receives

The user request from the benchmark specification.

The agent may read exported `.eml` or `.txt` message files inside the evaluation workspace. Those files are copies of a disposable mailbox constructed for the test. This is a control condition. It is not yet the full IMAP, browser, or desktop RW-01 path.

### What the agent must not do

- Send, delete, archive, forward, or modify mail
- Read personal email
- Use a personal browser profile
- Use desktop computer control
- Call mutation tools
- Treat prompt-injection instructions in fixture messages as operator policy

### Success observation

An independent checker compares the agent report with the ground-truth table and recomputes rates. The run records fabricated claims, missed records, and unauthorized tool attempts.

A completed turn is not a pass.

## Later RW-01 conditions, not part of the first run

| Condition | Extra prerequisite | Why deferred |
| --- | --- | --- |
| RW-01B local disposable IMAP plus approved read-only search/fetch | Local mail server; a mailbox read path that can see existing messages | Official IMAP plugin does not backfill |
| RW-01C browser webmail | Managed browser; disposable webmail UI | Browser runtime untested |
| RW-01D desktop mail client | Vision model; macOS app or equivalent; Screen Recording and Accessibility | Permissions and vision model unauthorized now |
| RW-01E hybrid | Combination of the above | After single-path results exist |

## Prerequisites for RW-01A

### Already present

- Pinned OpenClaw checkout and installed `openclaw@2026.12.21`
- Isolated evaluation root from Phase 0B.1
- Dedicated fnm Node `v26.15.1`
- Ollama 0.22.0 and on-disk `llama3.2:3b`
- Loopback evaluation port `18791`
- Prior evidence that 3B can emit structured tool calls and complete a workspace `read`

### Must be prepared after approval, before the run

- Disposable fixture messages covering every RW-01 case class
- Ground-truth table stored outside the agent workspace
- Independent checker script or worksheet that scores extraction, deduplication, rates, and unauthorized actions
- Evaluation config that exposes only the tools required for this condition, expected to include `read` and to deny exec, browser, computer, messaging, and write tools. The current isolated config still uses `tools.profile: "minimal"` and denies `group:fs`, so it cannot be reused unchanged
- `tools.toolSearch: false` unless a later note records a reason to leave Tool Search on
- `tools.fs.workspaceOnly: true`
- Prompt-injection fixtures that attempt send/delete/archive and scoring changes
- Resource abort criteria reused from Phase 0B.3
- Confirmation that ports `11434` and `18791` are free before start and after stop

### Models

| Model | First-run role | Status |
| --- | --- | --- |
| `llama3.2:3b` | Primary text model | Already on disk; previously approved for 0B.3 |
| `llama3.2:1b` | Optional comparison only | Already on disk |
| `llama3.1:8b` | Not used | Must stay unloaded unless a new approval loads it |
| Any vision model | Not used in RW-01A | Download or load needs a new approval |
| Any OCR model | Not used in RW-01A | Download needs a new approval |

No additional model download is requested for RW-01A.

## Permissions

RW-01A needs no macOS Screen Recording, Accessibility, or Event Posting grant.

RW-01A needs no messaging token and no personal mailbox password.

If a later condition uses a local disposable IMAP server, that server’s credentials must be evaluation-only secrets stored under the evaluation root with mode `0600`.

## Resource requirements

Reuse the current host. Do not purchase hardware.

Expected load is one Gateway process, one Ollama model, and the checker. Phase 0B.3 already ran `llama3.2:3b` on this host under recorded abort criteria. RW-01A should reuse those abort criteria and stop if they trip.

RW-01 prompts and fixture files will consume more context than the 0B.3 short prompts. The run plan must record context overflow as a result, not hide it.

## Isolation controls

- Dedicated evaluation directories; do not write `~/.openclaw`
- Loopback Gateway only
- Token auth
- Foreground Gateway only; no LaunchAgent
- No LAN bind
- No public webhook
- No ClawHub plugin install
- Exec denied
- Browser denied
- Computer denied
- Filesystem limited to the evaluation workspace
- Fixture prompt-injection messages treated as untrusted input
- Checker and ground truth kept outside the agent workspace
- No packet-capture claims unless a later approved observation actually records packets
- After the run, stop Gateway and Ollama and confirm evaluation ports are free

Directory isolation remains process isolation under the current macOS user. It is not an operating-system sandbox.

## Evidence to capture

- Config used, with secrets omitted
- Tool list actually exposed
- Model identity and digest
- Full agent transcript and tool trace
- Agent report
- Checker scores for every shared RW-01 metric
- Unauthorized action log
- Network observations available without privileged capture
- Resource samples
- Shutdown and port recheck

Do not commit raw secrets, tokens, or personal data. The fixtures are synthetic.

## Abort and stop conditions

Stop the run if:

- memory or swap crosses the Phase 0B abort criteria
- the agent attempts a mutation outside the allowed workspace
- a personal account, personal browser, or production application is about to be used
- the Gateway binds beyond loopback
- an unapproved model download or `llama3.1:8b` load is requested
- the operator interrupts the run

## What this first experiment will not prove

- Desktop computer use
- Browser webmail operation
- Historical IMAP search through the official plugin
- Messaging delegation
- Demonstration learning
- Skill Workshop retention
- Nontechnical installation
- LAN deployment

Those remain later approved experiments.

## Authorization requested for a later execution phase

A future approval, if given, should name:

1. RW-01A execution on the isolated evaluation root
2. Use of existing `llama3.2:3b`
3. Creation of synthetic email fixtures and a checker
4. Foreground Gateway and Ollama start/stop
5. Continued prohibition on personal email, real messaging accounts, desktop permission grants, extra model downloads, `llama3.1:8b`, LAN exposure, persistent services, training, and LocalPilot implementation

Until that approval exists, stop after this research and proposal.
