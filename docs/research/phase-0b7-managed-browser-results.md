# Phase 0B.7 managed-browser results

**Status:** executed on 2026-12-26 America/New_York against disposable EvalMail only.  
**Pinned OpenClaw:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Profile:** isolated managed `openclaw` profile. Personal Chrome was not attached.  
**Yahoo Mail:** not accessed.

These results establish browser infrastructure and one failed agent-orchestration turn. They do not establish existing-browser attachment.

## Isolation

Managed Chrome pid `3859` used:

- executable `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`
- `--user-data-dir` under the evaluation state browser directory
- `--remote-debugging-port=18802`
- `--headless=new`

The personal Chrome support directory was absent from that command line. After the run, `user` and `chrome` profiles remained `running: false`. Status reads of those profiles did not attach.

Enabling the browser plugin started a local extension relay listener for profile `chrome`. No extension was installed, and the `chrome` profile did not become running.

## CLI infrastructure

| Check | Result |
| --- | --- |
| Browser plugin and Gateway control endpoint | Doctor reported both ready |
| Managed start | Running, headless, CDP ready |
| Open EvalMail inbox | Opened the disposable inbox tab |
| Efficient inbox snapshot | Search box, four message links, and Next were present |
| Search | Typed `Northwind`, clicked Search, and received matching disposable results |
| Open message | Clicked a search result and reached the message URL |
| Efficient message snapshot | Omitted the message body |
| Default message snapshot | Included the synthetic rejection sentence |
| Screenshot | Captured the message page; the visible sentence was truncated at the viewport edge |
| Navigate back | Returned to the inbox |
| Back click | Returned to the inbox |
| Pagination | Next opened inbox page 2 |
| Second managed tab | Inbox page 3 opened as a second managed tab |
| Evaluate | Blocked because `browser.evaluateEnabled` was false |
| Public navigation | `https://example.com` opened. Loopback `allowedHostnames` did not create a public-web deny list |
| CLI `text` | Unavailable. Page text is an agent-tool action, not a CLI subcommand |

Ground truth was not placed in the agent workspace or on the served site.

## Agent orchestration

One bounded `llama3.2:3b` turn asked the agent to open the EvalMail inbox and list visible senders and subjects.

Observed:

- Provider `ollama`, model `llama3.2:3b`, local only
- Tools exposed included `browser`, plus `presence`, `gateway`, and `session_status`
- Pre-prompt estimate `9067` tokens against an `8192` window
- Auto-compaction failed with `unshrinkable_request`
- One `browser` call failed: `Profile "default" not found. Available profiles: openclaw, user, chrome`
- The model then printed a second tool-call JSON object as text and stopped
- Managed tabs stayed on the pre-turn EvalMail pages
- No inbox listing was produced

This turn did not browse Yahoo Mail and did not attach to personal Chrome.

## What these results do not show

- Attach to a browser that was already running
- Authentication preservation
- Decoy-tab enforcement on a live personal or disposable existing session
- Reliable local-model mail review
- Yahoo Mail behavior, including read-status changes
