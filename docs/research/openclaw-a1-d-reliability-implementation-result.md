# OpenClaw A1-D desktop reliability implementation and validation result

**Status:** Implemented and validated 2026-12-28 America/New_York. Stopped for human review.  
**Parent records:** `docs/research/openclaw-a1-d-result.md`, `docs/research/openclaw-a1-d-reliability-correction-proposal.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-reliability-20261228/`  
**A1-D archive:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-20261228/a1-d-run/`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Model:** `ollama/qwen3:4b-instruct`, text only, 16384 context. Tool Search remains false.

This record covers the approved A1-D reliability and performance correction. It does not implement LocalPilot. No Molty assignment was issued. Upstream OpenClaw was not modified. Desktop MCP `requestTimeoutMs` remains 45000.

## Evidence labels

- **Runtime-verified:** Cua range-selection probe, selection oracle, fake-driver tests, disposable TextEdit fixtures, isolated Cua RPC latency samples, adapter observe and replace timings, hashes, lease status, and daemon status.
- **Source-inspected:** corrected `desktop_adapter.py`, Cua 0.37.0 `press_key` / `type_text` / `get_window_state` schemas, and the preserved pre-change adapter.
- **Unverified:** a fresh Molty desktop trial on the corrected adapter; OpenClaw `mutatingAction` classification; whether an already-running Gateway-spawned adapter process would still be the old binary. No desktop adapter process was running at the end of validation.

## What changed

The live evaluation adapter is now version 0.3.

| Item | Before | After |
| --- | --- | --- |
| Adapter hash | `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325` | `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395` |
| Pre-change copy | — | `backups/a1-d-reliability-20261228/pre/desktop_adapter.py` |
| Post-change copy | — | `backups/a1-d-reliability-20261228/post/desktop_adapter.py` |

Unchanged: model, 16384 context, OpenClaw 45000 ms desktop timeout, Cua Driver 0.37.0, macOS permissions, TextEdit/Calculator allowlists, WhatsApp routing, Molty `alsoAllow` policy, `AGENTS.md`, memory, and Workshop skills.

Policy hash remains `e65fd8ca911523b045e1f34fe6cddaf8852bbf200d581cb56099d944048f85e4`. Manifest hash remains `83bcf401f2043d55cd21825df839e55f7fae29111ac2623e6aed99ae0120f126`. `AGENTS.md` hash remains `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e`. A1-D `SHA256SUMS` still reports 58 OK.

The bounded Cua daemon was restarted once during validation because the live MCP path returned `capability manifest expired` while `cua-driver status` still reported the manifest valid. The restart reused the same 0.37.0 binary, policy, and manifest. Daemon PID changed from 20243 to 90605. Capability manifest sha256 remains `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0`. User policy sha256 remains `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599`.

## Direct range selection

Direct text-range selection is unavailable through currently authorized Cua 0.37.0 tools.

Runtime probe on disposable `range-probe.txt`:

- `get_window_state` with `verbose` and `full_output` returned AXTextArea fields `actions`, `depth`, `element_index`, `element_token`, `frame`, `label`, `parent_index`, `role`, and `value`. No selected-range or selected-text field was present.
- `type_text` rejected `start`, `length`, `range`, and `selected_range`.
- `set_value` rejected `start` and `length`.
- `hotkey`, `run_steps`, and `verify_state` were refused by policy. `invoke_menu` was explicitly denied.
- `list_windows` without a pid was refused as desktop display observation outside the capability manifest.

The adapter therefore does not set `AXSelectedTextRange` and does not call unauthorized tools.

## Selection method implemented

Because direct range selection is unavailable, `replace_text` now uses wrap-safe word and character navigation:

1. `cmd+up` to the document start.
2. `option+right` to each verified macOS word stop that does not pass the match start.
3. `right` for the remaining characters.
4. `option+shift+right` and `shift+right` to select the unique match.
5. Reread the complete document. If the text changed during selection, insert is refused.
6. One `type_text` of the replacement.
7. Reread and exact expected-document verification.

Operator oracle results:

- Character selection of `TOKEN-HOLD`, `café`, and `TOKEN-ONCE` matched.
- `cmd+up` placed the caret at index 0.
- `option+right` stops matched `Status`, `Status: HOLD`, `Reviewer`, `Molty`, `TOKEN`, `HOLD`, `café`, and `東京`. Hyphen, colon, spaces, and newlines are separators.
- `option+shift+right` selected the same stops.
- `down` moved by visual line on the wrapped fixture. `home` and `end` did not move the caret. `cmd+left` and `cmd+right` moved to visual line edges. Those keys are wrap-unsafe and are not used by `replace_text`.
- Planner selection of `TOKEN-HOLD` was confirmed before insert by an operator marker probe.

Cua still cannot read the selected range. The adapter therefore cannot confirm the selected span through an authorized observe. It confirms that the document text is unchanged after selection, then verifies the exact resulting document after insert. Fixture tests used an operator marker oracle for pre-insert selection checks.

Unique-match and exact-document verification are preserved. Repeated `TOKEN` was refused. `set_value` remains refused for a nonempty TextEdit document.

## Cancellation, leases, deadlines, and outcomes

Implemented adapter behavior:

- Stdin is read concurrently, so `notifications/cancelled` can arrive during an in-flight call.
- Lease, owner, expiry, and unlock state are rechecked before every mutating Cua call.
- Each `Driver.rpc` has a 5 s deadline. A late reply from a timed-out id is ignored.
- One action has a 36 s adapter deadline, inside the unchanged 45 s OpenClaw timeout.
- If the estimated navigation cost exceeds the action budget, `replace_text` refuses before mutation.
- Replies include `operation_id` and `outcome`: `not_started`, `verified_success`, `verified_failure`, `cancelled`, or `unknown`.
- After `cancelled`, `unknown`, or `verified_failure`, another write is refused until observe.
- An identical retry after verified success returns success without a second write when the current document already matches the expected result and the operation record matches lease owner, app, window, title, and expected document hash.
- Content, edited indicators, and save evidence are reported separately. The adapter does not read disk bytes. `Document saved` remains `unknown`.

The adapter still does not expose AppleScript or filesystem access. Operator fixture inspection used AppleScript document reads and TextEdit window control.

## Test results

No LLM was used. `receiving-note.txt` remained hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`, open, and unmodified.

