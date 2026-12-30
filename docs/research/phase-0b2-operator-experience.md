# Phase 0B.2 operator experience

**Status:** local-model setup, Control UI chat, session inspection, a second conversation, Gateway restart, and an Ollama-unavailable failure were executed.  
**Evidence class:** runtime observation. Tokens are omitted.

Skill Workshop, memory-learning, and autonomous workflows were not started.

## What a nontechnical user would need to understand

1. A compatible Node version is required. The machine login defaults remain Node 22 in bash/fnm and Homebrew Node 26.8.1 in zsh. This evaluation used a dedicated Node 26.15.1 binary.
2. The Gateway token is required on first Control UI visit. After restart, this browser session reconnected without a new token prompt.
3. Local inference needs a running local model server. If Ollama is stopped, OpenClaw reports that Ollama is not responding.
4. Choosing a local model is not the same as getting a useful reply. This 1B model often answered with tool-shaped JSON instead of the requested sentence.
5. Conversation history can survive a Gateway restart. That history is not the same as learned procedural knowledge.
6. OpenClaw still shows a large settings surface: models, plugins, sessions, and other pages. Cloud providers remain easy to find.

## Local-model setup

The Gateway started with `agent model: not configured`. Packaged docs describe first-run **Find local models** for Ollama, LM Studio, and llama.cpp.

What was observed:

| Question | Result |
| --- | --- |
| Was the existing Ollama runtime discovered? | Runtime verified for the setup probe: OpenClaw ran `probe-setup-inference` against `ollama/llama3.2:1b`. |
| Were installed models detected automatically in CLI listing? | No. Before explicit provider config, `models list` showed only `llama-cpp/gemma-4-e4b-it-q4_k_m`. |
| Was manual provider configuration required? | Yes. `models set` saved the default model, but auth remained indeterminate until `models.providers.ollama` used `baseUrl` `http://127.0.0.1:11434` and marker `ollama-local`. |
| Was the model identified as text-only? | Yes, after explicit config: `models list` reported input `text`. |
| Were context limits configurable? | Yes. 2048 and 4096 were rejected. 8192 was accepted. |
| Could cloud fallback be explicitly disabled? | Yes. Fallbacks remained 0. Failure logs recorded `next=none`. |
| Did configuration persist across Gateway restart? | Yes. After restart the default remained `ollama/llama3.2:1b`, context `8k/131k`, and auth marker `ollama-local`. |

Control UI **Test & use** completed a real local inference, then failed to save:

```text
skill-workshop plugin policy written while Skill Workshop was built in must be migrated first
```

The evaluation continued through CLI. A nontechnical user who only used the Control UI save path would have been blocked at that point.

Human-facing recovery used in this evaluation:

1. Keep Ollama running on loopback.
2. Set the default model to `ollama/llama3.2:1b`.
3. Add an explicit local Ollama provider with the local marker, not a cloud key.
4. Raise the context bound above OpenClaw’s injected prompt size.
5. Leave fallbacks empty.

## Conversation and streaming

A main-session message was sent from the Control UI:

```text
Hello. Please reply with one short sentence confirming you received this local evaluation message.
```

Observed UI states included waiting for a response, assistant working, and **Stop**. The visible result was not a clean sentence. The UI showed a failed tool chip, a quoted model fragment, and:

```text
Current Conversation State: Message sent: Yes; Text reply allowed: No; Final reply: NO_REPLY
```

Prompt budget in that session was shown as `5k / 6.1k · 82%`. Gateway dispatch completed in 8777 ms. Ollama served two `/api/chat` calls for that turn, 4.771 s and 2.989 s.

Streaming was observable as in-progress UI states. A precise first-token timestamp was unavailable from the retained records.

## Session inspection

CLI `sessions list --json` worked and reported model `llama3.2:1b`, provider `ollama`, and `contextTokens` 8192. CLI `sessions describe` does not exist in this release.

After the prompt suite and UI chats, session listing showed failed 2048 and 4096 attempts, successful 8192 CLI sessions, the main UI session, and later a separate dashboard session.

## Separate conversation

A second Control UI conversation was created at `/chat/main/separate-8e0a024d09bb46eeb63623d03fbe7b25`.

Prompt:

```text
This is a separate local evaluation conversation. Reply with the single word: separate.
```

Actual reply:

```text
{ "name": "dispatch_action", "parameters": { "Call an exact Tool Search result id or name through OpenClaw. Invalid arguments to OpenClaw and MCP tools return the input schema; retry from that error.", "id": "" } }
```

The UI showed **Preparing reply**, **Assistant is responding**, and **Stop**. The sidebar renamed the session to `separate`. Context usage after the reply was `5.3k of 6.1k (86%)`. Ollama served that turn with `/api/chat` 0.434 s then 3.749 s.

## Restart and persistence

After Gateway restart:

- Control UI `/chat/main` still showed the previous main-session user message and assistant fragments
- The separate session remained in the sidebar
- Chat model remained `llama3.2:1b`
- Session listing reported 17 sessions
- Model configuration persisted

Conversational history persisted. No Skill Workshop skill, learned procedure, or durable memory experiment was run. Persistence of chat transcripts is not evidence of learned procedural knowledge.

## Failure experience

With Ollama stopped, sending `Reply with the single word: ready` in the separate conversation showed:

- Visible error: `Ollama isn’t responding. Check that it’s running.`
- Actions: **Copy message text** and **Try again**
- Composer status: Interrupted
- Chat model still `llama3.2:1b`
- Context usage shown as `7.3k of 6.1k (100%)`

The UI reported the local failure. It did not switch the selected model to a cloud provider.

## Classification

| Experience area | Classification |
| --- | --- |
| Control UI local inference probe | Runtime verified |
| CLI discovery of installed Ollama models before explicit config | Failed |
| Manual local provider configuration | Runtime verified |
| Text-only model identity after config | Runtime verified |
| Context-limit enforcement | Runtime verified |
| Cloud fallback disabled | Runtime verified |
| Config persistence across restart | Runtime verified |
| Control UI chat send | Runtime verified |
| Useful 1B reply quality through OpenClaw | Failed |
| Session listing | Runtime verified |
| Separate conversation | Runtime verified |
| Session persistence across restart | Runtime verified |
| Ollama-unavailable error in UI | Runtime verified |
| Skill Workshop / learned procedures | Not tested |
