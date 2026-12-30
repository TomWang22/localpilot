# OpenClaw messaging investigation

**Phase:** 0B.4 source, installed-release, and documentation research.  
**Pinned target:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Constraint:** no real messaging account was connected. No bot token was created.  
**Classifications:** 1 documentation, 2 source, 3 installed availability, 4 runtime, 5 end-to-end, 6 failed, 7 blocked, 8 not investigated.  
**Prior record:** `docs/research/openclaw-messaging-analysis.md` remains the Phase 0A transport analysis. This file updates packaging, installed availability, and supervision features.

## Conclusion

OpenClaw is a multi-channel Gateway. Messaging is a supervision plane: inbound chat can start or continue an agent session, and outbound chat can carry replies, status, and some approval prompts.

Private-network friendliness depends on the channel transport. Telegram long polling, Discord Gateway sockets, and Slack Socket Mode can avoid a public inbound webhook. Microsoft Teams, as documented, needs a reachable HTTPS endpoint. WhatsApp, Signal, iMessage, and WeChat use linked-device, native, or external integrations with extra terms and credential risk.

Email is not a chat channel in the pinned channel index. The bundled IMAP plugin is a new-mail trigger.

Runtime delivery, pairing rejection, attachment handling, and approval forwarding are 8 or 7 in this phase.

## Shared controls

`docs/channels/pairing.md` documents DM policies:

| Policy | Documented behavior |
| --- | --- |
| `pairing` (default) | Unknown senders get a code. The message is not processed until approval |
| `allowlist` | Unknown senders are blocked |
| `open` | Anyone can DM if `allowFrom` includes `*` |
| `disabled` | Inbound DMs are ignored |

Classification: 1. Runtime unknown-sender rejection: 8.

`docs/tools/ask-user.md` lists structured questions on Discord, Slack, Telegram, and WebChat. WhatsApp, Signal, and iMessage are listed among surfaces that fall back to ordinary text. Classification: 1.

`docs/tools/exec-approvals.md` documents approval forwarding to chat channels. Classification: 1. Runtime 8.

Messages still traverse the third-party platform. A loopback Gateway does not make Telegram, Discord, or Slack content local-only.

## Installed-release availability

Core installed dist contains `telegram`, `imap`, and `x`. It does not contain `discord`, `slack`, `msteams`, `whatsapp`, `signal`, or `imessage`. Classification: 3.

Installed `dist/extensions/x/openclaw.plugin.json` identifies channel `x` as “X (Twitter)” and sets `activation.onStartup: false`. Classification: 3. X was not in the LocalPilot messaging target list and was not runtime-tested.

Root package excludes include those official plugins. Classification: 2.

`dist/config-doctor/<channel>.js` snippets exist for some unbundled channels. Those files are not evidence that the channel plugin is installed.

Teams setup docs in the pinned tree still say Teams ships as a bundled plugin. Packaging and the installed core package disagree. That conflict remains from Phase 0A.

Pinned Discord setup docs walk through Developer Portal setup and do not lead with `openclaw plugins install`. The channel catalog says official plugins install with `openclaw plugins install @openclaw/<id>` or during onboarding. Classification: 1.

## Telegram

| Topic | Finding | Classification |
| --- | --- | --- |
| Official API | Telegram Bot API | 1 |
| Packaging | Bundled; installed dist present | 1, 2, 3 |
| Setup | Bot token from BotFather; `openclaw channels add --channel telegram --token ...` | 1 |
| Inbound | Long polling default; webhook optional | 1, 2 from Phase 0A source |
| Pairing | Default DM policy pairing | 1 |
| Attachments | Documented media, albums, audio, video | 1 |
| Supervision | Streaming previews, exec approvals, Control UI Mini App | 1 |
| Privacy | Telegram relays message content | 1 |
| Public inbound | Not required for long polling | 1 |
| Runtime | 8 | No token used |

Telegram remains the least complicated documented first channel. It is still a public messaging network.

## Discord

| Topic | Finding | Classification |
| --- | --- | --- |
| Packaging | Official plugin; core dist absent | 1, 2, 3 |
| Auth | Bot token; privileged intents documented | 1 |
| Inbound | Discord Gateway WebSocket | 1, 2 from Phase 0A |
| Pairing / allowlists | Documented | 1 |
| Attachments | Documented in channel messaging docs | 1 |
| Public inbound | Not required for Gateway connection | 1 |
| Runtime | 8 | Plugin not installed in this evaluation prefix |

## Slack

| Topic | Finding | Classification |
| --- | --- | --- |
| Packaging | Official plugin; core dist absent | 1, 2, 3 |
| Auth | Bot token and app-level token for Socket Mode | 1 |
| Inbound | Socket Mode default; HTTP and relay also implemented | 1, 2 from Phase 0A |
| Approvals | Channel docs and exec-approval forwarding | 1 |
| Public inbound | Not required for Socket Mode | 1 |
| Runtime | 8 | |

## Microsoft Teams

