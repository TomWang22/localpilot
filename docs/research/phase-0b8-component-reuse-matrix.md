# Phase 0B.8 component reuse matrix

**Status:** research conclusion from Phase 0B.8 inspection and the disposable existing-session run.  
**Not a LocalPilot architecture decision.**

OpenClaw currently mixes deterministic runtime checks with model-selected actions. The matrix records what can be reused later and what remains unproven.

## What the runtime enforces, and what it leaves to the model

| Responsibility | Current OpenClaw behavior | Evidence | Reuse candidate |
| --- | --- | --- | --- |
| Tool argument validation | Missing profile names fail. `profile` itself is an unrestricted optional string | source-inspected; 0B.7 runtime-verified | Validate against the configured profile set before dispatch |
| Authorized application selection | Browser profile config selects managed, existing-session, or extension drivers. The model can still name any profile string | source-inspected; 0B.8 CLI runtime-verified | Bind a task to one approved profile or window outside the model |
| Task progress | The 0B.7 agent stopped after a failed call and a text tool call. No runtime mailbox checklist advanced the task | previously runtime-verified | Keep task state in the runtime |
| Evidence collection | Snapshots and tab lists are runtime observations. Efficient snapshots omitted the message body | runtime-verified | Prefer default structured snapshots for mail evidence |
| Context management | 0B.7 prompt estimate exceeded the 8192-token window and compaction failed | previously runtime-verified | Keep tool schemas and observations bounded before the model turn |
| Error recovery | The missing-profile error listed available profiles. The model did not successfully retry | previously runtime-verified | Runtime retry only for omitted or invalid profile, if policy allows |
| Human approval | Chrome MCP docs require an attach consent prompt. This run did not observe that prompt. Computer control needs OS permissions and tool policy | documented; consent runtime untested | Keep consent and TCC outside the model |
| Deterministic aggregation | No mailbox aggregation ran in this phase | untested | Do not ask the model to count mail if the runtime can extract rows |
| Permission enforcement | Chrome MCP attach exposed the decoy tab. `browser stop` did not durably revoke later tab listing. Extension Selected tabs is source-enforced and untested | runtime-verified for Chrome MCP; source-inspected for the extension | Enforce tab or window scope in the control component |

## Component comparison

| Component | Existing authenticated app | Scope control | Independent of OpenClaw | Runtime in this phase | Reuse note |
| --- | --- | --- | --- | --- | --- |
| Managed `openclaw` browser | No. Separate profile | Isolated profile, not the user's tab | No | Previously runtime-verified | Useful harness, wrong product session |
| Chrome MCP existing-session | Yes, disposable profile | Profile-wide. Decoy tab was visible | Uses packaged Chrome DevTools MCP | runtime-verified | Can operate an existing tab. Cannot yet confine or durably revoke |
| Chrome extension | Documented yes | Selected tabs group, if configured | Needs extension and native host | untested | Strongest documented tab scope. Default All tabs is unsafe |
| Peekaboo | Documented yes for ordinary apps | App and window targeting | Yes | untested | AX maps and local OCR do not require a vision model |
| CUA Driver | Documented yes | Window, session, and optional capability manifest | Yes | installed as a library; runtime untested | Independent permission modes and revoke commands exist |
| OpenClaw `computer` tool | Documented yes, with companion and vision model | Tool policy and OS permissions | No | blocked | Vision requirement is exposure policy, not a driver necessity |

## Potential reuse without a final architecture choice

- Keep browser attach and native desktop control as separate providers.
- Put profile, tab, window, and origin checks in the provider, not in the prompt.
- Use structured snapshots or accessibility trees before screenshots.
- Treat `browser stop` as detach, and add an explicit revoke that later observation cannot undo.
- Keep local inference optional for control paths that already return structured UI.

## Not decided

- Final LocalPilot control plane
- Whether Chrome MCP, the extension, Peekaboo, or CUA is the product path
- Whether a local model can complete even the short existing-session task
