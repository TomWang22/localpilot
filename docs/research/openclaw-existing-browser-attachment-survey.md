# OpenClaw existing-browser attachment survey

**Status:** Phase 0B.7 research. Documentation, pinned source, and the installed package were inspected. No existing-browser attach was executed.  
**Pinned target:** OpenClaw `v2026.12.21`, commit `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Installed package:** `openclaw@2026.12.21`. Browser plugin `@openclaw/browser-plugin` `2026.12.21`. Packaged `chrome-devtools-mcp` `1.12.0`. Bundled Chrome extension version `2.3.1`.  
**Personal Chrome:** not attached, not inspected, and not given remote-debugging or extension changes.  
**Yahoo Mail:** not opened.

This survey answers whether the pinned release can operate an already-running authenticated Chrome tab. Managed-browser results from Track A are recorded separately and do not establish existing-session attach.

## Product requirement

The intended request is that the operator is already logged into Yahoo Mail in ordinary Google Chrome and asks LocalPilot to review job-application correspondence. The operator should not launch a separate browser, re-authenticate, export mail, upload screenshots, configure an email API, copy cookies, write scripts, or paste message contents.

## Methods inspected

| Method | Profile or command | Existing authenticated Chrome? |
| --- | --- | --- |
| Managed isolated browser | built-in `openclaw` profile, driver `openclaw` | No. Separate user-data directory |
| Chrome DevTools MCP existing-session attach | built-in `user` profile, driver `existing-session`, transport `chrome-mcp` | Documented yes |
| Chrome extension relay | built-in `chrome` profile, driver `extension` | Documented yes |
| Explicit remote CDP | profile `cdpUrl`, or Chrome started with `--remote-debugging-port` | Possible after special launch or debug endpoint |
| Cookie or profile import | `openclaw browser import-profile` / `cookie-sync` | No. Copies selected cookies into a managed profile |
| Node browser proxy | Gateway proxies a browser node | Control path for a browser on another host |

Installed `openclaw browser profiles` listed `openclaw`, `user`, and `chrome` after the browser plugin was enabled. Status reads left `user` and `chrome` `running: false`. Those reads did not attach.

## Determination questions

1. **Can OpenClaw attach to ordinary Chrome that was already running before OpenClaw started?**  
   Documented yes for the `user` and `chrome` profiles. Existing-session docs say OpenClaw does not launch that browser; it only attaches. Runtime attach was not executed in this phase.

2. **Is an extension, relay, CDP endpoint, remote-debugging configuration, or companion process required?**  
   Yes, one of those control paths is required for existing-session control. The `user` path needs Chrome DevTools MCP plus Chrome remote debugging and a consent prompt. The `chrome` path needs the OpenClaw extension, native host, and local relay. Explicit CDP needs a debug endpoint. Native macOS computer use is a separate path and needs the companion app.

3. **Must Chrome be restarted or specially launched?**  
   - `user` existing-session: docs do not require a restart if Chrome 144+ is already running and remote debugging can be enabled on the inspect page. Enabling remote debugging and accepting the consent prompt are still required. If Chrome was started with `--remote-debugging-port`, docs say to set `cdpUrl`.  
   - `chrome` extension: macOS Store install docs say fully quit and reopen Chrome, then enable the extension. OpenClaw itself never restarts Chrome.  
   - Managed `openclaw`: OpenClaw launches a separate Chrome with its own user-data directory.  
   - Explicit CDP against ordinary already-running Chrome is not the documented default for an unmodified daily-driver session.

4. **Do existing authenticated tabs remain authenticated?**  
   Documented yes for `user` and `chrome`, because those paths reuse the live profile. Cookie import is weaker: only selected cookies are copied, local storage and IndexedDB stay behind, and some Google sessions can still require re-authentication. Managed `openclaw` starts unauthenticated unless someone signs in inside that isolated profile.

5. **Can individual tabs be discovered and selected?**  
   Documented yes. `browser tabs` lists tabs, and later actions take a tab id or label. Existing-session refs are process-local and must be refreshed after the MCP subprocess restarts. Extension docs exclude incognito tabs, `chrome://` pages, and blank tabs without a usable URL.

