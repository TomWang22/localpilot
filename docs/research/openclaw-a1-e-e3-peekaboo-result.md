# OpenClaw A1-E E3 Peekaboo 4.11.1 isolated evaluation result

**Status:** E3 approved and started 2026-12-28 America/New_York. Stopped before mutation benchmarks.  
**Parent records:** `docs/research/openclaw-a1-e-e1e2-result.md`, `docs/research/openclaw-a1-e-computer-use-engine-comparison-proposal.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-e-e3-peekaboo-20261228/`  
**Isolated Peekaboo files:** `/Users/tom/localpilot-upstream/peekaboo-4.11.1-inspect/`  
**Accepted baseline:** desktop adapter v0.3, hash `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`

This record covers the approved isolated Peekaboo 4.11.1 evaluation. It does not implement LocalPilot. Peekaboo was not attached to Molty. Models, prompts, memory, Workshop skills, WhatsApp routing, and adapter v0.3 were not changed. No E3 mutation benchmark was executed.

## Evidence labels

- **Runtime-verified:** observed on this Mac during this E3 attempt.
- **Source-inspected:** read from the verified 4.11.1 binary, help text, and MCP tool schemas.
- **Documented:** stated in official Peekaboo pages retrieved earlier on 2026-12-28.
- **Unverified:** the ten E3 mutation benchmarks. They were not run.

## 1. What completed

Runtime-verified 2026-12-28 17:56–17:58 EST:

1. Baseline hashes matched the preserved adapter, policy, manifest, OpenClaw config, memory, skills, and `receiving-note.txt`.
2. `receiving-note.txt` was unmodified (`modified` false) and closed without saving. Disk hash remained `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`. TextEdit then had no open documents.
3. The Cua 0.37.0 daemon was stopped. Status reported the daemon not running, the socket was absent, and no lease was present.
4. The official arm64 tarball was downloaded into the approved isolated directory and verified.
5. Permission status was read. No permission was granted.
6. Peekaboo mutation benchmarks were not started, because the permission-owner check failed the approved stop condition.
7. The Peekaboo daemon started by the first permission check was stopped. The bounded Cua 0.37.0 daemon was restored.

## 2. Installation and integrity

| Check | Result |
| --- | --- |
| Install directory | `/Users/tom/localpilot-upstream/peekaboo-4.11.1-inspect/` |
| Tarball | `peekaboo-macos-arm64.tar.gz` |
| Tarball SHA-256 | `9f85be8ec2129f6c9bb7d1f2cd54f3023c4b7489731ea0051bd3976263ff7fe4` |
| `checksums.txt` entry | matched |
| `SIGNING-MANIFEST.json` SHA-256 | `5e5796fc6fae8c288f2a5d1c4883cb83d6a294bc83e42869a6970666ae330378` |
| Manifest commit | `587d099aebfad9b5b8764858f3b301d0fe800632` |
| Manifest team | `FWJYW4S8P8` |
| Binary version | `Peekaboo 4.11.1`, source commit `587d099aebfad9b5b8764858f3b301d0fe800632` |
| Binary SHA-256 | `c21615775fc31a26b0fcfc844d55f5078c6e1549fc62e4899fda406bea555faa` |
| Identifier | `boo.peekaboo.peekaboo` |
| Signature | Developer ID Application: OpenClaw Foundation (`FWJYW4S8P8`) |
| `codesign --verify --strict` | valid on disk, Designated Requirement satisfied |
| Notarization requirement | `codesign --verify -R=notarized` satisfied |
| `spctl --assess --type execute` | rejected: `the code is valid but does not seem to be an app` |
| Homebrew core | not used |
| Global `PATH` | unchanged. `command -v peekaboo` remained empty |
| OpenClaw.app / Bridge against OpenClaw | not launched |

`stapler` was unavailable because this Mac is using Command Line Tools rather than full Xcode. Gatekeeper assessment of the CLI is recorded as rejected for the app-type check, while Apple codesign and the notarized requirement succeeded.

