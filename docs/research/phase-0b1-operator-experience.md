# Phase 0B.1 operator experience

**Status:** isolated install, foreground start, Control UI inspection, shutdown, and restart were executed.  
**Evidence class:** runtime observation, plus earlier documentation notes where a path was not used.

No model was configured. No chat message was sent. No messaging account was connected. No desktop permission was granted.

## What the operator actually had to do

This evaluation did not use the official installer or onboarding wizard. A technical operator had to:

1. Install a compatible Node without changing the existing default.
2. Create dedicated directories and an evaluation token.
3. Approve package lifecycle scripts through project npm configuration.
4. Write an explicit local Gateway config, because start requires `gateway.mode=local`.
5. Start the Gateway in the foreground with an allowlisted environment.
6. Open `http://127.0.0.1:18791/` and paste the evaluation token.
7. Stop the process with SIGINT.

A nontechnical user following only the current shell `node -v` would still see the unchanged default `v22.22.3`, which cannot run this release.

## Installation experience

The successful install used Node `v26.15.1` and npm `11.21.3`. It finished in about 22 seconds and printed a deprecation warning plus an `allowScripts` warning for `esbuild` and `protobufjs`. The CLI then reported `OpenClaw 2026.12.21 (65b513a)`.

The official one-command installer, global install, and daemon install were not run.

## First Control UI session

Unauthenticated visit to the Control UI asked for the Gateway token. After the token was entered, the session connected as Owner.

Observed chat state:

- Empty conversation
- Prompt: “Choose an account or set up a local model to send messages.”
- `/models` and `/help` suggested
- No model configured

The composer permission menu showed Agent default, Read only, Ask me, Auto-review, and Full access. Those choices were not changed.

Main navigation observed: Sessions, People, Automations, Customize, Usage, Pages. Pages included Automations, Customize, Dashboards, Meetings, Portals, Systems, and Usage.

`/settings` redirected to `/chat/main`. Settings itself is a large sidebar, not a single form.

## Settings screens inspected

| Screen | Observed operator experience |
| --- | --- |
| Models | Cloud providers are listed first, including Copilot, Google, OpenAI, OpenRouter, xAI, and Anthropic. Local discovery is a separate **Find local models** action. A Pull form exists for llmman or Ollama and was not used. Default model was **Not set**. |
| Agents / Tools | Profile `minimal`, source Global default, **3/78** tools enabled. Presets: Minimal, Coding, Messaging, Full, Inherit. Tool preview failed to load for the current session. GitHub account was unverified. |
| Channels | “No channels yet.” Setup buttons were present for WhatsApp, Telegram, Discord, Google Chat, Slack, Signal, iMessage, Nostr, and more. None were opened. |
| Gateway | Showed Connected `127.0.0.1:18791`, Token, and Gateway URL `ws://127.0.0.1:18791`. Secret field was present and was not revealed. |
| Privacy & security | Token auth; network access **This computer only**; commands blocked by default; tools Minimal; exec and plugin approval forwarding Disabled; install policy Disabled. |
| This device | “These settings are only available inside the OpenClaw app.” Browser Control UI did not expose device-control toggles. |
| Sessions | “No active sessions.” New session was available and was not used. |
| Plugins | Long installed list. Browser and Telegram showed Disabled. Many provider and capability plugins showed Enabled, including Bonjour, CUA Computer, Ollama, OpenAI, and Anthropic. |

The Models page makes cloud sign-in the most visible path. Local inference is available but secondary. That is a product-onboarding risk for a local-first assistant.

## Permissions

No macOS TCC prompt appeared during this browser Control UI inspection. Computer-use tools were disabled in config and absent from the enabled tool count. The native app permission flow was not executed.

## Start and stop

Foreground start printed verbose startup phases and then `[gateway] ready`. Stop was SIGINT in the same foreground process. Both stops completed cleanly and released port `18791`. Restart reused the same config and token. No background-service prompt appeared because daemon install was never invoked.

## Difficult or surprising choices

- Compatible Node must be selected explicitly; the machine default remains Node 22.
- npm 11 project installs need lifecycle-script policy, and warnings can appear even after scripts run.
- Isolated path variables work, but the product still loads many plugins by default.
- The Control UI is broad: models, channels, plugins, devices, cloud workers, and security are all one click away.
- Local model setup is blocked until the operator chooses a provider. That step was intentionally not taken.

## Classification

| Experience area | Classification |
| --- | --- |
| Host prerequisite gap, Node 22 | Runtime verified |
| Dedicated Node install | Runtime verified |
| Published-package install | Runtime verified |
| Manual isolated config | Runtime verified |
| CLI onboarding wizard | Not tested |
| Official installer script | Not tested |
| Dashboard first-run and token prompt | Runtime verified |
| Settings and navigation inspection | Runtime verified |
| Model configuration | Not tested |
| Permission prompts | Runtime verified: none shown in the browser Control UI |
| Failure recovery | Not tested |
| Start/stop/restart | Runtime verified |
