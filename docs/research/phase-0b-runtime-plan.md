# Phase 0B runtime plan

**Status:** Phase 0B.1 isolated bring-up executed. Phase 0B.2 local text inference executed. Phase 0B.3 model comparison and bounded tool calling executed. Phase 0B.4 capability research and real-work evaluation planning recorded. Phase 0B.5 comparative RW-01A text evaluation and computer-use research recorded. Phase 0B.6 practical computer-use evaluation and execution proposals recorded. Phase 0B.7 managed-browser EvalMail infrastructure and existing-browser attachment research recorded.  
**Scope:** evaluate OpenClaw. LocalPilot implementation remains out of scope.

## Purpose

Phase 0B learns how OpenClaw operates as a product before LocalPilot architecture decisions. Phase 0B.1 established one isolated, reproducible OpenClaw runtime on the current Apple Silicon development machine.

## Pinned target

| Field | Value |
| --- | --- |
| Checkout | `/Users/tom/localpilot-upstream/openclaw` |
| Release | `v2026.12.21` |
| Commit | `65b513ad40242d1357f02104f3d2a30d1681f6d6` |
| npm package | `openclaw@2026.12.21` |

Newer releases, beta images, and moving tags such as `latest` stay outside this evaluation.

## Phase 0B.1 sequence

1. Verify the pinned checkout and package metadata. **Done.**
2. Record a read-only environment inventory. **Done.**
3. Propose an isolated install path. **Done and approved.**
4. Install the pinned published package into a dedicated prefix. **Done.**
5. Write isolated configuration and start the Gateway in the foreground. **Done.**
6. Record health, auth, dashboard, shutdown, and restart evidence. **Done.**
7. Document the operator experience from executed steps. **Done.**
8. Leave later capability experiments for a separately approved phase. **Still in force.**

## Installation approach used

The evaluation used the pinned published npm package, a dedicated prefix, and dedicated fnm Node `v26.15.1`. The previous default Node `v22.22.3` was left unchanged.

Source build and Docker remain later comparison paths. Docker Hub has no stable `2026.12.21` tag. GHCR availability remains incompletely verified.

## Isolation used

```text
/Users/tom/localpilot-upstream/openclaw-eval-0b1/
  runtime/
  home/
  state/
  config/
  workspace/
  secrets/
  logs/
```

Port `18791` on loopback. Foreground Gateway only. Token auth. No messaging, no cloud model, no daemon.

Directory isolation is not an operating-system sandbox. Runtime evidence also recorded remote catalog fetches and default plugin loads.

## Phase 0B.2

Local text inference with the already-downloaded `llama3.2:1b` model was executed and recorded. Evidence is in `docs/research/phase-0b2-local-inference.md` and the companion 0B.2 documents. Connectivity succeeded. Reply quality through OpenClaw was poor. ClawHub catalog refresh was not preventable through supported configuration.

## Phase 0B.3

Controlled comparison of already-downloaded `llama3.2:1b` and `llama3.2:3b`, prompt-architecture investigation, and bounded tool-calling evaluation were executed and recorded. Evidence is in `docs/research/phase-0b3-executive-summary.md` and the companion 0B.3 documents. Direct 3B improved some exact and structured tasks. Default OpenClaw Tool Search orchestration remained unreliable. Genuine bounded 3B tool execution succeeded for a direct lookup and a workspace `read`. `llama3.1:8b` stayed unloaded.

## Phase 0B.4

Capability research, source and installed-release inspection, official-documentation comparison, real-work benchmark design, and an execution proposal were recorded. No new Gateway run, model load, desktop permission grant, or messaging connection was performed. Evidence is in `docs/research/openclaw-capability-inventory.md` and the companion 0B.4 documents.

## Phase 0B.5

Authorized RW-01A text comparison ran on existing `llama3.2:3b` for the 10-message set under conditions A0, A1, and A2. Reliable reporting failed. The 30-message and 100-message sets were prepared and not run. Native-app, multimodal, and demonstration-learning tracks recorded research and execution proposals only. Evidence is in `docs/research/phase-0b5-executive-summary.md` and the companion 0B.5 documents.

## Phase 0B.6

Practical computer-use evaluation was reoriented toward the intended Yahoo Mail user experience without accessing the personal mailbox. The accepted 0B.5 result is that `llama3.2:3b` failed reliable historical email analysis. Authorized `qwen3-vl:2b` ran on disposable screenshots and through pinned OpenClaw image input. Vision results were unreliable for structured grounding. Computer use, managed-browser runtime, native-app installation, and Yahoo Mail access were not executed. Evidence is in `docs/research/phase-0b6-executive-summary.md` and the companion 0B.6 documents.

## Phase 0B.7

Managed-browser control was executed against disposable EvalMail in an isolated Chrome profile. CLI search, message open, navigation, and pagination succeeded. The `llama3.2:3b` agent turn failed. Existing-browser attachment was researched from pinned docs, source, and the installed package, and was not executed. Personal Chrome and Yahoo Mail stayed unused. Evidence is in `docs/research/phase-0b7-executive-summary.md` and the companion 0B.7 documents.

## Out of scope

- LocalPilot implementation
- Real messaging accounts
- Auction ETL access
- Hardware purchase
- Model training
- Native macOS app installation
- Desktop permission grants
- Personal Chrome attachment
- Chrome extension installation
- Personal Yahoo Mail access
- Additional model downloads
- Learning experiments

## Deliverables

