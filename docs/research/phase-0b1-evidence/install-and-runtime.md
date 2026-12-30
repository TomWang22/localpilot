# Install and runtime command record

**Observed:** 2026-12-25 20:41–20:51 America/New_York  
**Secrets:** Gateway token omitted.

## Node

```text
fnm install 26.15.1
dedicated node: /Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin/node
dedicated node -v: v26.15.1
dedicated npm -v: 11.21.3
login-shell default after install: v22.22.3
fnm list includes v26.15.1 and default v22.22.3
fnm Node 26 tree: 226M
```

Effective install runtime was verified from the npm debug log: `node v26.15.1`, `npm 11.21.3`.

## Install

Successful npm debug command:

```text
npm install --prefix .../runtime --userconfig .../npmrc --cache .../npm-cache --save-exact --omit dev openclaw@2026.12.21
```

Observed:

```text
added 347 packages in 22s
real 22.25
warn deprecated node-domexception@1.0.0
warn install-scripts: esbuild@0.28.2, protobufjs@7.6.6 not yet covered by allowScripts
```

Lifecycle scripts recorded as completed with code 0:

```text
openclaw preinstall
openclaw postinstall
esbuild postinstall
protobufjs postinstall
```

Installed CLI:

```text
OpenClaw 2026.12.21 (65b513a)
```

Lockfile SHA-256:

```text
5f8393ee2b6bae058c62fbe3e6a78427e67f8c7261f3e2645e2528e5ed3858c0
```

`npm audit --omit=dev` later reported 24 vulnerabilities, 14 moderate and 10 high. No audit fix was applied.

## Gateway start

Foreground start used Node 26, the dedicated CLI path, loopback bind, port 18791, token auth, and an allowlisted environment. Token value is not recorded here.

First ready:

```text
START 2026-12-25 20:43:58 EST
[gateway] ready at 2026-12-25T20:44:05.547-05:00
startup total 7405.3ms
```

Listen:

```text
127.0.0.1:18791
[::1]:18791
```

## Health and auth

```text
GET /healthz -> 200 {"ok":true,"status":"live"}
GET /readyz -> 200 ready true
GET /startupz -> 200 status started, version 2026.12.21
POST /tools/invoke missing token -> 401
POST /tools/invoke wrong token -> 401
POST /tools/invoke evaluation token -> 200
openclaw health --json missing token -> exit 1
openclaw health --json wrong token -> exit 1
openclaw health --json evaluation token -> exit 0
```

## Isolation

```text
~/.openclaw: absent
OpenClaw LaunchAgent: absent
18789: free
Gateway UDP sockets: none
```

Remote state observed after start:

```text
modelCatalog.remote.v3 source_url https://catalog.openclaw.ai/models/v3/catalog.json
plugin catalog feed https://clawhub.ai/v1/feeds/plugins status 200
```

## Shutdown and restart

```text
SIGINT 20:50:16 EST
shutdown completed cleanly in 331ms
18791 free
RESTART 2026-12-25 20:50:23 EST
ready 8437.7ms
listen loopback 18791 again
auth rejection repeated
SIGINT 20:51:01 EST
shutdown completed cleanly in 174ms
Gateway left stopped
```