### Fake-driver tests

All nine cases passed:

| Case | Result |
| --- | --- |
| Duplicate retry after verified success | Pass. One `type_text`. |
| Cancel before first mutation | Pass. Zero mutating calls. |
| Cancel during blocked press | Pass. Outcome `cancelled`. Document reread. Retry refused until observe. |
| Lease expiration during operation | Pass. No `type_text`. |
| Lease revocation during operation | Pass. No `type_text`. |
| RPC deadline on hung `press_key` | Pass. Outcome `unknown` in 2.521 s. Retry refused. |
| Delayed reply within deadline | Pass. |
| Late reply from a timed-out RPC | Pass. Later observe succeeded and did not consume the stale reply. |
| Budget refuse before mutation | Pass. Zero mutating calls. |

### Disposable TextEdit tests

| Case | Result | After latency |
| --- | --- | --- |
| Short unique replace | Pass | 5.839 s |
| Blank-line document | Pass | 5.219 s |
| Repeated match refuse | Pass | 0.037 s |
| Unicode `café` | Pass | 4.287 s |
| Unicode replacement text | Pass | 6.233 s |
| Multiline replacement | Pass | 4.830 s |
| Wrapped-line document | Pass | 16.833 s |
| Mid document, match at character 143 | Pass | 15.642 s |
| Long document, match at character 499, 98 keys | Pass, refused before mutation | 0.037 s |
| Idempotent retry | Pass | 0.036 s |
| Live budget refuse | Pass | 0.038 s |
| Cancel during wrap replace | Pass. Outcome `cancelled`. Document unchanged. | 0.644 s after cancel |
| Lease expiry during wrap replace | Pass. Outcome `cancelled`. Operator read showed the original text. Adapter reread was unavailable because the lease had expired. | 0.776 s after expiry |
| Adapter deadline after dispatch | Pass. Outcome `unknown`. Document unchanged. | 11.004 s |
| Selection before insert | Pass. Marker replaced exactly `TOKEN-HOLD`. | — |
| Save evidence | Pass. Adapter reported content, both edited indicators, and `saved: unknown`. Operator disk bytes matched only after `cmd+s`. | — |
| receiving-note untouched | Pass | — |