| Topic | Finding | Classification |
| --- | --- | --- |
| Packaging | In-tree plugin; core dist absent; docs conflict on “bundled” | 1, 2, 3 |
| Auth | App ID, secret, tenant ID | 1 |
| Inbound | Teams POSTs to a reachable HTTPS endpoint `/api/messages` | 1 |
| Setup | Current docs: Teams cannot reach localhost; use a tunnel for local development | 1 |
| Attachments | DM attachments supported; channel/group files need Graph permissions | 1 |
| Approvals | Adaptive Card approval prompts documented | 1 |
| Public inbound | Required as documented | 1 |
| Runtime | 7 | Public exposure is outside this phase |

Teams remains a poor fit for a fully private-network LocalPilot deployment unless a public relay is accepted.

## WhatsApp

| Topic | Finding | Classification |
| --- | --- | --- |
| Packaging | Official plugin; core dist absent | 1, 2, 3 |
| Mechanism | WhatsApp Web via Baileys `7.0.0-rc14`. Docs: no Twilio WhatsApp channel | 1, 2 |
| Auth | QR or pairing-code linked device. Docs store credentials under the state credentials directory for the account | 1 |
| License note | Pinned changelog previously externalized WhatsApp because the Baileys chain used GPL-licensed libsignal. Current pinned lockfile records `libsignal@6.0.0`. The license file of that dependency was not opened in this clone | 2 partial |
| Terms | Unofficial protocol; account and redistribution risk | 1 / unresolved legal review |
| Runtime | 8 | |

## Signal

| Topic | Finding | Classification |
| --- | --- | --- |
| Packaging | Official plugin; core dist absent | 1, 2, 3 |
| Mechanism | `signal-cli` daemon or REST container | 1 |
| Media cap | `channels.signal.mediaMaxMb` default 8; `ignoreAttachments` skips downloads | 1 |
| Local daemon exposure | Docs warn that a loopback HTTP bind does not stop another local OS user from reaching an unauthenticated daemon | 1 |
| Number model | Docs recommend a separate bot number | 1 |
| Structured `ask_user` | Not in the structured-question surface list | 1 |
| Runtime | 8 | |

## iMessage

| Topic | Finding | Classification |
| --- | --- | --- |
| Packaging | Official plugin; core dist absent | 1, 2, 3 |
| Mechanism | `imsg` JSON-RPC on a signed-in Mac | 1 |
| BlueBubbles | Removed | 1 |
| Host requirement | macOS Messages host | 1 |
| Attachments | Inbound attachment ingestion is off by default until `channels.imessage.includeAttachments: true` | 1 |
| Private API | Docs say recommended native actions need SIP disabled and helper injection. Basic mode works without SIP changes and is limited to text and media send/receive | 1 |
| Runtime | 8 | |

## Email

| Topic | Finding | Classification |
| --- | --- | --- |
| Chat channel | No email entry in `docs/channels/index.md` | 1 |
| IMAP plugin | Bundled trigger; installed; `enabledByDefault: false` | 1, 2, 3 |
| IMAP behavior | Watches new mail; ignores messages already present at first start; does not send or change flags | 1 |
| Gmail | Pub/Sub plus `gog` and an HTTPS hook | 1 |
| Mailbox search tool | No first-party historical search tool found | 2 absence |
| Runtime | 8 | Personal email forbidden |

RW-01 cannot assume the official IMAP plugin can review an existing inbox.

## WeChat

Pinned `docs/channels/wechat.md` documents external plugin `@tencent-weixin/openclaw-weixin`. Direct chats and media are supported. Group chats are not advertised. Classification: 1. Plugin source was not cloned. Runtime 8.

The same docs warn that plugin version `2.4.8` does not register an OpenClaw pairing adapter. If the legacy allowlist is empty and no scanner user ID is saved, that version can admit any sender whose message reaches the plugin. Classification: 1. This is a documentation claim about an external package, not a LocalPilot runtime result.

## Supervision features for later RW-06

| Need | Documented support | Classification | Gap |
| --- | --- | --- | --- |
| Task delegation | Inbound channel message starts an agent turn | 1 | Runtime 8 |
| Status reporting | Channel streaming and replies | 1 | Runtime 8 |
| Approval forwarding | Exec approvals to chat | 1 | Computer-use actions lack per-action approval |
| Pause and resume | Session steer/queue tools exist; channel coverage varies | 1 | Runtime 8 |
| Attachment handling | Channel-specific | 1 | Runtime 8 |
| Unknown-sender rejection | Pairing and allowlists | 1 | Runtime 8 |
| Privacy boundary | Platform sees content; Gateway can stay private | 1 | Product policy still needed |

## Unresolved questions

- Can Teams be operated without a public webhook on the pinned release?
- Does Telegram pairing rejection work with a disposable bot in a later approved phase?
- Which approval prompts are safe to send through a third-party messenger?
- What license applies to the published WhatsApp plugin dependency `libsignal@6.0.0`?
