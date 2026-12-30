# Phase 0B.2 local inference

**Status:** genuine local text inference executed on 2026-12-25 America/New_York.  
**Target:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Rule:** documentation claims are not runtime results. Tokens are omitted.

## Executive status

OpenClaw completed real local text turns through the existing loopback Ollama runtime and `llama3.2:1b`. Provider connectivity succeeded. Cloud fallback was not used. Instruction following, structured output, and session-context quality through OpenClaw were poor for this 1B model. Direct Ollama answers were more natural on the same prompts.

The evaluation reused the Phase 0B.1 prefix, state, config, workspace, token, fnm Node `v26.15.1`, and loopback port `18791`. OpenClaw was not reinstalled. After testing, Ollama and the Gateway were stopped and ports `11434` and `18791` were free.

## Environment preserved

| Item | Observed value |
| --- | --- |
| OpenClaw | `2026.12.21 (65b513a)` |
| Dedicated Node | fnm `v26.15.1` |
| bash login / fnm default after shutdown | `v22.22.3` |
| zsh login Node after shutdown | Homebrew `v26.8.1`, left unchanged |
| Evaluation root | `/Users/tom/localpilot-upstream/openclaw-eval-0b1` |
| Gateway | foreground, `127.0.0.1:18791` and `[::1]:18791` |
| Ollama | `0.22.0`, `127.0.0.1:11434` only |
| Model | `llama3.2:1b`, Llama 3.2 1B Instruct, Q8_0 |
| Digest | `baf6a787fdffd633537aa2eb51cfd54cb93ff08e28040095462bb63daf552878` |
| On-disk weight file | 1,321,082,688 bytes |
| API model size | 1,321,098,329 bytes |
| License | Llama 3.2 Community License and Acceptable Use Policy |
| Additional downloads | none |

`~/.openclaw` remained absent. Reproducible commands are in `docs/research/phase-0b2-evidence/commands.md`.

## Pre-inference hardening

Supported controls were identified from pinned source and packaged docs, then written into evaluation config before inference.

| Concern | Supported control | Runtime result |
| --- | --- | --- |
| Remote model catalog | `models.catalogRefresh.enabled: false`. Source: `src/model-catalog/remote-config.ts`. Default URL `https://catalog.openclaw.ai/models/v3/catalog.json`. | `modelCatalog.remote.v3` `updated_at_ms` stayed `1798249446235` from Phase 0B.1. The 0B.2 log did not reprint `remote model catalog applied`. |
| Update check | `update.checkOnStart: false` and `OPENCLAW_NO_AUTO_UPDATE=1`. Source: `src/infra/update-startup.ts`. Packaged docs say these stop Gateway update telemetry. | Scheduler still logged `update.check` on both 0B.2 starts. No update was applied. Packet-level proof that the check made no network request is unavailable. |
| Feature telemetry | `telemetry.enabled: false` and `DO_NOT_TRACK=1` | Scheduler still logged `maintenance:telemetry`. |
| Cloud fallback | empty fallbacks | Successful 8192 turns recorded `fallbackUsed: false`. |
| Ollama cloud | `OLLAMA_NO_CLOUD=1` | Serve log: `Ollama cloud disabled: true`. |
| ClawHub plugin catalog | no supported Gateway disable found. Default feed `https://clawhub.ai/v1/feeds/plugins` in `src/plugins/official-external-plugin-catalog-source.ts`. Hosted loader `offline` is an internal parameter. | Snapshot `saved_at` advanced from Phase 0B.1 `2026-12-26T01:50:35.868Z` to `2026-12-26T02:15:18.311Z` during 0B.2, then to `2026-12-26T02:18:11.316Z` on restart. |

`OPENCLAW_OFFLINE=1` still does not disable ClawHub catalog refresh. Complete offline isolation is not claimed.

Ollama inference requires the `ollama` plugin. `device-pair` was kept for Control UI pairing. `memory-core` remained enabled because sessions use it by default. Unnecessary provider and capability plugins were disabled in config. First 0B.2 Gateway start loaded `device-pair`, `memory-core`, and `ollama`. Control UI local-model discovery then loaded `apple-fm`, `llama-cpp`, `lmstudio`, `ollama`, and `omlx`. After `models set`, health also listed `skill-workshop`. Later agent turns also loaded `clawrouter`, `github-copilot`, `google`, `llama-cpp`, `lmstudio`, and `omlx`. CLI `plugins list --enabled` still reported `38/38 enabled` and is not the loaded-plugin inventory.

A supported disable of `skill-workshop` was refused: Skill Workshop is built in until `meta.migrations.skillWorkshopPlugin` is set (`src/config/skill-workshop-plugin-migration.ts`). Control UI setup ran a real Ollama inference probe and then failed to save for that reason. The unsupported disable was removed. Skill Workshop was not exercised.

npm audit remained 24 findings: 14 moderate, 10 high. No dependency was upgraded. Details are in `docs/research/phase-0b2-evidence/logs/npm-audit.txt`.

## Direct Ollama baseline

Ollama started in the foreground at 21:10:30 EST and listened only on `127.0.0.1:11434`. Installed names remained `llama3.1:8b`, `llama3.2:3b`, and `llama3.2:1b`. Only `llama3.2:1b` was loaded for inference.

Baseline prompt: `Reply with the single word: ready`. Actual output both times: `Yes.`

| Run | Wall | Load | Prompt eval | Generation | Throughput |
| --- | --- | --- | --- | --- | --- |
| Cold | 2.184 s | 2.033 s | 32 tokens / 98.4 ms | 3 tokens / 22.5 ms | 133.07 tok/s |
| Warm | 0.142 s | 0.089 s | 32 tokens / 25.7 ms | 3 tokens / 23.9 ms | 125.51 tok/s |