The extracted tree also contains `LICENSE` (MIT), `README.md`, `VERSION` `4.11.1`, and signed `libswiftCompatibilitySpan.dylib`.

## 3. Permission-owner stop

The approved rule was: grant Screen Recording, Accessibility, and Event Synthesizing only to a verified dedicated Peekaboo permission owner. If macOS attributes those permissions to Terminal, Cursor, Node, OpenClaw.app, or another general-purpose host, stop and request separate review.

Runtime-verified:

| Probe | Result |
| --- | --- |
| First `peekaboo permissions status` | Auto-started `peekaboo daemon run --mode auto` on `~/Library/Application Support/Peekaboo/daemon.sock` |
| Selected source at that moment | Peekaboo Bridge |
| After `daemon stop` and `--no-remote` | local runtime, in-process |
| Peekaboo local Screen Recording | Granted |
| Peekaboo local Accessibility | Not Granted |
| Peekaboo local Event Synthesizing | Not Granted |
| Python `CGPreflightScreenCaptureAccess` in the same agent shell | `True` |
| Python `AXIsProcessTrusted` in the same agent shell | `False` |
| Agent parent process | `grok-agents` |
| TCC databases | unreadable: authorization denied |
| Permissions granted during E3 | none |

Screen Recording is already available to a general-purpose host process in this agent session. Peekaboo's local runtime also reports Screen Recording granted. The TCC owner could not be read from the protected databases. That combination does not verify a dedicated Peekaboo permission owner. Accessibility, which the mutation benchmarks require, is not granted to Peekaboo or to the probe process.

Because the owner is unverified, and because the observed Screen Recording grant is present on the Cursor/agent host path, E3 stopped before any Accessibility or Event Synthesizing grant and before any mutation.

`peekaboo window list --app Calculator` and `--app TextEdit` were used only as narrow inventory checks after the permission read. They returned CG windows and warned that Accessibility enrichment was incomplete. They were not mutation trials. No screenshot was captured. No `see`, `inspect_ui`, `select-text`, click, type, or press command was executed.

## 4. Isolation state at stop

| Item | State |
| --- | --- |
| Adapter v0.3 | unchanged `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395` |
| Cua daemon after restore | PID `7998`, version `0.37.0`, bounded, no lease |
| Policy / manifest | unchanged `35c45de0...` / `233d032c...` |
| Peekaboo processes | none |
| Peekaboo on `PATH` | no |
| Isolated Peekaboo files | retained for review |
| `receiving-note.txt` | closed, hash unchanged |
| Molty / models / memory / skills / WhatsApp | unchanged |

The independent allowlist wrapper was specified but not runtime-validated against live Peekaboo mutations, because those mutations were not authorized after the owner stop. Source inspection confirmed:

- MCP `inspect_ui` captures no screenshot. CLI equivalent is `peekaboo see --tree --no-screenshot`.
- MCP `select_text` requires `on` and `text`.
- Binary strings contain `PEEKABOO_ALLOW_TOOLS` and `PEEKABOO_DISABLE_TOOLS`.
- There is no CLI root command named `inspect-ui`. `peekaboo help inspect-ui` printed the general command list.

## 5. E3 benchmark status

All ten required E3 benchmarks are **blocked**. No logical action count, Peekaboo RPC mutation count, or end-to-end mutation latency was recorded, because no mutation was issued.

| # | Benchmark | Peekaboo 4.11.1 result | Why |
| --- | --- | --- | --- |
| 1 | Text-only `inspect_ui` | Blocked | Accessibility not granted; permission owner unverified |
| 2 | Direct `select_text` with independent verification | Blocked | same |
| 3 | Unique, missing, and repeated-text selection | Blocked | same |
| 4 | Targeted replacement without keyboard navigation | Blocked | same |
| 5 | Calculator operation | Blocked | same |
| 6 | Keyboard shortcuts and save | Blocked | same; Event Synthesizing also not granted |
| 7 | Background input | Blocked | same |
| 8 | Cross-application targeting | Blocked | same |
| 9 | Cancellation and delayed-operation reconciliation | Blocked | same |
| 10 | Duplicate-action prevention | Blocked | same |

