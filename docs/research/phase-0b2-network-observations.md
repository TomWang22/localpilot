# Phase 0B.2 network observations

**Status:** nonprivileged observation executed on 2026-12-25 America/New_York.  
**Rule:** absence of cloud credentials is not evidence of absent outbound traffic. Complete offline isolation is not claimed.

Privileged packet capture and firewall changes were not used. Approval was not requested because nonprivileged observation plus local catalog state already showed that some catalog traffic remained possible.

## Methods

- Process-scoped `lsof` listings for the evaluation Gateway, Ollama, and model-runner PIDs
- Gateway stdout and JSON logs
- SQLite catalog timestamps
- Ollama access log bound to loopback clients

Unscoped `node` socket listings also captured unrelated host processes. Those sockets are not attributed to OpenClaw.

## Gateway startup

First 0B.2 Gateway start at 21:11:10 EST listened on `127.0.0.1:18791` and `[::1]:18791`. At 21:11:28 EST, the Gateway PID had no established non-loopback TCP sockets.

Scheduler still ran:

```text
21:11:18 [scheduler] running update.check
21:11:18 [scheduler] running update.remote-model-catalog
21:12:51 [scheduler] running maintenance:telemetry
```

`update.checkOnStart: false`, `OPENCLAW_NO_AUTO_UPDATE=1`, `telemetry.enabled: false`, and `DO_NOT_TRACK=1` were in force. The jobs still ran. Whether they opened sockets was not captured at packet level.

`modelCatalog.remote.v3` `updated_at_ms` remained `1798249446235` from Phase 0B.1. The 0B.2 JSON log did not reprint `remote model catalog applied`. That is local-state evidence that the remote model catalog was not rewritten. It is not packet-level proof that no catalog request occurred.

ClawHub plugin-catalog snapshot after Phase 0B.1 restart: HTTP 200, `saved_at` `2026-12-26T01:50:35.868Z`. During 0B.2 the snapshot advanced to `2026-12-26T02:15:18.311Z` with HTTP 200. That local rewrite is evidence of a successful catalog save. A supported Gateway disable for this feed was not found. `OPENCLAW_OFFLINE=1` and `CLAWHUB_DISABLE_TELEMETRY=1` did not keep the snapshot from advancing.

## Ollama startup

Ollama 0.22.0 started at 21:10:30 EST and listened only on `127.0.0.1:11434`. Serve log: `Ollama cloud disabled: true`. Identity checks were loopback `GET /api/tags`, `POST /api/show`, and `GET /api/ps`.

## Direct local inference

Direct `/api/chat` requests were accepted from `127.0.0.1`. After the baseline, Ollama and the runner sockets remained loopback. No additional model was downloaded.

## OpenClaw inference

Successful 8192 turns selected `ollama/llama3.2:1b` with `fallbackUsed: false`. Ollama served those turns on loopback `/api/chat`. One incidental `GET /api/balance` from loopback returned 404.

Idle scoped sockets at 21:16:31 EST showed only loopback listeners and loopback established connections for the Gateway, Ollama, and runner. Control UI traffic was loopback to port `18791`.

A ClawHub snapshot save at `2026-12-26T02:15:18.311Z` occurred during the same evaluation window as operator chat. Packet capture was not running, so the exact request timestamp and destination handshake were not recorded.

## Idle operation

At idle after the prompt suite, process-scoped listings remained loopback-only for evaluation PIDs. The Gateway idle RSS sample is recorded in the benchmark document. Idle observation did not prove that later scheduled jobs made no outbound request.

## Failure and restart

Gateway restart at 21:18:01 EST again logged `update.check` and `update.remote-model-catalog`. ClawHub snapshot `saved_at` advanced to `2026-12-26T02:18:11.316Z`. After Ollama was stopped, the Gateway still listened on loopback `18791`. Failure sockets for the restarted Gateway PID were loopback only. Port `11434` was free.

## Shutdown

After SIGINT, ports `11434` and `18791` were free. A later recheck at 21:22:44 EST found the same. ClawHub `saved_at` remained `2026-12-26T02:18:11.316Z`. `modelCatalog.remote.v3` remained `1798249446235`.

## Limitations

| Question | Result |
| --- | --- |
| Did OpenClaw silently select a cloud inference provider? | No. Successful turns stayed on Ollama. Failure used `next=none`. |
| Did the remote model catalog rewrite during 0B.2? | No rewrite was observed. |
| Did ClawHub catalog refresh stop? | No. Snapshot timestamps advanced. |
| Did update-check or telemetry jobs disappear? | No. Scheduler still logged them. |
| Was packet-level outbound capture performed? | No. |
| Can complete offline isolation be claimed? | No. |

Absence of personal cloud accounts and empty fallbacks did not prevent catalog or scheduler activity.