Loaded size at `num_ctx` 2048: 1,647,222,784 bytes. Metal offloaded 17/17 layers. KV cache at 2048: 64 MiB. Time to first token was unavailable because the baseline request was non-streaming.

## OpenClaw configuration

The Gateway started with no model configured. Control UI local-model setup ran a real `probe-setup-inference` turn against `ollama/llama3.2:1b`. Ollama served that probe in 1.529 s after a reload at `n_ctx=32768`. Save then failed because of the Skill Workshop policy. CLI `models list` before explicit provider config still showed `llama-cpp/gemma-4-e4b-it-q4_k_m`, not the installed Ollama models.

Completed configuration:

1. `openclaw models set ollama/llama3.2:1b`
2. Explicit `models.providers.ollama` with native API, `baseUrl` `http://127.0.0.1:11434`, and local marker `ollama-local`
3. `models.mode: replace`
4. Model marked `input: ["text"]`
5. `contextTokens` / `num_ctx` raised after OpenClaw rejected smaller windows

After explicit provider config, `models status` reported default `ollama/llama3.2:1b`, fallbacks 0, and local marker auth. `models list` reported input `text`. Context displayed `2k/131k` immediately after the first provider write, then `8k/131k` after the bound was raised and the Gateway restarted. The default model, auth marker, and 8192 context survived Gateway restart.

A loopback `GET /api/balance` returned 404 and was ignored. Inference used native `/api/chat`.

## Context bounds

| Configured window | Result |
| --- | --- |
| 2048 | Rejected. Hard minimum is 4000 (`CONTEXT_WINDOW_HARD_MIN_TOKENS` in `src/agents/context-window-guard.ts`). |
| 4096 | Rejected. Fixed instructions and tools were estimated at 4784 tokens. The CLI JSON recorded `fallbackUsed: true` because the single-candidate chain was exhausted. Logs recorded `fallbackConfigured: false`. No cloud model was selected. |
| 8192 | Accepted. Successful OpenClaw suite used this bound. Loaded size 2,152,114,176 bytes. KV cache 256 MiB. |
| 131072 advertised GGUF window | Not allocated |

The earlier Control UI probe allocated KV 1024 MiB at `n_ctx=32768`. Later loads used 8192.

OpenClaw injected a system prompt of 11,326 characters and Tool Search tools `tool_search`, `tool_describe`, and `dispatch_action` even with `tools.profile=minimal`. The first successful P1 turn used 3462 input tokens. Direct Ollama P1 used 40 prompt tokens.

## Prompt suite

The same five tasks were run directly through Ollama at `num_ctx` 2048 and through OpenClaw at 8192. Actual outputs are stored under `docs/research/phase-0b2-evidence/logs/`.

| Task | Direct Ollama | OpenClaw 8192 | Assessment |
| --- | --- | --- | --- |
| P1 conversation | Answered, longer than one short sentence | `{"name": "tell", "parameters": {"vibe": "genuine"}}` | Connectivity yes; instruction following poor through OpenClaw |
| P2 instruction | `No, not applicable.` | `{"result": "OK", "status": {"code": 200, "message": ""}}` after one `tool_search` call | Both failed the exact three-word instruction |
| P3 extraction | `Invoice Number: INV-2048` and `Total: $19.50` | same values plus a sender object | Extraction succeeded; OpenClaw added extra fields |
| P4 structured JSON | valid JSON inside a markdown fence | Tool Search / `dispatch_action` prose, including invalid JSON comments | Direct output was usable JSON; OpenClaw output was not |
| P5 multi-turn name | recalled `Riley` | `dispatch_action` JSON; name not recalled | Direct session context worked; OpenClaw turn did not |

Control UI chat produced a failed `dispatch_action` and `Final reply: NO_REPLY` rather than a clean sentence. A second UI conversation also returned malformed tool JSON.

These results distinguish:

- Provider connectivity: verified
- Successful inference: verified
- Instruction-following quality: weak, and weaker through OpenClaw
- Structured text output: valid only on the direct P4 path, and even then fenced
- Session-context behavior: direct Ollama recalled the supplied name; OpenClaw did not
- Tool calling: not a successful evaluation. One incidental `tool_search` ran. Structured text is not a tool-call success

A poor 1B reply is not by itself a Gateway failure. Successful 8192 turns selected `ollama/llama3.2:1b` and returned the model output.

## Failure handling

After Ollama was stopped, a bounded request returned:

```text
Ollama isn’t responding. Check that it’s running. | ECONNREFUSED
```

Gateway logs recorded `provider=ollama`, `code=ECONNREFUSED`, `type=local_daemon_connection_refused`, and fallback `next=none`. Control UI showed the same Ollama error with **Try again**. The model selector remained `llama3.2:1b`. No cloud provider was selected.

## Shutdown

Ollama SIGINT released `11434`. Gateway SIGINT completed cleanly in 311 ms, then 160 ms after restart. Final check at 21:19:18 EST and a later check at 21:22:44 EST: both evaluation ports free; no evaluation Ollama or Gateway process remained. Login-shell Node remained bash/fnm `v22.22.3` and zsh Homebrew `v26.8.1`.

## What this phase did not do

No extra model download, training, unrestricted tools, desktop permission, messaging account, Auction ETL access, Docker, Colima, LocalPilot implementation, hardware recommendation, or Phase 0B.3 start.
