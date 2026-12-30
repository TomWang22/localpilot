# Private-network deployment research

**Phase:** 0A. No services were installed. No network configuration was changed.

## Product constraint

LocalPilot must support independent installations on different private networks. It must not depend on a particular IP address, a specific development machine, an external inference provider, or a mandatory centralized service.

Localhost-only architecture is insufficient. Secure host-local IPC is acceptable where justified, for example between a native desktop helper and a local control service.

## What OpenClaw already does

Source inspection of `v2026.12.21`:

- Default Gateway port is 18789 (`src/config/paths.ts`, `src/gateway/server.ts`).
- Ordinary hosts default to loopback bind (`src/gateway/net.ts`). Loopback resolves to `127.0.0.1`.
- Containers default to `auto`, which resolves to `0.0.0.0`. Compose overrides bind to `lan`.
- Non-loopback bind requires auth (`src/gateway/server-runtime-config.ts`).
- TLS certificate generation/use exists (`src/infra/tls/gateway.ts`) and requires TLS 1.3.
- Local model provider docs and SGLang defaults use `127.0.0.1` endpoints. Those are host-local defaults, not a LAN discovery design.
- Device identity uses Ed25519 (`src/infra/device-identity.ts`).
- Device pairing is implemented in `src/infra/device-pairing.ts`. Channel pairing is a separate store under `src/pairing/`. Local handshake pairing can auto-approve.
- Bonjour plugin advertises `_openclaw-gw._tcp`.
- Discovery docs also mention Tailscale names, manual addresses, and SSH tunnels.
- Docker Compose publishes 18789/18790 and can bind LAN.

Official remote-access docs prefer Tailscale or a VPN, or an SSH tunnel. That is a documented operator path, not a LocalPilot product requirement.

## Dynamic IP configuration

Private networks commonly use DHCP. A LocalPilot installation should identify peers by stable names or cryptographic identities, then resolve current addresses at connect time.

Investigation items:

- mDNS/DNS-SD names
- local DNS
- stored last-known addresses as hints only
- explicit re-resolution after connection failure

Hardcoding `127.0.0.1`, a developer laptop address, or a single LAN IP is incompatible with the product constraint except as a local IPC endpoint on the same host.

## Private DNS and service discovery

Candidates:

| Mechanism | Relevance | Risk |
| --- | --- | --- |
| mDNS / DNS-SD | Local discovery without a central directory; OpenClaw already uses Bonjour | Unauthenticated discovery; not a trust decision |
| Router or LAN DNS | Stable names for a household or small office | Requires operator setup; not always available |
| Manual pairing with remembered hostname | Works when discovery is blocked | Name must not be a hardcoded product constant |
| Tailscale MagicDNS | Convenient, used by OpenClaw docs | Introduces an external overlay dependency if required |

Discovery should locate a service. Pairing and certificate or key verification should decide trust.

## Cryptographic device identity

OpenClaw’s Ed25519 device identity and fingerprint display are relevant precedents. LocalPilot should later require:

- unique device keys
- visible identity fingerprints during pairing
- revocation
- no silent trust of a newly discovered LAN peer

## Authenticated device pairing

Pairing should establish which devices may observe the desktop, send messages, request approvals, or administer the installation. OpenClaw separates device pairing from node command-surface approval. That distinction is useful.

Auto-approval on loopback may be reasonable for first local setup. It is not a substitute for pairing other devices on the private network.

## TLS and HTTP/2

OpenClaw can serve the Gateway over TLS. The inspected Gateway HTTP server uses Node `http`/`https`, not an HTTP/2 server. HTTP/2 appears in other OpenClaw networking, such as APNs.

LocalPilot should later evaluate:

- TLS on LAN connections
- certificate or public-key pinning for paired devices
- whether HTTP/2 or WebSocket over TLS is needed for screenshots, streams, and control
- protection against LAN attackers who can observe discovery traffic

No TLS stack was selected in Phase 0A.

## Docker networking

OpenClaw Docker support shows one viable service packaging path: persistent volumes, published ports, LAN bind, and health checks.

Unresolved for LocalPilot:

- Native desktop observation and input from a container
- Host-local IPC from a containerized control plane to a native desktop helper
- Docker DNS names versus LAN names
- Restricted egress from containers
- Whether inference should run in the same Compose stack or on another LAN host

Desktop control is likely to need a native host component even if the control plane can be containerized.

## Native desktop services

Authorized live visual awareness and mouse/keyboard operation require OS permissions:

- screen recording or capture
- accessibility or input injection
- optional automation of a browser profile

These permissions are local to a machine. A private-network product still needs a host agent on the computer being operated.

## Local or LAN-based inference

Inference should be able to run:

- on the same host
- on another machine on the same private network

The product must not require a public model API. OpenClaw local provider plugins are evidence that local endpoints can be treated as model providers. Endpoints should be configured by name or discovery, not by a hardcoded address in product code.

## Persistent local storage

LocalPilot will need durable local storage for:

- device identities and pairing
- procedures and approved corrections
- knowledge
- task state
- audit records
- model metadata

OpenClaw uses a state directory and SQLite in several subsystems. The storage engine is not selected for LocalPilot.

## Restricted external network access

A private-network product can still make outbound connections, for example to messaging platforms. Default policy should be deny-by-default egress except for explicitly enabled services.

Phase 0A did not implement or test an egress filter.

## Candidate deployment shapes

These are research shapes, not a selected architecture:

1. Native host install: control plane, desktop agent, and inference on one machine.
2. Split LAN install: desktop machine plus a separate inference or control machine, discovered and paired.
3. Containerized control plane with a native desktop helper.
4. Fully offline install with messaging disabled.

Each shape must work without a hardcoded IP and without a mandatory public service.

## Open questions

- What is the minimum pairing UX for a nontechnical operator?
- Can mDNS be the default discovery method across the target home and small-office networks?
- How should LocalPilot recover when DHCP changes addresses?
- What certificate model works without a public CA?
- Which components, if any, may use host-local IPC only?
- How should restricted egress be enforced on macOS, Windows, and Linux?
