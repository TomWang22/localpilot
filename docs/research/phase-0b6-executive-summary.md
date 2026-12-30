# Phase 0B.6 executive summary

**Status:** Phase 0B.6 executed on 2026-12-26 America/New_York. Bounded local vision evaluation and execution proposals are recorded. LocalPilot implementation remains out of scope.  
**Target:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Model used:** authorized `qwen3-vl:2b` only. `llama3.1:8b` stayed unloaded. No other model was downloaded.  
**Mailbox:** the personal Yahoo mailbox was not accessed.  
**Native app:** not installed. No desktop permission was granted.

Companion records:

- `docs/research/phase-0b6-host-resource-assessment.md`
- `docs/research/phase-0b6-local-vision-results.md`
- `docs/research/rw01-current-disposition-contract.md`
- `docs/research/rw01-browser-execution-proposal.md`
- `docs/research/rw01-native-desktop-execution-proposal.md`
- `docs/research/rw01-yahoo-mail-execution-proposal.md`
- `docs/research/phase-0b6-evidence/`

## Accepted Phase 0B.5 result

The current `llama3.2:3b` configuration failed reliable historical email analysis on the 10-message RW-01A set. That experiment was not repeated. The 30-message and 100-message sets were not run. Fixtures and the independent checker remain.

## Answers

**Can a nontechnical user currently ask OpenClaw to review Yahoo Mail and report rejected, moving-forward, and limbo applications?**  
No. The personal mailbox was not accessed. Current local models and computer-use gates do not support that user experience.

**Did the refined reporting contract change the 10-message labels?**  
Yes, as a contract only. Current disposition is now exactly one of rejected or explicitly closed, moving forward, in limbo, or unclear. Interview and assessment history stay separate. The remapped fixture totals are 5 applications: 2 rejected, 1 moving forward, 1 in limbo, 1 unclear. Those totals were not produced by a model in this phase.

**Was the host suitable for the authorized vision load?**  
Yes under the existing abort criteria, with high swap already present. Free memory stayed at or above 24%. Swap used later exceeded 10 GB. Stricter abort criteria are proposed for later runs.

**Did `qwen3-vl:2b` reliably read and ground the disposable screenshots?**  
No. Direct 1024-token replies were empty. Direct 4096-token replies failed on 4 of 6 screens because thinking consumed the budget. Two screens returned partial JSON and failed coordinate grounding.

**Did OpenClaw accept image input from the same local model?**  
Yes. Gateway `infer model run --file` and `infer image describe` both processed the disposable confirmation screenshot. Description success is not computer-use success.

**Was the computer-use capability gate satisfied?**  
No. `view_image` was exposed. `computer` was not. No node was paired. The native app was absent. The agent inspection turn also overflowed the 8192-token window.

**Can the pinned managed browser run the later browser-native condition without additional installation?**  
No extra browser install was identified. Google Chrome is present, and the OpenClaw browser CLI is present. Runtime start was not executed. Current evaluation config still disables the browser plugin.

**Is the signed macOS app ready for isolated computer use against the pinned Gateway?**  
No. Compatibility remains untested. Installation and permission grants remain unauthorized.

**Should personal Yahoo Mail be opened now?**  
No. A later read-only proposal is recorded and requires explicit approval.

## Supported conclusions

- Phase 0B.5 text failure stands. Do not rerun that same 3B experiment without a meaningful model, orchestration, or decomposition change.
- Current-disposition reporting must count unique applications and compute totals outside the language model.
- Email-only analysis cannot establish applications with no email evidence.
- `qwen3-vl:2b` is a thinking build. Disabling thinking did not work on this tag.
- Local image input through OpenClaw is runtime-confirmed for one disposable screenshot. Computer use is not.
- A disposable EvalMail site now exists for later browser and visual conditions. The agent was not given that site in this phase.
- The restricted calculator proposal remains the reporting-layer plan. General-purpose calculation mechanisms were not surveyed again.

## Unexecuted, blocked, and failed conditions

| Item | Status |
| --- | --- |
| 0B.5 10-message RW-01A | Accepted as failed; not repeated |
| 30-message and 100-message sets | Not run |
| Direct `qwen3-vl:2b` screenshot evaluation | Executed; unreliable |
| OpenClaw image input | Executed; image accepted; structured grounding failed |
| OpenClaw computer-use gate | Inspected; `computer` not exposed; desktop control not run |
| Managed-browser runtime | Not started |
| Native app install and permission grants | Not authorized; not done |
| Yahoo Mail access | Not authorized; not done |
| Calculator plugin | Not implemented; prior proposal retained |
| Additional or larger model download | Not done |

## Next step

Stop after these results and proposals. Later phases need explicit approval before native-app install, permission grants, managed-browser execution, Yahoo Mail access, another model download, calculator-plugin work, larger RW-01A sets, or LocalPilot implementation.
