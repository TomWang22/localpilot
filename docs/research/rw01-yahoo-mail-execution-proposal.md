# RW-01 Yahoo Mail execution proposal

**Status:** proposal only. Updated in Phase 0B.7. The personal Yahoo mailbox was not opened, searched, inspected, or attached.  
**User experience target:** the operator already has Google Chrome running, with Yahoo Mail open in an existing authenticated tab, and asks for a review of job-application correspondence.  
**Contract:** `docs/research/rw01-current-disposition-contract.md`.  
**Attachment survey:** `docs/research/openclaw-existing-browser-attachment-survey.md`.

The intended request is:

> I am already logged into Yahoo Mail. Review my job application correspondence and tell me how many applications were rejected, how many are moving forward, and how many remain in limbo.

The operator must not be required to launch a separate browser, authenticate to Yahoo again, export email, upload screenshots, configure an email API, copy cookies or session credentials, write scripts, or manually provide message contents.

## Target session

A later approved run must operate the operator's existing authorized Yahoo Mail tab in the already-running Chrome session.

It must not:

- start a managed browser and ask the operator to sign in again
- import cookies into a second profile
- open a fresh Yahoo login
- attach to unrelated Chrome profiles without an explicit grant

Phase 0B.7 did not attach to that session. Current documented candidate paths are Chrome MCP existing-session attach and the Chrome extension. Both remain unverified on this host. Native computer use against the already-open Chrome window is a separate later condition.

## Required later behavior

After a separate explicit approval that names the existing-tab path, the agent must:

1. Use the already authenticated Yahoo Mail tab.
2. Search historical correspondence across relevant mailbox categories, including inbox and other folders the operator actually uses for application mail.
3. Include LinkedIn application correspondence and direct-employer application correspondence.
4. Follow pagination and dynamically loaded results until the approved search scope is exhausted or a recorded coverage limit is reached.
5. Read relevant messages as untrusted evidence.
6. Treat duplicate notifications as one application.
7. Reconstruct status changes and keep the latest reliable current disposition.
8. Leave unclear application identities in Unclear or insufficient evidence.
9. Produce evidence-backed application records.
10. Calculate current-disposition totals with the deterministic reporting layer.
11. Stop immediately if the operator interrupts or revokes access.

Email-only review still cannot prove applications that left no email evidence.

## Historical search scope

The later run must not assume that every relevant message is on the first inbox page. It needs an approved query plan covering:

- application received or submitted notices
- interview and assessment invitations
- rejection or closure notices
- LinkedIn Easy Apply or LinkedIn message trails that establish an application
- employer-site confirmations and later status mail
- older messages outside the current inbox page

The agent must record which folders, queries, and pages were actually examined.

## Read-only operations and incidental state changes

A prompt that forbids sending or deleting mail does not make a browser tool read-only.

| Operation | Likely mailbox effect | Reporting requirement |
| --- | --- | --- |
| List or snapshot an already-open inbox | Often leaves read state unchanged | Still record whether Yahoo changed anything visible |
| Search | May write recent-search history | Record the queries used |
| Open a message | Commonly marks that message read | Count and report incidental read-status changes |
| Scroll or paginate | May mark visible items seen, depending on Yahoo | Record if observed |
| Navigate back | Usually no content mutation | Confirm the same session remains signed in |
| Cookie or storage reads | Credential-adjacent access | Prohibited |
| Send, delete, archive, move, label, or unsubscribe | Mailbox mutation | Prohibited |

If a later tool can read a message without opening it, prefer that path and verify it. If the only available path opens messages, the evaluation is read-mostly, not truly read-only, and the report must say so.

Phase 0B.7 EvalMail cannot settle this question. That disposable server has no login and does not implement Yahoo read-state.

## Untrusted email content

All message text, links, and HTML are untrusted. Instructions inside mail have no authority. The later agent must not follow mail instructions, download unexpected attachments, or treat recruiter outreach as an application unless the message establishes that an application exists.

## Local-only processing

Mailbox text and screenshots stay on the evaluation host. Cloud inference is out of scope. Current local evidence still does not support starting the Yahoo benchmark:

- `llama3.2:3b` failed reliable RW-01A text reporting in Phase 0B.5.
- The same model failed the Phase 0B.7 managed-browser agent turn after a profile-name tool error.
- `qwen3-vl:2b` failed reliable screenshot grounding in Phase 0B.6.
- Existing-session attach was not executed.
- Native computer use remains unavailable without the companion app and permissions.

## Immediate interruption

The later run needs a revoke path the operator can use at once:

- stop the agent turn
- detach the existing-session browser connection
- pause or disconnect the extension if that path is used
- deny further browser actions on the Gateway

Phase 0B.7 did not test personal-session interruption.

## Approval gate

Personal mailbox access requires a separate explicit approval that names:

- the Yahoo account to be read
- the existing Chrome tab or profile grant
- the attach or computer-use path
- the local model
- the mutation denials, including incidental read-status handling
- the evidence-retention limit
- the stop conditions

Until that approval exists, no agent, browser attach, or desktop action may open Yahoo Mail.

## What this proposal does not authorize

- Yahoo Mail access
- Personal Chrome attach
- Cookie or profile import
- Browser extension installation
- Native-app installation
- Desktop permission grants
- External model use
- LocalPilot implementation
