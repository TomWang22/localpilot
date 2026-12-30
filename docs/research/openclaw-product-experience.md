# OpenClaw product experience

**Phase:** 0B.4 research. This document evaluates OpenClaw from the perspective of a nontechnical office worker.  
**Pinned target:** `v2026.12.21`.  
**Runtime used here:** earlier Phase 0B.1 and 0B.2 Control UI observations, plus this phase’s documentation and installed-package inspection. Official installer, native app, onboarding wizard, and messaging setup were not executed.  
**Classifications:** 1 documentation, 2 source, 3 installed availability, 4 runtime, 5 end-to-end, 6 failed, 7 blocked, 8 not investigated.

## Conclusion

OpenClaw can be operated as a local Gateway with a browser dashboard. The observed and documented experience is still a power-user product.

A nontechnical office worker would need help with compatible Node or a native app install, Gateway token, model choice, local inference, tool permissions, messaging bots, and macOS privacy grants. Cloud providers are presented first. Local models are available and secondary.

LocalPilot requirement PR-018 remains unmet by current evidence.

## Who the product says it is for

Current official homepage docs, fetched 2026-12-26, describe OpenClaw as a self-hosted gateway for developers, power users, and teams. Classification: 1.

The same docs offer a one-command installer and onboarding. Classification: 1. Those paths were not executed. Classification: 8.

## What a technical operator actually did in Phase 0B.1

From `docs/research/phase-0b1-operator-experience.md`, classification 4:

1. Install a compatible Node without changing the machine default.
2. Create dedicated directories and an evaluation token.
3. Approve package lifecycle scripts.
4. Write `gateway.mode=local` configuration.
5. Start the Gateway in the foreground.
6. Open the loopback Control UI and paste the token.
7. Stop with SIGINT.

A nontechnical user following the machine default Node `v22.22.3` would fail the engine check.

## First Control UI session

Observed in 0B.1, classification 4:

- Token prompt before Owner connection
- Empty conversation
- “Choose an account or set up a local model to send messages.”
- Settings as a large sidebar
- Models page lists cloud providers first
- Channels page offers WhatsApp, Telegram, Discord, Slack, Signal, iMessage, and others
- This device settings available only inside the OpenClaw app
- Browser Control UI did not expose device-control toggles

Phase 0B.2 then configured a local model and sent chat messages. Reply quality through OpenClaw was poor. Classification: 4 and 6 for useful conversation quality on `llama3.2:1b`.

## Installation choices an office worker would face

| Choice | Why it is hard | Classification |
| --- | --- | --- |
| CLI versus native app | Computer use and Mac permissions are documented around the signed app | 1 |
| Node version | Current release needs Node 24.16+ or 26.1+ | 1, 4 |
| Cloud versus local model | Cloud sign-in is the visible default path | 4 |
| Tool profile | Full, coding, messaging, and minimal profiles change what the agent can do | 1, 4 |
| Channel plugin install | Most priority channels are install-on-demand | 2, 3 |
| OS permissions | Screen Recording, Accessibility, Event Posting | 1 |
| Background service | Onboarding can install a daemon | 1 |

## Everyday operation

Documented everyday surfaces: Control UI chat, messaging channels, automations, Skill Workshop, memory pages. Classification: 1.

0B.3 showed that default Tool Search orchestration was unreliable on the available small local models. A nontechnical user would see failed or looping tool behavior rather than a clear “this model cannot do this task” explanation. Classification: 4.

Local Word and Excel files are not first-class documents. An office worker who drops a spreadsheet into chat would not get automatic extraction from the installed core package. Classification: 2 and 3. Runtime of that missing-parser path is 8.

Computer use requires a vision-capable model. The current evaluation models are text/tool models. An office worker who selected `llama3.2:3b` would not get desktop control. Classification: 2 for the vision gate; runtime of that missing-tool path 8.

A CLI-only macOS install is also incomplete for desktop control. CUA on Darwin requires the companion app's driver endpoint, and Peekaboo requires OpenClaw.app. Neither the app nor that endpoint is present on this host. Classification: 2 and 3.

## Supervision and interruption

Documented Take control, permission modes, exec approvals, and `ask_user` exist. Classification: 1.

0B.1 observed composer permission modes: Agent default, Read only, Ask me, Auto-review, Full access. Classification: 4.

Whether an office worker can discover and use those controls during a long task is 8.

## Learning and correction

Skill Workshop has a Control UI for learned skills, drafts, history, undo, and learning mode. Classification: 1.

Default learning mode applies changes immediately. That is convenient and also surprising if a skill changes without a clear approval step. Classification: 1.

Runtime of that UI on this host is 8.

## Messaging setup

Telegram is documented as the fastest channel because it is bundled and needs a bot token. Classification: 1.

Creating a bot, storing a token, approving pairing, and understanding that messages leave the machine are all operator tasks. Classification: 1.

Teams requires a public HTTPS endpoint. Classification: 1.

No channel was connected. Classification: 7 under current authorization.

## Failure and recovery

0B.1 verified clean foreground stop and restart. Classification: 4.

0B.2 verified that stopping Ollama produced a local connection failure and no cloud fallback. Classification: 4.

Doctor, backup, and update flows are documented and unexecuted. Classification: 1 and 8.

Restart recovery asks the agent to continue interrupted work. An office worker would still need to inspect whether an email, file write, or desktop action already happened. Classification: 1.

## Privacy experience

Loopback bind and token auth were observed. Classification: 4.

Catalog fetches and telemetry/update jobs still occurred. Classification: 4 partial.

Screenshots go to the model. If the model is local, that can stay local. If the model is cloud, screenshots leave the machine. Classification: 1.

Memory and skills are local files. Classification: 1.

## What would need to be true for LocalPilot reuse

OpenClaw’s Control UI and Gateway can be studied as a reference. Direct reuse for nontechnical office work would still need:

- a guided local-model path that does not start with cloud sign-in
- a clear capability explanation when the selected model cannot see the screen
- narrower default tool exposure for small local models
- consequential-action approval that does not disappear after one computer-use authorization
- installation that does not require the user to understand Node, tokens, and plugin packaging

Those are product gaps, not runtime proofs that OpenClaw cannot be wrapped.

## Unresolved questions

- Does the official macOS app onboarding hide the Node and token complexity?
- Can a first-run office worker complete local inference setup without cloud accounts?
- Does the Control UI explain vision-model requirements before a desktop task fails?
- How much of Skill Workshop is understandable without CLI terms?
