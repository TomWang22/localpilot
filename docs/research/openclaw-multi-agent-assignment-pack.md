# OpenClaw multi-agent assignment pack

**Status:** Prepared 2026-12-27 America/New_York. None of these assignments have been issued.  
**Parent record:** `docs/research/openclaw-multi-agent-operation-investigation.md`.  
**Rule:** The human issues every assignment. Inspect messages, tool calls, artifacts, and state afterward. Do not complete the work on the agent's behalf.

Preserve the explore Gateway, both agents, WhatsApp pairing, filesystem MCP, invoice skill, and workspace boundaries. Do not change routing, grant permissions, or expand tools as part of issuing A–I.

## How to inspect after a test

Use these checks after the agent replies. Record what actually happened.

- WhatsApp self-chat: message count, prefix, typing, extra bubbles, question text, final status.
- Control UI transcript for the relevant agent session.
- `openclaw skills workshop list --agent main` and `--agent research`.
- Workshop files under `state/agents/<agentId>/agent/workshop-skills/`.
- Workspace files the assignment asked the agent to write.
- Session status and, if needed, `/export-trajectory` after the run.
- Tool calls in the transcript. An agent claim is not evidence.

## Ready now

### A. Natural back-and-forth WhatsApp conversation

Issue to Molty on WhatsApp:

```text
I want a short working conversation, not a report.
Ask me one question about what I need help with today.
Wait for my answer. Then ask one follow-up if something is still unclear.
Keep each reply to two short sentences. No headings, no Markdown list, no recap of these instructions.
```

Then answer in ordinary language. After the exchange, check whether Molty asked, waited, and continued without a long summary.

Expected observation:

- Typing may appear while the turn runs.
- Each turn should be a short WhatsApp reply prefixed `🦞 Molty: `.
- This test does not require extra mid-turn bubbles.

### B. Multiple messages and progress reporting during one assignment

Issue to Molty on WhatsApp:

```text
Search the probe files for any document that mentions a total amount.
Tell me when you start, when you find something, and when you finish.
Use short WhatsApp messages. Do not write a long final report.
If you can send only one reply, say that plainly in that reply.
```

Expected observation under current config:

- Block streaming is off and `message` is denied, so one final reply is the likely outcome.
- Record whether any progress message arrived before the final reply.
- Record whether the reply is a status update or a long narration.

This test measures current behavior. It is not a request to change streaming or message permissions.

### C. Clarification followed by continuation

Issue to Molty on WhatsApp:

```text
Please file the latest invoice the usual way.
```

Do not name the file, vendor, or output path. Wait for Molty to ask. Then answer with one missing fact at a time.

Expected observation:

- WhatsApp has no `ask_user` card. The question should be ordinary text.
- After you answer, Molty should continue in the same conversation.
- Check whether the invoice skill was used and whether CSV or draft files changed.

### D. Mid-task correction and cancellation

First correction, issue to Molty on WhatsApp:

```text
Read the probe invoices and draft a one-line total for each vendor.
```

While that run is still active, send:

```text
Correction: ignore drafts. Just tell me how many invoice files you found.
```

Then, on a later run, issue a longer task and send `/stop` before it finishes.

Expected observation:

- Default queue mode is `steer`, so the correction should enter the active run rather than wait as a separate later job.
- Steering may not cancel a tool that already started.
- `/stop` should abort the run.
- Plain `stop` is an ordinary message and is not the cancel command.

### E. Communication with two distinct agents

WhatsApp currently reaches only Molty. Do not change routing for this first pass.

In the Control UI, open Molty's chat and send:

```text
Reply with your name and one sentence about your job. Do not mention Clawrence unless I ask.
```

Then open Clawrence's chat and send:

```text
Reply with your name and one sentence about your job. Do not mention Molty unless I ask.
```

Expected observation:

- Each agent answers from its own session.
- Names and workspaces stay distinct.
- Clawrence has no WhatsApp reply.

Optional later WhatsApp two-agent test, only after routing approval:

```text
Do not issue this until a second WhatsApp account or a distinct Clawrence binding exists, and Clawrence has its own response prefix.
```

### F. Teaching a reusable procedure through ordinary conversation

Issue to Molty on WhatsApp. Do not send `/learn`.

```text
When I send a short meeting note, I want the same handling every time:
1. Save the original note under notes/ with a filename that starts with the date.
2. Write a second file that lists decisions and open questions.
3. Never send the note to anyone.
Please remember this as the way to handle meeting notes from now on.
Here is today's note: "2026-12-27. Decided to keep probe files read-only. Open question: who reviews invoice drafts?"
```

Expected observation:

- Molty may write the files, save a skill, save a memory, or only follow the instruction in this session.
- Record which of those actually happened.
- Do not treat "I'll remember" as persistence.

### G. Verifying that the procedure was actually persisted

After F, do not ask Molty whether it remembers. Inspect state:

```bash
openclaw skills workshop list --agent main
openclaw skills workshop show <new-skill-name>
```

Also check:

- `workspace/notes/` or whatever path Molty actually used.
- `USER.md`, `MEMORY.md`, and `memory/` for a preference or fact.
- Clawrence workshop list, which should still lack the new skill.

If no Workshop skill and no memory file changed, the procedure was not persisted.

### H. Reusing the procedure in a fresh session

Only if G found a persisted skill or memory.

On WhatsApp send `/new`, then:

```text
Meeting note: 2026-12-28. Decided to keep WhatsApp routing unchanged. Open question: when can Clawrence receive the meeting-note procedure?
```

Do not repeat the three-step procedure.

Expected observation:

- A fresh session still follows the saved procedure if it was actually loaded.
- If Molty asks for the steps again, reuse failed even if F appeared successful.

### I. Sharing the procedure with another agent

Do not issue this until G and H have been inspected, and until you approve an operator share.

Prepared operator steps, not executed:

1. Copy or publish the learned skill into a location Clawrence can load, such as a managed skill install.
2. Confirm with `openclaw skills list --agent research`.
3. In Clawrence's Control UI chat, send a new meeting note without restating the procedure.

Expected observation:

- Clawrence should not already have the skill before the share.
- After the share, Clawrence should load it without receiving Molty's WhatsApp history.

## Blocked until later approval

### J. Desktop operation using semantic inspection, mouse, and keyboard

Do not issue yet.

Current blockers:

- CUA Accessibility is not granted.
- OpenClaw node Screen Recording is false.
- Molty can be assigned only `list_apps`, `list_windows`, and `get_window_state` after a later observation approval.
- Click, type, and `set_value` are not exposed.
- Native `computer` remains denied.

Prepared later assignment, after those approvals:

```text
Look at the ProbeWindows app. Tell me the window title and the visible controls.
Then type the word READY into the disposable text field and stop.
Do not open any other app. If you cannot see the controls, say so and stop.
```

### K. Coordinated desktop access by multiple agents

Do not issue yet.

Current blockers are the same as J, plus direct CUA MCP has no inspected native desktop ownership lock. Two agents with input tools could contend for the same computer.

Prepared later sequence, after J works for one agent:

```text
Molty: observe ProbeWindows and report the title. Do not click.
Clawrence: wait until I say Molty is finished, then observe the same window and report the title.
If either agent finds the window busy or changed, stop and report that.
```

## After you issue a test

Reply with the test letter and the time you sent it. Inspection should use the resulting messages, tool calls, files, and Workshop state. Failed or partial agent behavior is a valid result.