6. **Can authorization be restricted to one tab or origin?**  
   - Extension **Selected tabs** mode uses the OpenClaw tab group as the access list. Moving a tab out of the group revokes it.  
   - Extension **All tabs** mode exposes every eligible tab in that Chrome profile, with per-tab Pause/Allow. Docs also say new personal-browser pairings recommend All tabs, while existing pairings migrate to Selected tabs.  
   - No origin allowlist for Yahoo Mail was found in the pinned attachment docs.  
   - `user` Chrome MCP docs describe profile-level attach, not a one-tab or one-origin grant.  
   - Browser SSRF policy can block destinations. It is not a tab-authorization system. Track A showed that an `allowedHostnames` list of loopback names still allowed a public `https://example.com` navigation on the managed profile.

7. **Do unrelated tabs, cookies, credentials, and browser history remain inaccessible?**  
   Not by default on the documented existing-session paths. Security docs say Chrome MCP existing-session mode can act as the signed-in user in whatever that host Chrome profile can reach. CLI docs also expose `openclaw browser cookies` and storage commands for a controlled profile. Those commands were not executed. A dedicated history-denial control was not found. Extension Selected tabs is the strongest documented scope control, and it still operates inside the signed-in profile. Cookie values were not read in this phase.

8. **Can the operator interrupt and revoke access immediately?**  
   Documented interruption exists, with different strength by path:  
   - `user`: stopping attach closes the owned MCP subprocess, not the already-running browser. The first attach needs an on-screen consent prompt.  
   - `chrome`: Pause on this tab, moving a tab out of the OpenClaw group, and **Disconnect and disable automatic setup**, which revokes pairing and detaches debugger sessions.  
   - Managed browser: **Take control** pauses agent input. `browser stop` closes the OpenClaw-owned Chrome.  
   Runtime revocation against a live personal session was not tested.

9. **Does the attachment path support local inference exclusively?**  
   Browser control is a local Gateway plugin. It does not itself require a cloud model. Model locality is a separate provider setting. Track A used loopback Ollama. Existing-session attach with a local model was not runtime-tested. Cloud providers remain out of scope for this product requirement.

10. **Is the required setup practical for a nontechnical office worker?**  
    Not on current evidence. The documented existing-session paths require Chrome remote-debugging settings and a consent prompt, or an extension install plus Chrome quit and reopen, or a special debug launch. Cookie import asks for Keychain or Touch ID consent and copies credentials. None of those flows was executed here. Managed-browser CLI control worked for a technical evaluation harness and still failed the later `llama3.2:3b` agent turn.

## Per-method report

### Managed `openclaw` profile

| Field | Finding |
| --- | --- |
| Supported or unsupported | Supported for isolated browser control. Unsupported as existing-session attach |
| Required installation | Browser plugin and `browser.enabled`. Track A used already installed Google Chrome |
| Required browser configuration | Dedicated user-data directory and CDP port. Headless by default |
| Authentication preservation | Does not reuse an already-open personal tab |
| Permission scope | Isolated managed profile |
| Security limitations | Separate login is required for authenticated sites. Cookie import into this profile is a different, credential-copying path |
| Local model compatibility | Browser control is independent of the model provider. Track A CLI succeeded; the local 3B agent turn failed |
| Runtime verification status | Verified in Phase 0B.7 against disposable EvalMail. Not an existing-session test |
| Nontechnical user experience | Requires a second browser and a new sign-in. That fails the stated product requirement |

Track A launched Chrome with `--user-data-dir` under the evaluation state directory. The personal Chrome profile path was absent from that command line.

### `user` Chrome DevTools MCP existing-session attach

| Field | Finding |
| --- | --- |
| Supported or unsupported | Documented supported. Runtime unverified in this phase |
| Required installation | Packaged `chrome-devtools-mcp` `1.12.0` is already in the installed browser plugin. Google Chrome 144+ is required. Host Chrome is `159.0.8154.113` |
| Required browser configuration | Enable remote debugging on `chrome://inspect/#remote-debugging`. Operator present to approve **Allow remote debugging?** Default target is the default local Google Chrome profile. `userDataDir` selects another profile |
| Authentication preservation | Documented reuse of already-open tabs and login state |
| Permission scope | Documented profile-level attach. One-tab or one-origin restriction not found |
| Security limitations | Higher-risk than the managed profile. Docs say it can act as the signed-in user. Snapshot password masking is not a tab ACL. Cookie and storage CLI exist and were not executed |
| Local model compatibility | Not runtime-tested. Browser attach does not itself select a cloud model |
| Runtime verification status | Unverified. Personal attach was prohibited. `user` status remained `running: false` |
| Nontechnical user experience | Requires a Chrome inspect-page setting and a blocking consent prompt. Poor fit without guided setup |

