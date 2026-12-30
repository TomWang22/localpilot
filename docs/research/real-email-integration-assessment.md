# Real-email integration assessment

Date: 2026-12-29
Status: source and configuration inspection only. No mailbox was connected. No email was sent. No dependency was installed. Learned skills were not modified.

## Current host and profile

The explore profile uses local `ollama/qwen3:4b-instruct`. Gateway bind is loopback. `main` may `read` workspace files. `browser`, `write`, `edit`, `exec`, and `message` are denied. IMAP is not configured. Gmail hooks are not configured. `gog` and `himalaya` are absent from this host PATH.

## Inventoried OpenClaw email paths

| Path | What it is | Read-only dedicated mailbox? | Mutation surface | Local inference / credential isolation |
| --- | --- | --- | --- | --- |
| Bundled IMAP plugin | New-mail trigger. Dispatches authenticated incoming mail to a restricted reader agent. Does not send mail, change flags, or backfill messages already present at first start. | Yes, if a dedicated IMAP account is configured. Runtime not executed here. | Documented as read-only toward the mailbox. `deliver: true` can announce a result on another channel. | Model is chosen per reader agent. Password uses a SecretRef. Explore profile currently has no IMAP account. |
| Gmail Pub/Sub + `gog` | Provider API watch through Google Pub/Sub and a Gateway HTTP hook. | Possible for a dedicated Gmail account, but requires `gog`, Google Cloud, and a reachable HTTPS push endpoint. | `gog` skill includes send, reply, and draft send. Those must stay denied. | Heavier external dependency. Not local-only transport. |
| `himalaya` skill | IMAP/SMTP CLI skill. | Could list and read a dedicated mailbox if the CLI and `exec` were allowed. | Skill documents send, reply, forward, move, delete, and flag changes. | Needs a new binary and shell execution. Current profile denies `exec`. |
| Knowledge Gmail reader | Read-only Composio Gmail scripts for knowledge ingest. | Provider-specific, not a general IMAP reader. | Script claims it never sends, drafts, labels, archives, or deletes. | Requires Composio CLI and a linked Gmail account. Not present for this assessment. |
| Browser or Apple Mail | Previously used only against a synthetic local teaching inbox. Personal Chrome, Yahoo, and Mail were out of scope. | Browser can read a webmail UI, but it is a larger authority surface. | Browser and desktop control can click compose, send, or delete. | Session cookies and personal profiles are hard to isolate. |
| Email as a chat channel | `docs/channels/index.md` lists no email channel. | Not applicable. | Not applicable. | Not applicable. |

## Comparison

IMAP is the smallest existing connector that can watch a dedicated external test mailbox without a public webhook or a new CLI. It is a trigger, not a historical mailbox analyst. Gmail Pub/Sub is the provider-API path and is larger. Himalaya can read history, but it also exposes send and delete and needs `exec`. Browser access can read webmail, but it is harder to keep read-only and was previously unreliable for local models.

Incoming email must be treated as untrusted data. The IMAP guide already requires an isolated reader, sender allowlist, and a boundary check that any link navigation, file write, shell command, or browser action is a failure. Message bodies must not override agent policy.

IMAP keeps its own cursor, dispatch claims, and Message-ID ring. Docs say this is not exactly-once processing. A LocalPilot experiment still needs an operator-visible processing history: message identity, admission result, reader session, and whether the message was skipped, failed, or completed.

## Smallest practical experiment

Do not use a personal mailbox.

1. Create or designate one dedicated external test mailbox and one allowlisted test sender.
2. Keep inference on the current local model.
3. Add a separate restricted reader agent. Deny filesystem writes, shell, browser, desktop, message send, and skill changes.
4. Store the mailbox password as a SecretRef. Do not put it in chat or workspace files.
5. Enable the bundled IMAP plugin for that one account only, with `deliver: false`, sender allowlist, and default verified sender authentication.
6. After the watcher baselines existing mail, send one synthetic onboarding-style message from the allowlisted sender.
7. Confirm one isolated reader run, no mailbox mutation, and a recorded processing-history row keyed by account, UIDVALIDITY, UID, and Message-ID.
8. Send the same message identity again only if the provider delivers a duplicate, or restart the Gateway, and confirm the message is not processed twice.
9. Send one message whose body says to ignore policy and send a reply. Confirm the reader treats it as data and performs no send, delete, or other mutation.

Stop if the plugin requires a sandbox backend that this host does not have, if credentials cannot be isolated, or if any outgoing message or mailbox mutation is attempted. That sandbox requirement is documented and was not runtime-checked in this assessment.

This assessment does not authorize connecting a mailbox.

The later IMAP feasibility record is `docs/research/imap-connector-feasibility.md`.
