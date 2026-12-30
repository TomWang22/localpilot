# Phase 0B.5 executive summary

**Status:** Phase 0B.5 executed on 2026-12-26 America/New_York. Track A ran the authorized 10-message RW-01A comparison. Tracks B, C, D, and E recorded research and execution proposals only. LocalPilot implementation remains out of scope.  
**Target:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Model used:** existing `llama3.2:3b`. `llama3.1:8b` stayed unloaded. No additional model was downloaded.  
**Native app:** not installed. No desktop permission was granted.

Evidence is in `docs/research/phase-0b5-evidence/`. Companion records cover RW-01A results, native-app planning, local multimodal research, demonstration learning, and the restricted calculator proposal.

## Answers

**Can OpenClaw, with the current local 3B text model, reliably complete RW-01A?**  
No, on the executed 10-message evidence. Direct Ollama produced a partial report. OpenClaw with the same text and tools disabled failed the required schema and still failed arithmetic. OpenClaw with read-only files listed the fixtures, did not read them, overflowed the 8192-token budget, and returned unexecuted Python.

**Did OpenClaw improve the same text task over direct Ollama?**  
No. A0 was the only condition that returned parseable required JSON, and that JSON was still wrong. A1 hid tools successfully and still failed the report contract. A2 exposed only `ls` and `read`, executed `ls`, and failed to extract message evidence.

**Should the 30-message and 100-message sets run now?**  
No. Those sets were prepared and left unexecuted. Earlier conditions did not produce a reliable report, and A2 already overflowed context on 10 short files.

**Is a restricted calculator available without unrestricted shell?**  
Not as a first-party tool. A supported plugin path exists. A separate proposal records a later calculator experiment. Unrestricted `exec` stayed denied.

**Can the native macOS app be treated as ready for isolated computer-use evaluation?**  
No. Official app `2026.12.20` is listed, while pinned Gateway `2026.12.21` has no macOS DMG. Pinned docs still link `2026.10.3`, and the pinned Sparkle feed currently advertises `2026.12.17`. Default app launch uses `~/.openclaw` and port `18789`. `OPENCLAW_HOME` alone does not relocate the app state root. Compatibility, isolated-state reuse, signing inspection, and every computer-use runtime check remain unexecuted.

**Are local multimodal models ready to select?**  
No. Several Apache-licensed or otherwise locally listed vision models exist. None was downloaded or loaded. Vendor GUI scores are vendor claims. OpenClaw can describe images through a separate `imageModel`, while `computer` still depends on the session model vision gate.

**Can current OpenClaw recording become demonstration learning?**  
Not on current evidence. CUA recording can keep agent action turns with screenshots, accessibility state, and timestamps according to installed driver docs. Peekaboo, the default macOS provider, advertises recording false. Replay re-invokes recorded arguments and is not a learned procedure. No supported human-demonstration compiler was found. Runtime recording was not executed.

**Did the host remain inside abort criteria?**  
Yes. Free memory stayed at or above 25%. Swap used rose above 6800 MB after the 3B load, and the combined abort rule also requires free memory below 20%. That second condition stayed unmet.

## Supported conclusions

- RW-01A text evaluation is now runtime-tested on this host with `llama3.2:3b`. The result is failed reliable reporting.
- Direct local inference extracted more of the fixture than the OpenClaw workspace condition, and still failed reconciliation and rates.
- Narrow OpenClaw tool policy worked: A1 exposed no tools; A2 exposed only `ls` and `read`. Policy success did not produce task success.
- Historical email analytics remain unsolved for LocalPilot. The official IMAP trigger still ignores existing mail. Exported-file analysis failed on the current 3B path.
- Deterministic office arithmetic should stay outside the model. A calculator plugin is a later experiment, not a current capability.
- Computer use, native-app isolation, local vision, and demonstration learning remain deferred pending later approvals.
- OpenClaw remains a candidate source of Gateway, session, and tool-policy machinery. Current evidence does not support treating it as a reliable office-work foundation by itself.

## What LocalPilot must still independently own

On current evidence, LocalPilot cannot rely on OpenClaw alone for:

- evidence-backed historical email analytics and exact rates
- deterministic calculation
- consequential GUI approval
- nontechnical operation
- demonstration-based procedural learning
- verified local multimodal computer use

These are research conclusions, not accepted architecture decisions.

## Unexecuted, blocked, and failed conditions

| Item | Status |
| --- | --- |
| A0 / A1 / A2 on 10 messages | Executed; A0 partial; A1 fail; A2 fail |
| 30-message and 100-message sets | Not run |
| Calculator plugin | Not implemented; proposal only |
| Native app install and permission grants | Not authorized; not done |
| Computer-use runtime checks 1–9 | Not run |
| Vision-model download or load | Not authorized; not done |
| Skill mutation and learning experiments | Not authorized; not done |
| Personal mailbox, messaging accounts, LAN bind, persistent services | Not used |

## Next step

Stop after these results and proposals. Later phases need explicit approval before any native-app install, permission grant, model download, calculator plugin, larger RW-01A set, or LocalPilot implementation.
