# Phase 0B.8 Chrome extension security analysis

**Status:** documentation, pinned source, and the bundled extension package were inspected. The extension was not installed. No pairing was created.  
**Pinned OpenClaw:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Bundled extension:** version `2.3.1`.  
**Native host registration on this Mac:** OpenClaw's `ai.openclaw.browser_bootstrap` host was absent. The operator Chrome native-messaging directory contained an unrelated Webex host only. Personal Chrome tabs and cookies were not inspected.

## How a tab becomes authorized

Documentation and source agree on two modes:

- **All tabs** exposes every eligible tab in the paired Chrome profile. Pause and Allow are per tab.
- **Selected tabs** exposes only tabs in the tab group titled `OpenClaw`.

`extensions/browser/chrome-extension/modules/relay-tab-groups.js` treats a tab as selected only when `chrome.tabGroups.get(tab.groupId)` returns that title. `tab-access.js` denies a tab that is not selected, paused, revoked, incognito, or discarded.

Eligibility is protocol-based, not origin-based. `tab-eligibility.js` allows `http:`, `https:`, `data:`, some `blob:` URLs, and `file:` only when file access is granted. It does not restrict Yahoo Mail or any other site.

Fresh automatic pairings use All tabs. That default is a product risk for a nontechnical install.

## Is access enforced outside the language model?

Yes, in the extension runtime, according to source. `requireTab` throws before a command proceeds when the tab is not accessible. This enforcement was not runtime-verified, because the extension was not installed.

The language model is not the control. The remaining gap is scope: Selected tabs is a group membership check, and All tabs is profile-wide.

## Navigation away from an authorized origin

Source does not implement an origin allowlist. A selected tab can navigate to another eligible `http` or `https` URL. Document provenance invalidates the in-flight document when the root URL changes, then requires a fresh observation. That is a stale-document guard. The tab remains authorized if it stays in the OpenClaw group.

Navigation away from an authorized origin is therefore permitted by the inspected design. Runtime confirmation is **untested**.

## Unrelated tabs

In Selected tabs mode, an unrelated tab outside the OpenClaw group is documented and source-checked as inaccessible. In All tabs mode, unrelated eligible tabs remain accessible unless paused.

This phase's Chrome MCP attach listed and snapshotted the decoy tab. That runtime result belongs to Chrome MCP, not to the extension. It shows why a prompt prohibition is not an isolation boundary.

## Revocation during an active task

Documented controls:

- Pause on this tab
- Move a tab out of the OpenClaw group
- Disconnect and disable automatic setup, which revokes pairing and detaches debugger sessions

Source includes revocation barriers and document invalidation. Whether an in-flight command stops immediately is **untested**.

## Packaging for nontechnical onboarding

Documented macOS setup can request the Store extension, then asks the user to quit Chrome, reopen it, and enable OpenClaw. Automatic pairing uses the native host. That flow is more guided than Chrome MCP remote debugging, and it still requires a Chrome restart, an extension approval, and a tab-group habit if Selected tabs is required.

The current default of All tabs is not an acceptable silent default for a signed-in personal mailbox.

## Bounded runtime proposal

A later approved run should use only a disposable Chrome profile and synthetic EvalMail:

1. Install the extension into that disposable profile only.
2. Pair it to the isolated evaluation Gateway.
3. Set Selected tabs.
4. Put only the EvalMail tab in the OpenClaw group. Leave the decoy tab outside.
5. Verify list, snapshot, search, open, and back on the authorized tab.
6. Verify the decoy tab cannot be snapshotted or operated.
7. Navigate the authorized tab to another loopback path and record whether access continues.
8. Remove the tab from the group during an idle observation and during an active snapshot, and record whether access stops.
9. Disconnect and confirm further commands fail.
10. Do not install into the operator's personal Chrome profile. Do not open Yahoo Mail.

This proposal does not authorize that run.

## Classification

| Item | Classification |
| --- | --- |
| Extension package and manifest | source-inspected, installed in the OpenClaw package, not installed in Chrome |
| Native-host protocol | source-inspected; host not registered |
| Selected-tabs enforcement | source-inspected; runtime untested |
| Origin restriction | source-inspected; no origin allowlist found |
| Revocation | documented and source-inspected; runtime untested |
| Nontechnical packaging | documented; runtime untested |
