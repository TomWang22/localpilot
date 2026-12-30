# Phase 0B.1 environment inventory

**Observed:** 2026-12-25 20:17–20:18 America/New_York  
**Evidence class:** runtime inventory of the development machine, plus source and registry inspection.  
**Changes made during inventory:** none.

This file remains the pre-install inventory. After later approval, Node `v26.15.1` was added through fnm and the isolated OpenClaw evaluation was executed. Those later changes are recorded in the runtime evidence and runbook, not rewritten into the original inventory tables.

This inventory records the evaluation host only. Unrelated credentials, private documents, and application data were not read. During the inventory itself, existing development environments were not modified.

## Host

| Item | Observation | Status |
| --- | --- | --- |
| OS | macOS 26.5.1, build 25F80 | Runtime verified |
| Architecture | `arm64`, Apple Silicon | Runtime verified |
| Machine | MacBook Pro, Mac14,10 | Runtime verified |
| Chip | Apple M2 Pro, 12 cores | Runtime verified |
| Unified memory | 16 GB (`17179869184` bytes) | Runtime verified |
| Memory pressure | `memory_pressure` reported 48% free at the later snapshot | Runtime verified |
| Swap | 4096.00 MB total, 3087.31 MB used | Runtime verified |
| Disk | 460 GiB volume, 54 GiB available, 88% capacity | Runtime verified |

The host has enough disk for an isolated published-package install. Memory is currently contended: more than 3 GB of swap is already in use. That is a constraint for a source build or a later local-model load.

## Node and package managers

| Item | Observation | Status |
| --- | --- | --- |
| PATH Node | fnm multishell, `v22.22.3` | Runtime verified |
| PATH npm | `10.9.8` | Runtime verified |
| PATH pnpm | `12.15.0` | Runtime verified |
| fnm | `1.39.0`; installed Node versions `v20.20.2`, `v22.22.3` default, `v22.23.1` | Runtime verified |
| nvm directory | present, with `v16.20.2`, `v18.20.4`, `v20.20.2` | Runtime verified |
| Homebrew Node | `v26.8.1` at `/opt/homebrew/opt/node` | Runtime verified |
| Homebrew npm | `11.19.0` | Runtime verified |
| Compatible Node already installed for OpenClaw engines | Homebrew `v26.8.1` satisfies the numeric engine floor | Runtime verified |
| Recommended Node security floor | docs recommend `v26.15.1+`; `v26.8.1` is below that floor | Documentation claim, host version observed |
| fnm remote Node 26 | latest listed `v26.15.1` | Runtime verified |
| nodejs.org index | latest Node 26 is `v26.15.1` dated 2026-12-17; latest Node 24 is `v24.24.0` | Registry metadata |
| Bun | not installed | Runtime verified |
| Corepack | present on the fnm Node 22 PATH | Runtime verified |

PATH Node `v22.22.3` does not satisfy OpenClaw `engines.node`. Homebrew Node `v26.8.1` is engine-compatible and loaded SQLite `3.53.4`, but OpenClaw docs identify Node 26 before `26.15.1` as affected by CVE-2026-143945. The preferred isolated runtime is therefore a dedicated fnm Node `v26.15.1`, leaving the current fnm default unchanged.

At inventory time, no Node 24 or Node 26 version was installed in fnm or nvm. After approval, fnm Node `v26.15.1` was installed and the default remained `v22.22.3`.

## Local inference and models

| Item | Observation | Status |
| --- | --- | --- |
| Ollama CLI | `/opt/homebrew/bin/ollama`, client `0.22.0` | Runtime verified |
| Ollama daemon | not running; `ollama list` failed to connect | Runtime verified |
| Ollama models on disk | `llama3.1:8b`, `llama3.2:3b`, `llama3.2:1b`; models directory 7.7G | Runtime verified |
| LM Studio | app and `~/.lmstudio` absent; `lms` absent | Runtime verified |
| llama.cpp CLI | `llama-server` and `llama-cli` absent | Runtime verified |
| vLLM | absent | Runtime verified |
| MLX CLI | `mlx_lm.generate` absent | Runtime verified |
| Hugging Face hub | `HTDemucs-ft` and `speaker-diarization-community-1` | Runtime verified |

The Hugging Face entries are audio models, not OpenClaw chat models. During inventory, existing Ollama models were not started. After Phase 0B.1 runtime checks, their on-disk metadata was inspected without starting Ollama. See `docs/research/phase-0b1-evidence/ollama-model-metadata.md`.

## Docker and Colima

| Item | Observation | Status |
| --- | --- | --- |
| Docker CLI | `28.5.1`, context `colima` | Runtime verified |
| Colima | `0.10.0` | Runtime verified |
| Colima default profile | Stopped, aarch64, 4 CPUs, 4 GiB memory, 60 GiB disk | Runtime verified |
| Docker daemon | unreachable | Runtime verified |
| Docker Desktop socket | `/var/run/docker.sock` points at a missing Docker Desktop socket | Runtime verified |
| `colima-auction-etl` Docker context | listed by `docker context ls` | Runtime verified |
| Colima profile directory | only `default` present under `~/.colima` | Runtime verified |

Colima was not started. The auction-etl context was not used. Official OpenClaw Docker docs ask for at least 6 GB RAM for a local source image build. The stopped Colima default profile is configured for 4 GiB.

## Network ports

Listening sockets observed, process names only:

| Bind | Process |
| --- | --- |
| `127.0.0.1:8501` | caddy |
| `*:5000`, `*:7000` | ControlCenter |
| `127.0.0.1:52857`, `127.0.0.1:52858` | Cursor helper |
| `127.0.0.1:27017`, `[::1]:27017` | mongod |
| `127.0.0.1:8503` | Python |
| rapportd ephemeral ports | rapportd |
| `127.0.0.1:60110` | USBAppControl |
| WorkflowAgent ports | WorkflowAgent |

Checked OpenClaw-related ports:

| Port | State |
| --- | --- |
| 18789 | free |
| 18790 | free |
| 18791 | free |
| 19001 | free |
| 11434 | free |
| 1234 | free |

Port `18791` is proposed as the dedicated Phase 0B.1 test port.

## Existing OpenClaw state

| Check | Observation | Status |
| --- | --- | --- |
| `openclaw` on PATH | absent | Runtime verified |
| `~/.openclaw` | absent | Runtime verified |
| `~/.config/openclaw` | absent | Runtime verified |
| `~/.clawdbot` | absent | Runtime verified |
| `~/.openclaw-auth-profile-secrets` | absent | Runtime verified |
| OpenClaw LaunchAgents | none by name | Runtime verified |
| npx cache `openclaw` package | none found | Runtime verified |
| Upstream checkout `node_modules` | absent | Runtime verified |
| Upstream checkout `dist` | absent | Runtime verified |

No existing OpenClaw installation or configuration was found.

## Checkout verification

The sibling checkout remains at tag `v2026.12.21`, commit `65b513ad40242d1357f02104f3d2a30d1681f6d6`, detached HEAD, clean working tree. Package version is `2026.12.21`. Details are in `docs/research/phase-0b1-evidence/checkout-and-package.md`.

## Inventory limitations

- Available memory was recorded from `memory_pressure` and swap usage. Page-level reclaim estimates were not treated as a capacity guarantee.
- Docker Hub metadata was queried. No image was pulled.
- GHCR tag listing required authentication and was not fully enumerated.
- Ollama model licenses were not re-read from model cards.
- Other project directories were not inspected.
