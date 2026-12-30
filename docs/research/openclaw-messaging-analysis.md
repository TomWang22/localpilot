# OpenClaw messaging channel analysis

**Target:** OpenClaw `v2026.12.21`  
**Phase 0A constraint:** no real messaging accounts were connected.  
**Evidence:** OpenClaw source, OpenClaw channel docs, and platform operator docs. Runtime reconnection, rate-limit, and delivery behavior were not verified.

## Scope

Priority channels:

- Telegram
- Discord
- Slack
- Microsoft Teams
- WhatsApp
- Signal
- iMessage
- WeChat

OpenClaw’s in-tree channel list is larger. `docs/channels/index.md` also lists SMS, Matrix, LINE, and many others. Those are out of scope for this first analysis except as a statement that the plugin surface is broader than the priority set.

## Packaging in this tag

Source inspection of `v2026.12.21` distinguishes distribution class from the SDK helper name `defineBundledChannelEntry`.

| Channel | In-tree source | Distribution evidence |
| --- | --- | --- |
| Telegram | `extensions/telegram` | Docs mark it bundled. `docs/plugins/reference/telegram.md` says “included in OpenClaw”. Root `package.json` does not exclude `dist/extensions/telegram/**` |
| Discord | `extensions/discord` | Official install-on-demand plugin. Root `package.json` excludes `!dist/extensions/discord/**`. Catalog `@openclaw/discord` |
| Slack | `extensions/slack` | Official install-on-demand plugin. Excluded from core dist. Catalog `@openclaw/slack` |
| Microsoft Teams | `extensions/msteams` | Official install-on-demand plugin. Excluded from core dist. Catalog `@openclaw/msteams`. `docs/channels/msteams/setup.md` still says Teams “ships as a bundled plugin”; that disagrees with packaging, `docs/channels/index.md`, and `docs/plugins/reference/msteams.md` |
| WhatsApp | `extensions/whatsapp` | Official install-on-demand plugin. Excluded from core dist. Catalog `@openclaw/whatsapp` |
| Signal | `extensions/signal` | Official install-on-demand plugin. Excluded from core dist. Catalog `@openclaw/signal` |
| iMessage | `extensions/imessage` | Official install-on-demand plugin. Excluded from core dist. Catalog `@openclaw/imessage` |
| WeChat | No `extensions/wechat` or `extensions/openclaw-weixin` | External catalog entry `@tencent-weixin/openclaw-weixin`, source `external`, channel id `openclaw-weixin` |

## Shared integration pattern

OpenClaw channels are plugins that register channel runtime with the Gateway. Sessions, access control, and routing live in the Gateway. Channel plugins translate platform events into inbound messages and send outbound replies.

Session keys are built by `buildAgentSessionKey` in `src/routing/resolve-route.ts`. Documented defaults collapse many DMs onto the agent main session and isolate groups, for example `agent:<agentId>:whatsapp:group:<jid>`.

Documented DM access includes pairing and allowlists. This is documented behavior, not a Phase 0A runtime result.

Public inbound exposure depends on the channel transport, not on the Gateway bind mode. A Gateway can stay on a private network and still reach a public messaging platform through outbound connections. That does not remove the platform’s visibility into message content.

## Telegram

| Topic | Finding |
| --- | --- |
| Official API | Yes. Telegram Bot API |
| OpenClaw mechanism | Bundled first-party channel plugin `extensions/telegram`, using grammY |
| Authentication | Bot token from BotFather |
| Incoming delivery | Default long polling (`getUpdates` in `extensions/telegram/src/telegram-ingress-worker.runtime.ts`). Webhook mode is also documented |
| Outgoing delivery | Bot API send methods through the plugin |
| Session routing | Core `buildAgentSessionKey`; Telegram helpers include `extensions/telegram/src/dm-session-key.ts`. Forum topics are documented to append `:topic:<threadId>` |
| Rate limits | Telegram Bot FAQ: about 1 message/second per chat, about 30/second globally for free broadcasts, 20 messages/minute in groups. Source throttler in `extensions/telegram/src/grammy-api-throttler.ts` uses a global Bottleneck reservoir of 30 refreshed every 1000 ms, plus per-chat groups with `minTime: 1000` |
| Reconnection / retry | Polling lease and persisted update offset exist in source (`polling-lease.ts`, `update-offset-store.ts`). Restart backoff in `polling-session-restart-policy.ts` starts at 30s and caps at 600s. Runtime recovery unverified |
| Privacy | Bot API traffic goes to Telegram. Long polling avoids a public webhook, but Telegram still relays messages |
| Terms / distribution | Bot API is an official public bot interface. Commercial use still depends on Telegram terms; those terms were not legally reviewed in Phase 0A |
| Public inbound exposure | Not required for long polling. Required for webhook mode unless a public relay is used |