| File | Current state |
| --- | --- |
| `docs/research/phase-0b-runtime-plan.md` | This plan |
| `docs/research/phase-0b1-environment-inventory.md` | Pre-install inventory, with a post-execution note |
| `docs/research/phase-0b1-installation-runbook.md` | Executed runbook |
| `docs/research/phase-0b1-runtime-evidence.md` | Runtime evidence |
| `docs/research/phase-0b1-operator-experience.md` | Observed Control UI and start/stop experience |
| `docs/research/openclaw-runtime-test-matrix.md` | RT-01 through RT-09, RT-21, RT-27, and partial RT-18/RT-22 recorded |
| `docs/research/phase-0b1-evidence/` | Sanitized inventory and execution evidence |
| `docs/research/phase-0b2-proposal.md` | Original 0B.2 proposal; execution is now recorded separately |
| `docs/research/phase-0b2-local-inference.md` | 0B.2 local inference evidence |
| `docs/research/phase-0b2-operator-experience.md` | 0B.2 Control UI and CLI operator evidence |
| `docs/research/phase-0b2-network-observations.md` | 0B.2 nonprivileged network observations |
| `docs/research/phase-0b2-model-benchmark.md` | 0B.2 measured latency and resource samples |
| `docs/research/phase-0b2-evidence/` | Sanitized 0B.2 commands, outputs, and measurements |
| `docs/research/phase-0b3-executive-summary.md` | 0B.3 conclusions and recommended next experiment |
| `docs/research/phase-0b3-model-comparison.md` | 0B.3 1B/3B comparison matrix |
| `docs/research/phase-0b3-prompt-architecture.md` | 0B.3 prompt and tool-injection trace |
| `docs/research/phase-0b3-tool-calling.md` | 0B.3 RT-08 and RT-09 evidence |
| `docs/research/phase-0b3-resource-observations.md` | 0B.3 host, latency, and network observations |
| `docs/research/phase-0b3-evidence/` | Sanitized 0B.3 commands, outputs, and measurements |
| `docs/research/openclaw-capability-inventory.md` | 0B.4 capability inventory |
| `docs/research/openclaw-computer-use-investigation.md` | 0B.4 computer-use investigation |
| `docs/research/openclaw-learning-memory-investigation.md` | 0B.4 learning and memory investigation |
| `docs/research/openclaw-messaging-investigation.md` | 0B.4 messaging investigation |
| `docs/research/openclaw-deployment-investigation.md` | 0B.4 deployment investigation |
| `docs/research/openclaw-product-experience.md` | 0B.4 product-experience investigation |
| `docs/research/real-work-benchmark-specification.md` | RW-01 through RW-07 specification |
| `docs/research/openclaw-build-versus-reuse-matrix.md` | 0B.4 reuse recommendations, not architecture decisions |
| `docs/research/phase-0b4-execution-proposal.md` | First real-work experiment proposal; later executed as 0B.5 RW-01A |
| `docs/research/phase-0b5-executive-summary.md` | 0B.5 conclusions |
| `docs/research/phase-0b5-rw01a-comparative-results.md` | RW-01A A0/A1/A2 results |
| `docs/research/phase-0b5-evidence/` | Sanitized 0B.5 fixtures, replies, and scores |
| `docs/research/openclaw-native-app-execution-proposal.md` | Native macOS app research and runtime test plan |
| `docs/research/local-multimodal-model-survey.md` | Local vision-model survey |
| `docs/research/local-multimodal-evaluation-proposal.md` | Bounded multimodal download and runtime proposal |
| `docs/research/demonstration-learning-survey.md` | Recording and demonstration-learning research |
| `docs/research/procedural-learning-evaluation-proposal.md` | Learning comparison proposal; execution unauthorized |
| `docs/research/phase-0b5-calculator-tool-proposal.md` | Restricted calculator proposal; execution unauthorized |
| `docs/research/phase-0b6-executive-summary.md` | 0B.6 conclusions |
| `docs/research/phase-0b6-host-resource-assessment.md` | 0B.6 host memory, swap, and abort proposal |
| `docs/research/phase-0b6-local-vision-results.md` | Direct and OpenClaw `qwen3-vl:2b` results |
| `docs/research/rw01-current-disposition-contract.md` | Current-disposition reporting contract |
| `docs/research/rw01-browser-execution-proposal.md` | Disposable webmail and browser-condition proposal |
| `docs/research/rw01-native-desktop-execution-proposal.md` | Native macOS computer-use proposal |
| `docs/research/rw01-yahoo-mail-execution-proposal.md` | Future read-only Yahoo Mail proposal |
| `docs/research/phase-0b6-evidence/` | Sanitized 0B.6 fixtures, replies, and scores |
| `docs/research/phase-0b7-executive-summary.md` | 0B.7 conclusions |
| `docs/research/phase-0b7-managed-browser-results.md` | Disposable EvalMail managed-browser results |
| `docs/research/phase-0b7-host-resource-assessment.md` | 0B.7 host memory and swap samples |
| `docs/research/openclaw-existing-browser-attachment-survey.md` | Existing Chrome attachment research |
| `docs/research/existing-browser-session-benchmark-proposal.md` | Disposable existing-session proposal; execution unauthorized |
| `docs/research/browser-attachment-vs-native-computer-use.md` | Separate browser-native and native-desktop conditions |
| `docs/research/phase-0b7-evidence/` | Sanitized 0B.7 configs, snapshots, and logs |
