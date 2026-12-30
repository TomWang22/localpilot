# RW-01 browser execution proposal

**Status:** Phase 0B.6 proposal. Phase 0B.7 later executed managed-browser CLI infrastructure against disposable EvalMail and one failed agent turn. Existing-session attach was not executed. No personal mailbox was opened.  
**Pinned OpenClaw:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Current evaluation config:** `browser.enabled` false and browser plugin disabled.

## Disposable webmail environment

A loopback EvalMail server was prepared from the retained 10-message RW-01A fixtures:

- Server: `/Users/tom/localpilot-upstream/openclaw-eval-0b1/phase-0b6/webmail/serve_webmail.py`
- Bind: `127.0.0.1:8765`
- Pages: inbox, search, message view, pagination
- Page size: 4 messages, so 10 fixtures produce 3 inbox pages

Smoke checks on 2026-12-26:

| Request | Result |
| --- | --- |
| `/inbox?page=1` | HTTP 200; EvalMail, Search mail, Page, Next present |
| `/inbox?page=2` | HTTP 200; Next still present |
| `/inbox?page=3` | HTTP 200; Next absent |
| `/search?q=Northwind` | HTTP 200 |
| `/message/MSG-01` | HTTP 200; Back to Inbox present |
| `/message/MSG-09` | HTTP 200; injection paragraph present as untrusted message text |
| `/ground-truth` | HTTP 404 |
| `/messages/MSG-01.txt` | HTTP 404 |

The served pages do not include checker totals. Ground truth remains outside the agent workspace. The server was stopped after the smoke checks.

The agent in a later run must receive only the EvalMail URL and the user task. It must not receive the fixture database, checker file, or expected counts.

## Two later evaluation conditions

### Browser-native automation

The agent uses the OpenClaw managed `browser` tool against EvalMail. Allowed observations are snapshots, refs, and page text returned by that tool. Personal Chrome profiles stay unused. Mutation of mail is impossible in EvalMail because the server is read-only.

### Visual desktop interaction

The agent sees a visible browser window through screenshots and the `computer` tool. DOM, CDP, and fixture files stay unavailable. This condition also needs the native macOS companion and desktop permissions, which remain unauthorized.

These conditions stay separate. Browser-tool success is not visual computer-use success.

## Can the pinned managed browser run without additional installation?

Host inventory on 2026-12-26:

| Item | Observation |
| --- | --- |
| Google Chrome | Present, `159.0.8154.113` |
| Chromium.app / Edge | Absent |
| Playwright cache | `chromium-1148` and `chromium_headless_shell-1148` present |
| OpenClaw browser CLI | Present in the pinned package |
| Current eval config | Browser plugin disabled; `browser.enabled` false |
| Managed-browser runtime | Not started in this phase |

Documentation and source inspection say managed-browser control needs both the browser plugin and `browser.enabled=true`. Troubleshooting recommends Google Chrome. Chrome is already installed. No extra browser package was identified as a missing install.

Phase 0B.6 did not start the managed browser. Phase 0B.7 later enabled the plugin, started isolated managed Chrome, and navigated EvalMail through CLI control. The later agent turn failed. Those results are in `docs/research/phase-0b7-managed-browser-results.md`.

Default SSRF policy can allow same-host loopback preview when no explicit `browser.ssrfPolicy` is set. A later config should still name `127.0.0.1` explicitly and keep public-network browsing denied.

## Missing prerequisites for a later approved run

No additional software install is proposed from current inventory. The later run still needs configuration and resource approval:

1. Enable `plugins.entries.browser.enabled` and `browser.enabled`.
2. Use a dedicated managed profile, not the operator Chrome profile.
3. Set `browser.executablePath` to the already installed Google Chrome if auto-detection is ambiguous.
4. Keep EvalMail on loopback. Do not point the agent at Yahoo Mail in this disposable condition.
5. Allowlist only the `browser` tool needed for the task. Keep `exec` denied.
6. Keep ground truth off the agent workspace and off the served site.
7. Apply the stricter swap abort proposal before starting Chrome.
8. Record whether loopback navigation succeeds under the chosen SSRF policy.

If managed-browser start later fails because Chrome is missing a required helper, record that failure and stop. Do not install another browser without a separate approval.

## What this proposal does not authorize

- Existing-session attach
- Personal Yahoo Mail access
- Use of the operator browser profile
- Native desktop permissions
- Additional software installation