OpenClaw Telegram docs state long polling is the default and that secrets remain on the Gateway host.

## Discord

| Topic | Finding |
| --- | --- |
| Official API | Yes. Discord Bot / Gateway API |
| OpenClaw mechanism | Official install-on-demand plugin `extensions/discord` with an internal Gateway WebSocket client (`extensions/discord/src/internal/gateway.ts`) |
| Authentication | Bot token; privileged intents documented |
| Incoming delivery | Persistent outbound WebSocket to Discord Gateway (`wss://gateway.discord.gg/` default in `internal/gateway.ts`). No public messaging webhook is required |
| Outgoing delivery | Discord REST API |
| Session routing | Documented guild/channel/thread keys plus OpenClaw allowlists and pairing. Helpers include `extensions/discord/src/outbound-session-route.ts` |
| Rate limits | Discord REST and Gateway rate limits apply. OpenClaw-specific enforcement was not runtime-tested |
| Reconnection / retry | `GatewayPlugin` tracks reconnect attempts; `MAX_RECONNECT_ATTEMPTS = 50` in `internal/gateway.ts`. Unverified at runtime |
| Privacy | Discord servers and APIs see message content |
| Terms / distribution | Official bot apps are the supported path. Store or privileged-intent review may apply. Legal review not performed |
| Public inbound exposure | Not required for Gateway connection |

## Slack

| Topic | Finding |
| --- | --- |
| Official API | Yes. Slack Events API, Web API, Socket Mode |
| OpenClaw mechanism | Official install-on-demand plugin `extensions/slack`. Socket Mode is the documented default. Source supports `socket`, `http`, and `relay` modes |
| Authentication | Bot token (`xoxb-`) and app-level token (`xapp-`) with `connections:write` for Socket Mode |
| Incoming delivery | Socket Mode WebSocket by default. HTTP Request URLs and relay mode are also implemented |
| Outgoing delivery | Slack Web API |
| Session routing | `extensions/slack/src/monitor/workspace-routing.ts`. Documented thread keys append `:thread:<threadTs>` |
| Rate limits | Slack API rate limits apply. Runtime unverified |
| Reconnection / retry | `SLACK_SOCKET_RECONNECT_POLICY` in `extensions/slack/src/monitor/reconnect-policy.ts`: initial 2s, max 30s, factor 1.8, jitter 0.25. Unverified at runtime |
| Privacy | Slack workspace and Slack infrastructure see message content |
| Terms / distribution | Slack apps can be private or distributed. Marketplace distribution has additional review. Not legally reviewed |
| Public inbound exposure | Not required for Socket Mode or documented relay mode. Required for HTTP request URLs unless a public relay is used |

## Microsoft Teams

| Topic | Finding |
| --- | --- |
| Official API | Yes. Azure Bot Framework / Microsoft Bot Framework |
| OpenClaw mechanism | Official install-on-demand plugin `extensions/msteams`. Setup docs still call it bundled; packaging and the plugin reference disagree |
| Authentication | App ID, app password/secret, tenant ID documented |
| Incoming delivery | Official setup docs: Teams POSTs to a reachable HTTPS endpoint. Current documented path is `/api/messages` on the Gateway port. `3978` remains a legacy webhook pin and is still published by `docker-compose.yml`. Source inspection found webhook route handling in `extensions/msteams/src/webhook-route.ts` and `monitor.ts`. No Teams socket-mode client was found |
| Outgoing delivery | Bot Framework connector APIs |
| Session routing | Documented keys include `agent:<agentId>:msteams:channel:<conversationId>` and `agent:<agentId>:msteams:group:<conversationId>` |
| Rate limits | Microsoft Bot Framework limits apply. Runtime unverified |
| Reconnection / retry | Webhook request handling, not a long-lived inbound socket, based on inspected docs/source |
| Privacy | Microsoft cloud and the tenant see message content |
| Terms / distribution | Azure Bot registration and possibly org app policies. Commercial distribution needs legal review |
| Public inbound exposure | **Yes, in the documented OpenClaw integration.** Setup docs state that Teams cannot reach localhost and instruct operators to use a Dev Tunnel, ngrok, or Tailscale Funnel. Production setup uses a public HTTPS messaging endpoint. This conflicts with a fully private-network deployment unless a public relay is accepted |