Current-Space versus off-Space comparison was not run. Spaces were not switched.

## 6. Comparative benchmark table

Cua 0.37.0 figures are the E1 engine results. Peekaboo figures are from this E3 attempt. A blocked Peekaboo cell is not a failed Peekaboo capability claim.

| Task | Cua 0.37.0 engine | Peekaboo 4.11.1 | Notes |
| --- | --- | --- | --- |
| Text-only observation | Demonstrated. `get_window_state` with `include_screenshot: false` returned an AX tree and no image | Blocked. Schema says `inspect_ui` / `see --tree --no-screenshot` need no screenshot | Peekaboo text path not executed |
| Direct range selection | Not available. `get_window_state` exposed no selected-range field | Blocked. `select_text` is present in the 4.11.1 catalog and was not called | Cua gap remains demonstrated; Peekaboo selection remains unverified |
| Unique / repeated selection | Harness refused repeated `TOKEN`. Engine had no unique-match selector | Blocked | — |
| Targeted replacement without keyboard navigation | Engine whole-document replace required `cmd+a` then `type_text`. Unique span replace was a harness path | Blocked | — |
| Calculator `6*7` | Pass. Display `42`. 5 actions, 17 RPCs, 12.211 s | Blocked | — |
| Keyboard save | Current-Space `cmd+s` persisted `TOKEN-SAVED`. Off-Space save did not | Blocked | — |
| Background input | Calculator AX clicks succeeded off-Space. TextEdit keyboard save needed current Space | Blocked | — |
| Cross-app targeting | Pass for isolation. TextEdit type reported a frontmost change | Blocked | — |
| Cancel | Engine CLI has no cancel flag. Adapter cancel stopped a wrap replace | Blocked | — |
| Duplicate prevention | Raw engine applied Calculator click twice. Adapter refused identical retry after success | Blocked | — |
| Screenshot requirement | E1 observes omitted screenshots | `inspect_ui` documented as screenshot-free; not runtime-verified | `see` remains a screenshot path and was not used |
| Permission / policy | Current Cua grants belong to `CuaDriver.app`. Policy refused disallowed tools | Screen Recording reported granted on Peekaboo local runtime and on the agent host probe. Accessibility not granted. Owner unverified | E3 stop condition |

## 7. Separate review requested

E3 mutation testing can resume only after a dedicated Peekaboo permission owner is verified and the human operator grants the approved permissions to that owner alone.

A later review needs to decide:

1. Which dedicated owner is acceptable: the signed isolated CLI, a Peekaboo daemon launched outside Cursor/Terminal attribution, or a separately approved Peekaboo.app host.
2. How to prove that Screen Recording, Accessibility, and Event Synthesizing are granted to that owner and not to Cursor, Terminal, Node, OpenClaw.app, or the agent host.
3. Whether Peekaboo.app may be installed. It was not part of this approved CLI-only install.
4. Whether the auto-started Peekaboo daemon/Bridge may be used. This attempt stopped it and did not use it for mutations.

Until that review, do not grant Accessibility or Event Synthesizing to Cursor, Terminal, or another general-purpose host in order to make Peekaboo work.

## 8. What this attempt did not do

- Execute the ten E3 mutation benchmarks.
- Grant any macOS permission.
- Launch OpenClaw.app or attach Peekaboo to Molty.
- Modify adapter v0.3, models, prompts, memory, skills, or WhatsApp routing.
- Implement LocalPilot.

## Sources

- [Peekaboo 4.11.1](https://github.com/openclaw/Peekaboo/releases/tag/v4.11.1)
- [Peekaboo permissions](https://peekaboo.sh/permissions.html)
- [Peekaboo install](https://peekaboo.sh/install.html)
- [Peekaboo select-text](https://peekaboo.sh/commands/select-text.html)
- [Peekaboo MCP](https://peekaboo.sh/MCP.html)
