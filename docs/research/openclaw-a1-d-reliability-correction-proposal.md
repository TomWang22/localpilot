# OpenClaw A1-D desktop reliability and performance correction proposal

**Status:** Approved and applied 2026-12-28 America/New_York. Implementation and validation are recorded in `docs/research/openclaw-a1-d-reliability-implementation-result.md`. Stopped for human review.  
**Parent record:** `docs/research/openclaw-a1-d-result.md`  
**Scope:** Correct desktop execution reliability and performance after the verified A1-D timeouts.  
**Unchanged boundaries:** TextEdit and Calculator only. No new apps, no shell, no browser, no email, no personal documents, no Cua upgrade, no model change, no timeout increase, no allowlist expansion, no LocalPilot implementation.

A1-D selected the desktop tools and eventually produced the requested document text. The assignment still failed as specified. Each `desktop__act` `replace_text` exceeded OpenClaw's 45000 ms MCP timeout, OpenClaw reported failure, and the adapter continued mutating TextEdit after cancellation was ignored. Molty then treated those timeouts as proof that nothing had changed.

This proposal does not apply adapter, prompt, policy, manifest, timeout, or model changes. It does not issue another Molty assignment. Existing A1-D evidence remains in `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-20261228/a1-d-run/`.

## Evidence labels

- **Runtime-verified:** A1-D trajectory, TextEdit unified log, later document observations, A1-R disposable `replace_text` validation, live Cua Driver 0.37.0 version and daemon status, and current hashes.
- **Source-inspected:** `desktop_adapter.py`, Cua 0.37.0 tool schemas and binary strings, OpenClaw MCP timeout/cancel path, and OpenClaw `classifyToolCall`.
- **Measured from preserved A1-D evidence:** per-key TextEdit selection intervals during the three timed-out replacements.
- **Unverified:** whether any currently allowed Cua call can set `AXSelectedTextRange`; whether line or word navigation is reliable on background TextEdit; whether native Find and Replace can be driven safely; live latency of those alternative methods; whether OpenClaw would honor MCP tool annotations for `mutatingAction`.

No new desktop mutation was run for this proposal. The receiving-note fixture, adapter, policy, manifest, and restored Molty tool policy were left unchanged.

## Current verified state