## WhatsApp

| Topic | Finding |
| --- | --- |
| Official API | WhatsApp Business Platform / Cloud API exists as a separate Meta product |
| OpenClaw mechanism | Official install-on-demand plugin `extensions/whatsapp` using **Baileys** `7.0.0-rc14` (unofficial linked-device / WhatsApp Web protocol). Official docs state the channel is Baileys-based and that the current plugin does not include a Twilio WhatsApp path |
| Authentication | QR or pairing-code login as a linked device. Credentials stored in the OpenClaw state directory |
| Incoming delivery | Baileys websocket events, including `messages.upsert` |
| Outgoing delivery | Linked-device send path |
| Session routing | Docs: DMs follow `session.dmScope`; groups use `agent:<agentId>:whatsapp:group:<jid>` |
| Rate limits | WhatsApp anti-abuse limits apply and are unofficially enforced. Runtime unverified |
| Reconnection / retry | `extensions/whatsapp/src/reconnect.ts` `DEFAULT_RECONNECT_POLICY`: initial 2s, max 30s, factor 1.8, jitter 0.25, `maxAttempts: 12`. Runtime unverified |
| Privacy | Messages traverse WhatsApp/Meta infrastructure. Linked-device credentials are highly sensitive |
| Terms / distribution | Unofficial protocol use is a commercial and account-ban risk. Meta terms were not legally reviewed. This is a material LocalPilot risk |
| Public inbound exposure | Not required for the linked-device session. Account and network reachability to WhatsApp are required |

## Signal

| Topic | Finding |
| --- | --- |
| Official API | No general public bot API equivalent to Telegram bots |
| OpenClaw mechanism | In-tree plugin `extensions/signal`. Official docs describe Signal as a downloadable channel plugin (`@openclaw/signal`). The Gateway talks to `signal-cli` over HTTP, either a native daemon or a `signal-cli` REST container |
| Authentication | Registered Signal account on `signal-cli`; phone number identity |
| Incoming delivery | Native path streams `signal-cli` SSE events; container path uses a receive websocket. Implemented in `extensions/signal/src/client.ts` and `client-container.ts` |
| Outgoing delivery | `signal-cli` send path |
| Session routing | Docs: DMs share the agent main session; groups use `agent:<agentId>:signal:group:<groupId>` |
| Rate limits | Signal client/server limits and account-reputation limits. Runtime unverified |
| Reconnection / retry | `extensions/signal/src/sse-reconnect.ts` default backoff: initial 1s, max 10s, factor 2, jitter 0.2. Runtime unverified |
| Privacy | Signal provides end-to-end encryption between clients. `signal-cli` holds account keys on the host |
| Terms / distribution | Signal Terms of Service were fetched from https://signal.org/legal/. That page states users must follow the terms and that Signal may terminate access. Use of an unofficial automation client, and any commercial redistribution, need legal review. Phase 0A does not conclude that Signal automation is permitted |
| Public inbound exposure | Not typically required for a linked/registered `signal-cli` client with outbound connectivity |

## iMessage