### `chrome` extension relay

| Field | Finding |
| --- | --- |
| Supported or unsupported | Documented supported. Runtime unverified. Extension install was not approved |
| Required installation | `openclaw browser extension install`, Chrome Web Store extension, native-host registration. macOS Store flow asks Chrome to install the extension |
| Required browser configuration | Quit and reopen Chrome after Store install, then enable OpenClaw in each profile. Minimum Chrome version in the bundled manifest is 125 |
| Authentication preservation | Documented signed-in tab reuse without the remote-debugging prompt |
| Permission scope | Selected tabs via the OpenClaw tab group, or All tabs with per-tab pause. Incognito and internal pages excluded |
| Security limitations | Debugger, tabs, tabGroups, storage, alarms, and nativeMessaging permissions. All-tabs mode is broader than one authorized mail tab. Pairing strings are secrets |
| Local model compatibility | Not runtime-tested |
| Runtime verification status | Unverified. Enabling the browser plugin started a local extension relay listener on loopback. `chrome` profile status remained `running: false`. No extension was installed |
| Nontechnical user experience | Store install, Chrome restart, and extension enablement. Closer to ordinary software setup than remote debugging, still unfinished on this host |

### Explicit remote CDP or specially launched Chrome

| Field | Finding |
| --- | --- |
| Supported or unsupported | Documented for remote or debug-endpoint browsers |
| Required installation | A Chromium browser already exposing CDP |
| Required browser configuration | Usually `--remote-debugging-port` or an equivalent debug endpoint. Existing-session profiles with explicit `cdpUrl` face extra SSRF restrictions |
| Authentication preservation | Possible if that debug browser is the already authenticated session. An ordinary Chrome started without debugging is not this path |
| Permission scope | Whatever the debug endpoint exposes |
| Security limitations | A debug port is operator-equivalent access to that browser. Docs warn that remote CDP tokens are secrets |
| Local model compatibility | Not runtime-tested |
| Runtime verification status | Unverified. Track A used OpenClaw-owned CDP on the managed profile only |
| Nontechnical user experience | Special launch flags are not an office-worker flow |

### Cookie or profile import

| Field | Finding |
| --- | --- |
| Supported or unsupported | Documented, and prohibited for this product requirement and this phase |
| Required installation | Host-local macOS import path. Native app can offer the same import |
| Required browser configuration | Source Chrome-family profile selection and domain allowlist |
| Authentication preservation | Partial. Cookies only. Local storage and IndexedDB stay behind. Some sessions still re-prompt |
| Permission scope | Imported managed profile, not the live tab |
| Security limitations | Decrypts and copies session cookies. Docs say cookie sync never prints values, and still copies live session cookies |
| Local model compatibility | Not relevant to existing-tab attach |
| Runtime verification status | Not executed. `browser.allowSystemProfileImport` was set false during Track A |
| Nontechnical user experience | Keychain prompt plus a second browser. Violates the no-cookie-copy requirement |

## Distinguishing supported behavior from assumptions

Supported by pinned docs, source, or installed package, without a live attach:

- Three built-in profiles: `openclaw`, `user`, and `chrome`
- Existing-session attach is opt-in and attach-only
- Chrome MCP minimum major version 144 in `doctor-browser.ts`
- Extension Selected-tabs and All-tabs modes in the bundled `tab-access.js`
- Stopping existing-session attach does not close the operator browser
- CLI cookie and storage commands exist for a controlled profile

Not established:

- That attach to this host's already-running Chrome succeeds
- That Yahoo Mail remains authenticated after attach
- That one Yahoo tab can be authorized while other tabs stay invisible
- That cookies, credentials, and history stay inaccessible
- That a nontechnical operator can complete setup
- That local models can drive an attached Yahoo tab

## What this survey does not authorize

- Personal Chrome attach
- Remote-debugging enablement on the operator browser
- Extension installation
- Cookie or credential extraction
- Yahoo Mail access
- Native companion installation