- Config checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.
- Adapter hash `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325`.
- `AGENTS.md` hash `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e`.
- Cua Driver 0.37.0, bounded daemon PID 20243.
- Capability manifest sha256 `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0`.
- User policy sha256 `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599`.
- On-disk `work/receiving-note.txt` hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`.
- No desktop lease is issued.
- Desktop MCP `requestTimeoutMs` remains 45000. `connectionTimeoutMs` remains 15000.

## 1. Efficient text editing

### Current method

Source-inspected adapter `select_span`:

1. `cmd+up`
2. one `right` for each character before the match
3. one `shift+right` for each character of `find`
4. one `type_text` of the replacement

Each key is a separate Cua `press_key` RPC. `MAX_SELECT_KEYS` is 400. The method is generic. It is not assignment-specific. It is also linear in document offset, so a match near the end of even a short note can exceed the 45 s timeout.

A1-D runtime-verified selection counts matched that method exactly: 86, 100, and 106 selection events.

### Measured cost of the current method

Measured from the preserved A1-D TextEdit log:

| Replacement | Selection events | Span | Median interval | Mean interval | Max interval |
| --- | --- | --- | --- | --- | --- |
| `Status: HOLD` | 86 | 43.876 s | 0.531 s | 0.516 s | 0.582 s |
| `Reviewer:` | 100 | 53.365 s | 0.546 s | 0.539 s | 0.571 s |
| `Reviewer: Molty` | 106 | 56.356 s | 0.536 s | 0.537 s | 0.627 s |

At the measured median of about 0.53 s per key, 45 s buys about 84 keys. That is already below the first A1-D replacement. A 400-key selection would take on the order of 212 s. Raising the OpenClaw timeout would hide the defect. It is not proposed.

A1-D observes completed in 0.906 s and 0.221 s when they were not blocked behind a still-running act. The third observe took 7.796 s because the previous replacement was still running. Those observe times include adapter and Cua work. They are not isolated `press_key` RPC measurements.

### Cua Driver 0.37.0 capabilities

Source-inspected installed schemas and live `cua-driver describe`:

| Capability | What 0.37.0 exposes | Current allowlist |
| --- | --- | --- |
| `type_text` | Inserts through `AXSetAttribute(kAXSelectedText)` into the current selection. Does not itself select a named span. `delay_ms` applies only to CGEvent fallback. | Allowed, background only, text max 500 |
| `press_key` | One key, optional modifiers. Supports arrows, `home`, `end`, letters, and digits. | Allowed, background only |
| `set_value` | Writes whole `AXValue`. A1-R showed this replaces a TextEdit document. | Allowed, but adapter refuses nonempty TextEdit `set_value` |
| `hotkey` | One chord. Menu equivalents may use accessibility. Effect is unverifiable. | Not in manifest `allow.tools` |
| `invoke_menu` | Invokes an exact menu path. | Denied |
| `run_steps` | Batches up to 64 action steps in one call. | Not allowed |
| `run_script` | Scripted driver calls. | Denied; daemon started with `CUA_DRIVER_DISABLE_RUN_SCRIPT=1` |
| `verify_state` | Predicate check against one window. | Not allowed |
| `get_window_state` | Returns role, label, value, selected, frame. No selected-range field in the schema. | Allowed |
| Direct `AXSelectedTextRange` setter | Binary contains `AXSelectedTextRange`. No MCP tool sets a text range. | Not available |

Cua's own instructions prefer `run_steps` for batched actions. The current bounded profile does not allow that tool. Expanding the allowlist is out of scope for this correction.

### Direct text-range selection

This is the preferred editing method if a later approved probe shows that Cua 0.37.0 can set a text selection range through an already allowed tool. A single range set plus one `type_text` would make `replace_text` independent of document offset.

That capability is unverified. The public 0.37.0 tool list has no range-selection tool. `get_window_state` does not return `AXSelectedTextRange`. The adapter must not bypass Cua and write accessibility attributes itself. If the later probe cannot set a range through Cua, this method is rejected. A Cua upgrade is not proposed.

### Batched keyboard actions

`run_steps` could collapse many `press_key` calls into one RPC, but:

- it is not on the current allowlist
- its maximum is 64 steps, while A1-D needed 86 to 106 keys
- batching the current per-character method would still dispatch one mutation per character

Batching is therefore not a sufficient correction by itself. It is not proposed unless a later review separately approves an allowlist change. This proposal stays inside the current allowlist.

### Native TextEdit Find and Replace

Native Find could locate a unique span without walking every character. It is a poor primary method:

- `invoke_menu` is denied
- `hotkey` is not allowed
- `press_key` can send `cmd+f`, but the Find UI, replacement field, Replace versus Replace All, and focus state would all have to be observed and verified
- a failed Find session can leave the document or UI in a partial state
- Replace All is unsafe for a unique-span contract

Find and Replace is not proposed as the correction. It remains a rejected alternative unless later evidence shows the other methods cannot meet the latency target.

### Line and word navigation

This is the proposed in-allowlist candidate if direct range selection is unavailable.

`press_key` already supports `home`, `end`, arrows, and modifiers including `option` and `shift`. A generic selector can:

1. move to the start of the document
2. move by line to the line containing the unique match
3. move to the start of that line
4. select only the needed span, using word or character movement inside the affected lines

For the A1-D Status line, character navigation needed 86 keys. Line navigation would need on the order of the line index plus the match length, not the character offset 73. That estimate is unverified until a disposable fixture measures it.

This remains generic `replace_text` logic. It does not hardcode Status, Reviewer, Total, or any other assignment string.

Word and line movement on background TextEdit is unverified. If it is unreliable, the later tests must reject it rather than fall back to whole-document `set_value`.

### Comparison

| Method | Offset-independent | Uses current allowlist | Generic | A1-D fit | Status |
| --- | --- | --- | --- | --- | --- |
| Current per-character navigation | No | Yes | Yes | Failed: 86 keys already exceeded 45 s | Replace |
| Direct `AXSelectedTextRange` plus `type_text` | Yes | Only if Cua can do it with allowed tools | Yes | Best if verified | Probe first |
| Line/word navigation plus `type_text` | Mostly | Yes | Yes | Likely fits if reliable | Fallback candidate |
| `run_steps` batching of current keys | No | No | Yes | Still too many steps | Not proposed |
| Native Find and Replace | Yes if UI works | Partial | Yes | Fragile | Rejected as primary |
| Whole-document `set_value` | Yes | Yes | Yes | Unsafe | Remains refused |

The later implementation should keep one `replace_text` contract: unique `find`, replacement `text`, reread, and exact expected document. Only the internal selection method changes.

## 2. Cancellation and deadlines

### Current defects

Source-inspected:

- Adapter `serve()` reads one stdin line at a time and ignores any message without an `id`. `notifications/cancelled` is ignored.
- `handle()` checks the lease only at the start of the call.
- `select_span` does not recheck cancellation, lease expiry, or revocation between keys.
- `Driver.rpc` writes a request and waits on stdout with no timeout.
- OpenClaw MCP timeout aborts the client wait and the MCP client sends `notifications/cancelled`. A1-D runtime-verified that TextEdit mutation continued after that timeout.

Cua Driver 0.37.0 itself has cancellation and deadline outcomes. Binary strings include `request_cancelled` / `Cancelled before dispatch`, `deadline_exceeded` / `Deadline elapsed before dispatch`, and `action_interrupted` / `Request interrupted after dispatch`. Cua guidance also says never to replay a cancelled, partial, or unknown action blindly. The adapter does not currently forward cancellation to Cua, and it does not bound `Driver.rpc`.

### Proposed handling

1. **Read cancellation while an action is running.** The adapter must accept stdin concurrently with the in-flight `tools/call`. A `notifications/cancelled` for the active request id sets a cancel flag. Other notifications remain ignored.

2. **Stop dispatching new mutations after cancel, lease expiry, or revocation.** Before every mutating Cua call, recheck:
   - cancel flag
   - lease presence, owner, and expiry
   - Mac unlocked
   - driver still alive
   If any check fails, dispatch no further `press_key`, `type_text`, `set_value`, click, or save.

3. **Account for already-dispatched operations.** A key or insert that has already been sent cannot be reversed automatically. After stopping, the adapter must reread the document if the lease still allows observation, then report the current text and an unknown or partial outcome. It must not claim that no mutation occurred.

4. **Bound `Driver.rpc`.** Each Cua RPC gets a deadline. If stdout does not return in time, the adapter treats that call as unknown, stops further mutation, and does not start a compensating write. Killing the driver mid-call is a last resort and itself creates an unknown outcome.

5. **Keep the OpenClaw 45000 ms timeout unchanged.** The adapter deadline for one `replace_text` must finish verification well inside that timeout. The correction is faster, cancellable execution, not a longer wait.

Lease expiry during A1-D itself is unverified. The current adapter would still continue a started `replace_text` after expiry, because the lease is checked only once.

## 3. Mutation outcome semantics

OpenClaw currently collapses an MCP timeout into a tool error. A1-D `lastToolError` recorded `executionStarted: true` and `mutatingAction: false`. That classification is wrong for `desktop__act`.

The adapter reply, which is the surface the model actually reads, must distinguish:

| Outcome | Meaning | Safe next step |
| --- | --- | --- |
| `not_started` | Lease, observe, uniqueness, or recheck refused the write before any mutation | Correct the request or observe again |
| `running` | Mutation is in progress. Used only if a future interface can report progress. | Wait or cancel. Do not start a second write. |
| `verified_success` | Reread document equals the expected result | Continue |
| `verified_failure` | Mutation finished and the reread document does not equal the expected result | Observe. Do not retry the same write blindly. |
| `cancelled` | Stopped after cancel, lease loss, or deadline, before verification completed | Observe. Treat as unknown until the document is reread. |
| `unknown` | Dispatch may have happened, but the result could not be verified | Observe. Do not assume success or failure. |

A timeout after dispatch must be reported as `cancelled` or `unknown`, never as `not_started`.

### Operation IDs, deduplication, and retry

Proposed adapter behavior:

- Assign each `tools/call` an operation id and return it in the result text.
- Record the last mutating operation: tool, arguments, pre-document hash, expected document hash, outcome.
- On a later `replace_text` with the same `find` and `text`:
  - if the current document already equals the expected result, return `verified_success` and do not write again
  - if the current document still equals the pre-write document, a retry may be allowed
  - otherwise return `unknown` or `verified_failure` and require observation
- After `cancelled` or `unknown`, refuse another write until a fresh observe.
- Do not treat OpenClaw `replaySafe` as authority. A1-D tool metas already marked the desktop calls `replaySafe: false`.

The current adapter already refuses a missing `find` after a successful write, which accidentally prevented A1-D from duplicating the first two replacements. That is not a sufficient idempotency rule. A retry of `Status: HOLD` after a timeout would now fail to find the original text, and Molty could misread that refusal as proof the first write never happened.

## 4. State verification

A1-D left four saved-state signals in disagreement:

- visible TextEdit text matched the requested contents
- on-disk file matched that text after an 11:30:26 TextEdit write
- window title and adapter tree showed `Edited`
- AppleScript reported `modified` false

A1-R had already recorded the opposite class of error: disk content changed while the observation still showed `Edited`. Dispatch success is not document success, and one save indicator is not save success.

Proposed verification rules:

1. **Content.** After every write or save, reread the complete `AXTextArea` value. Success requires exact equality with the expected document.
2. **Edited state.** Report each indicator separately: window title, `AXMenuButton "Edited"`, and any other available modified flag. Do not collapse disagreement into `saved: yes`.
3. **Disk.** When a save is requested, compare on-disk bytes with the visible document. Disk match alone is not enough. Visible match alone is not enough.
4. **Unknown.** If indicators disagree, report `saved: unknown` and list the disagreement.
5. **Independent of dispatch.** `effect: confirmed` or a completed `press_key` is not verification.

The adapter already says a successful dispatch is not proof that the document changed or was saved. A1-D never received that adapter reply because OpenClaw timed out first.

Save remains a separate action. `replace_text` must not save as a side effect.

## 5. OpenClaw integration

### Incorrect `mutatingAction: false`

Source-inspected `classifyToolCall` in installed OpenClaw:

- Known mutating tools include `write`, `edit`, `apply_patch`, and similar names.
- Unknown names are mutating only if they start with `message_` or contain `send`.
- `desktop__act` matches neither rule, so `mutatingAction` stays false.
- The classifier uses the `action` argument, not the adapter's `do` argument.

This is an OpenClaw limitation for custom MCP tools. It is not caused by the adapter omitting a result field. A1-D runtime-verified the false classification on the timed-out acts.

Without modifying upstream OpenClaw, this proposal cannot make `lastToolError.mutatingAction` true. The adapter can still tell the model the truth in the tool result text. A later prompt line may also tell Molty that a desktop timeout is not proof of no mutation. That prompt change is not applied here.

MCP tool annotations on the adapter `tools/list` response are not used by `classifyToolCall`. Adding `destructiveHint` would not fix the A1-D artifact.

### What can be done without modifying upstream

| Correction | Supported without upstream change |
| --- | --- |
| Faster `replace_text` selection | Yes, adapter only |
| Handle `notifications/cancelled` | Yes, adapter only |
| Recheck lease during a long action | Yes, adapter only |
| Bound `Driver.rpc` | Yes, adapter only |
| Explicit outcome text | Yes, adapter only |
| Observe-before-retry and idempotent already-applied writes | Yes, adapter only |
| Separate saved-state indicators | Yes, adapter only |
| Keep 45000 ms MCP timeout | Yes, leave config unchanged |
| Make OpenClaw `mutatingAction` true for `desktop__act` | No, upstream classifier |
| Make OpenClaw wait for a late adapter reply after timeout | No, current MCP client rejects on timeout |
| Rely on OpenClaw to stop the adapter after cancel | No, adapter currently ignores cancel |

The useful integration rule is: finish or cancel inside the existing OpenClaw timeout, and make the model-visible result describe the real mutation outcome. Do not depend on OpenClaw's mutation classifier.

## 6. Performance target

Measured A1-D cost of the current method: about 0.53 s per selection key, plus later insert and verification. The first replacement needed 86 keys and timed out at 45.010 s before OpenClaw saw the insert.

Proposed bounded targets, to be accepted or rejected by later disposable-fixture tests:

| Action | Proposed target |
| --- | --- |
| One `press_key` or `type_text` RPC | p95 at most 0.70 s on this host |
| `desktop__observe` | at most 3 s when no other action holds the lock |
| `replace_text` through verification | at most 12 s for any document within current `MAX_TEXT` |
| Adapter `Driver.rpc` deadline | 5 s per call |
| OpenClaw MCP timeout | remain 45000 ms |

The 12 s `replace_text` target leaves more than 30 s of margin under the current OpenClaw timeout. A candidate method that cannot meet that target on the later fixtures is rejected. The target is an acceptance criterion. It is not a measured result of the new methods.

`MAX_SELECT_KEYS` 400 is incompatible with the current per-key cost and the 45 s timeout. After a faster selection method is verified, the key bound should be revisited against the new cost, not left as a promise the current method cannot keep.

## Proposed correction, if later approved

Apply only after review. Do not apply now.

1. Keep `replace_text` as the only targeted TextEdit write. Do not add assignment-specific strings or actions.
2. Probe direct range selection through Cua on a disposable fixture. If unavailable, implement generic line/word selection with currently allowed `press_key` and `type_text`.
3. Make the adapter cancel-aware, lease-aware during the action, and deadline-bounded.
4. Return explicit mutation outcomes and operation ids.
5. Make retries observe first, and treat an already-applied expected document as success without rewriting.
6. Report content, edited indicators, and disk state separately.
7. Leave OpenClaw timeouts, model, prompts, allowlist, Cua version, and permissions unchanged unless a later review explicitly expands that scope.

Optional later prompt clarification, not applied now: a desktop timeout or cancel is not proof that the document is unchanged; observe before any retry.

## Deterministic disposable-fixture tests

These tests do not require an LLM. They are prepared here and have not been run. They must use disposable files, not `receiving-note.txt`. They must not issue a Molty assignment.

### Fake-driver tests

These can run without TextEdit:

1. Cancel before dispatch: send `tools/call`, then `notifications/cancelled` before the fake driver receives a mutation. Expect `not_started` or `cancelled`, and zero mutating driver calls.
2. Cancel during operation: fake driver blocks on the second `press_key`. Send cancel. Expect no further mutating calls, outcome `cancelled` or `unknown`, and a later observe requirement.
3. Lease expiration during operation: start a multi-key action, expire or delete `lease.json` after the first key. Expect no further mutating calls.
4. Lease revocation: replace the lease owner mid-action. Expect refusal of further mutation.
5. `Driver.rpc` deadline: fake driver never replies. Expect the adapter to stop within the RPC deadline and report `unknown`.
6. Duplicate retry after verified success: second identical `replace_text` after the document already matches the expected result. Expect no second write.
7. Retry after unknown: after a cancelled or timed-out write, a new write without observe is refused.

### Disposable TextEdit tests, after approval

Use a short fixture and a longer fixture whose unique match sits past character 84, so the current method would threaten the 45 s timeout.

1. Baseline current `replace_text` latency on both fixtures, recorded only as a before measurement.
2. Candidate selection method latency and exact document verification.
3. Cancellation during a long replacement: no keys after cancel, document reread, outcome not reported as unchanged unless the reread proves it.
4. Lease expiration during replacement: no further mutation after expiry.
5. Adapter-side timeout after dispatch: force a short adapter deadline without changing OpenClaw's 45000 ms. Expect `unknown` or `cancelled`, continued-mutation stop, and a later observe that shows the true document.
6. Duplicate retry of the same replacement after success and after timeout.
7. Save verification: visible text, each edited indicator, and on-disk bytes recorded separately. A disagreement must remain `unknown`.
8. Confirm `receiving-note.txt` is untouched.

A test that was not executed must not be reported as passed.

## What this proposal does not do

- It does not apply any adapter, prompt, policy, or manifest change.
- It does not increase `requestTimeoutMs` or any other timeout.
- It does not change the model, context size, or Tool Search.
- It does not expand the TextEdit/Calculator allowlist or enable `run_steps`, `hotkey`, `invoke_menu`, or `run_script`.
- It does not upgrade Cua Driver.
- It does not modify upstream OpenClaw.
- It does not issue another Molty assignment.
- It does not implement LocalPilot.

## Review questions

1. Approve a later disposable probe of direct Cua range selection, with line/word navigation as the in-allowlist fallback?
2. Approve adapter cancellation, in-action lease checks, and bounded `Driver.rpc`, without raising the OpenClaw 45000 ms timeout?
3. Approve explicit mutation outcomes, operation ids, and observe-before-retry?
4. Approve separate content, edited, and disk verification, including `saved: unknown` on disagreement?
5. Accept that OpenClaw `mutatingAction: false` cannot be corrected without an upstream change, and that the adapter result text must carry the true outcome?
6. Approve the later no-LLM fixture tests before any new Molty assignment?