| Topic | Finding |
| --- | --- |
| Official API | No public iMessage server API for third-party bots |
| OpenClaw mechanism | Official install-on-demand plugin `extensions/imessage` using the external `imsg` helper over JSON-RPC stdio (`extensions/imessage/src/client.ts`) |
| Authentication | A Mac signed into Messages with an Apple ID |
| Incoming delivery | JSON-RPC `watch.subscribe` from `imsg`, handled in `extensions/imessage/src/monitor/monitor-provider.ts` |
| Outgoing delivery | `imsg` sends through the local Messages stack |
| Session routing | Docs: DMs use the agent main session by default; groups use `agent:<agentId>:imessage:group:<chat_id>` |
| Rate limits | Apple-side and Messages-app limits. Source also has a loop limiter of 5 hits / 60s per conversation in `extensions/imessage/src/monitor/loop-rate-limiter.ts`. Runtime unverified |
| Reconnection / retry | `watch.subscribe` startup retries up to 3 times. Bridge recovery exists in source. Runtime unverified |
| Privacy | Messages leave the Mac through Apple’s iMessage service. Local database access is highly sensitive |
| Terms / distribution | Apple does not offer a public iMessage bot API. Automation of a consumer Apple ID is a terms and account-risk issue. Legal review not performed |
| Public inbound exposure | Not required. A signed-in Mac with Messages is required |

## WeChat

| Topic | Finding |
| --- | --- |
| Official API | WeChat/Tencent ecosystems have official APIs in some products; OpenClaw’s documented channel is not an in-tree first-party plugin |
| OpenClaw mechanism | **External plugin** `@tencent-weixin/openclaw-weixin`, documented at https://docs.openclaw.ai/channels/wechat. Not present as a first-party plugin in the inspected OpenClaw tree |
| Authentication | QR login on the Gateway host; credentials stored in `~/.openclaw` by default |
| Incoming delivery | Documented as plugin-owned Tencent iLink monitoring. Direct chats and media are supported; group chats are not advertised |
| Outgoing delivery | Plugin-specific |
| Session routing | Direct-message sessions; docs recommend `session.dmScope=per-account-channel-peer` for multiple accounts |
| Rate limits | Tencent platform limits. Unverified |
| Reconnection / retry | Unverified; plugin source was not cloned in Phase 0A |
| Privacy | WeChat/Tencent infrastructure sees message content |
| Terms / distribution | Tencent terms and plugin version compatibility apply. Docs warn that plugin `2.4.8` does not support OpenClaw pairing |
| Public inbound exposure | Unverified without plugin source inspection |

The WeChat plugin was not installed. Docs were the only Phase 0A evidence.

## Cross-channel comparison

| Channel | Official API | OpenClaw path | Private-network friendly inbound | Principal LocalPilot concern |
| --- | --- | --- | --- | --- |
| Telegram | Yes | Bundled Bot API, long poll | Yes, with long polling | Messages transit Telegram |
| Discord | Yes | Official plugin, Gateway WS | Yes | Messages transit Discord |
| Slack | Yes | Official plugin, Socket Mode | Yes | Messages transit Slack |
| Teams | Yes | Official plugin, webhook | No, as documented | Public HTTPS endpoint |
| WhatsApp | Business API exists; OpenClaw uses unofficial protocol | Official plugin, Baileys | Yes, linked device | Terms and account risk |
| Signal | No public bot API | Official plugin, `signal-cli` | Yes | Unofficial client / terms |
| iMessage | No public bot API | Official plugin, `imsg` | Yes, on a signed-in Mac | Apple platform restriction |
| WeChat | Limited / product-specific | External Tencent plugin | Unverified | External plugin, pairing gap |

## Product implications

1. Official bot APIs with outbound sockets or long polling are the least incompatible with private-network deployment: Telegram long polling, Discord Gateway, Slack Socket Mode.
2. Teams, as documented by OpenClaw, requires public inbound HTTPS.
3. WhatsApp, Signal, iMessage, and WeChat depend on unofficial, native, or third-party integrations with elevated terms and credential risk.
4. Messaging is a convenience plane. Privileged approval and desktop control must not be implied solely by a chat message.
5. LocalPilot should keep local pairing as the primary control path even if messaging is added later.

## Open questions

- Which channels, if any, can LocalPilot support without unofficial protocols?
- Can Teams be used without a public webhook?
- What content, attachments, and approval prompts are safe to send through third-party messengers?
- What egress policy is required if messaging is optional and disabled by default?
- What legal review is required before any commercial distribution that includes these channels?