The first fixture pass marked blank and wrap as failed because the test required the original find string to disappear. `TOKEN-BLANKED` still contains `TOKEN-BLANK`, and `TOKEN-WRAPPED` still contains `TOKEN-WRAP`. Exact document equality was the correct check. Both replacements had already matched the expected documents.

## Latency

Isolated Cua RPC samples on this host:

| Call | n | min | median | p95 | max |
| --- | --- | --- | --- | --- | --- |
| `press_key` | 20 | 0.288 s | 0.546 s | 0.587 s | 1.050 s |
| `type_text` | 5 | 0.530 s | 0.653 s | 0.691 s | 0.694 s |

`desktop__observe` on the corrected adapter: n=6, median 0.186 s, p95 0.196 s, max 0.198 s.

Adapter `key` actions, which include settle and reread: n=12, median 1.043 s, p95 1.272 s, max 1.532 s.

Before/after `replace_text` through verification:

| Fixture | Before, old per-character adapter | After, word/character adapter |
| --- | --- | --- |
| Short `TOKEN-HOLD` | 15.889 s | 5.839 s |
| Wrapped `TOKEN-WRAP` at character 167 | 80.612 s | 16.833 s |

The old wrapped replacement completed in 80.612 s. That is beyond the unchanged 45 s OpenClaw timeout. The corrected adapter completed the same class of replacement in 16.833 s.

## Assessment of the 12-second target

The proposed targets were:

- one `press_key` or `type_text` RPC p95 at most 0.70 s
- observe at most 3 s
- `replace_text` through verification at most 12 s
- adapter RPC deadline 5 s
- OpenClaw timeout remain 45000 ms

Measured against those targets:

- Isolated `press_key` p95 0.587 s meets 0.70 s. One sample reached 1.050 s.
- Isolated `type_text` p95 0.691 s meets 0.70 s on five samples.
- Observe meets 3 s.
- Short, blank, unicode, and multiline replacements met 12 s.
- Mid replacement at character 143 took 15.642 s and missed 12 s.
- Wrapped replacement at character 167 took 16.833 s and missed 12 s.
- The 514-character long fixture was refused before mutation because the conservative estimate was 76.6 s against a 36 s action budget.

The 12-second target is met for the short supported fixtures and missed for the longer documents that still completed inside the 36 s adapter budget and the 45 s OpenClaw timeout. Documents whose estimated cost exceeds the action budget are refused before mutation.

The estimator uses 0.70 s per navigation key plus 8 s overhead. Measured isolated key cost is closer to 0.55 s, so the estimator refuses earlier than a typical run would actually need. That is conservative.

## Remaining limitations

- Cua 0.37.0 still cannot set or read a text selection range through authorized tools. Pre-insert selection confirmation remains an operator check.
- OpenClaw still classifies `desktop__act` as `mutatingAction: false`. The adapter result text now carries `operation_id` and `outcome`.
- The adapter cannot read disk bytes, so save success stays `unknown` even when visible indicators and operator disk reads agree.
- Window title and `AXMenuButton "Edited"` disagreed after several successful edits. The adapter now reports that disagreement instead of collapsing it into `saved: no`.
- After lease expiry, the adapter stops mutation and cannot reread the document until a lease is restored.
- `replace_text` on mid and wrapped fixtures missed the 12 s target.
- Documents that need about 40 or more estimated navigation keys are refused under the current 36 s budget.
- Visual line keys remain unreliable or wrap-unsafe and are unused.
- No Molty trial was run. Readiness for the next agent trial is a human-review decision.

## Readiness for the next agent trial

The corrected adapter is ready for human review. It is not yet authorized for another Molty assignment.

A later trial, if approved, should:

1. Confirm the Gateway spawns adapter hash `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`.
2. Keep the 45000 ms timeout, model, allowlists, and restored Molty tool policy unchanged.
3. Treat a desktop timeout or `cancelled` / `unknown` outcome as unresolved until observe.
4. Use documents whose unique match stays inside the measured short-to-wrap range, or accept that a longer document may be refused before mutation.
5. Keep save verification operator-visible: content, edited indicators, and disk bytes remain separate.

Validation stopped here for human review.
