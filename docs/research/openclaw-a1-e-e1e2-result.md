# OpenClaw A1-E E1/E2 result and E3 Peekaboo approval package

**Status:** E1 and E2 executed 2026-12-28 America/New_York. E3 prepared for human approval. Stopped for review.  
**Parent records:** `docs/research/openclaw-a1-e-computer-use-engine-comparison-proposal.md`, `docs/research/openclaw-a1-d-reliability-implementation-result.md`  
**Accepted baseline:** desktop adapter v0.3, hash `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-e-e1e2-20261228/`  
**Reused reliability evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-reliability-20261228/`  
**0.87.0 inspect directory:** `/Users/tom/localpilot-upstream/cua-driver-0.87.0-inspect/`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Model:** `ollama/qwen3:4b-instruct`, text only, 16384 context. Tool Search remains false.

This record covers the accepted A1-E proposal and the approved E1/E2 work package. It does not implement LocalPilot. Peekaboo was not installed. Cua 0.87.0 was not launched. OpenClaw.app was not launched. No desktop lease was issued. No Molty assignment was issued. Adapter v0.3 and the live Cua 0.37.0 baseline were preserved.

## Evidence labels

- **Runtime-verified:** observed on this Mac during E1, or reused from a named earlier runtime record.
- **Source-inspected:** read from the pinned 0.87.0 artifact, help text, tagged skill files, installed 0.37.0 schemas, or OpenClaw.app strings.
- **Documented:** stated in official Peekaboo, Cua, or Homebrew pages retrieved 2026-12-28.
- **Unverified:** not executed. E3 plans below are not results.

## 1. Preserved baseline

Runtime-verified at the end of this package, 2026-12-28 17:52 EST:

| Item | Hash or value |
| --- | --- |
| Live adapter v0.3 | `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395` |
| `policy.yaml` | `e65fd8ca911523b045e1f34fe6cddaf8852bbf200d581cb56099d944048f85e4` |
| `manifest.yaml` | `83bcf401f2043d55cd21825df839e55f7fae29111ac2623e6aed99ae0120f126` |
| `openclaw.json` | `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077` |
| receiving-note.txt | `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96` |
| Cua Driver | `0.37.0` |
| Bounded daemon | PID `386`, permission mode bounded, no lease |
| Capability manifest | `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0` |
| User policy | `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599` |
| A1-D `SHA256SUMS` | 58 OK |
| Peekaboo CLI / app | absent |
| Cua 0.87.0 process | none |

The capability manifest idle timeout of 30 minutes expired on daemon PID `90605` before the first E1 mutation. The same 0.37.0 binary, policy, and manifest were restarted with `desktop/desktopctl.sh`. The new PID is `386`. Policy and manifest hashes did not change. This restart restored the approved bounded daemon. It did not upgrade the driver.

At the start of E1 the operator desktop was on Space 26. TextEdit `receiving-note.txt` and Calculator were on Space 1. After `open -a TextEdit` for the current-Space B3 retry, the current Space became 1 and the frontmost app became TextEdit. Disposable E1 documents were closed. `receiving-note.txt` remained the only open TextEdit document and its hash was unchanged. Calculator was restored to display `0`. Frontmost app at the end of the package was TextEdit.

## 2. E1 — Cua 0.37.0 engine benchmarks

E1 used direct `cua-driver call` against the live bounded 0.37.0 daemon. No model, no adapter mutation, no lease, and no Molty assignment. Every multi-call run passed an explicit `session` label, because an unnamed CLI call ends its session with that call. Disposable fixtures only. TextEdit navigation was not optimized.

Success was an independent postcondition: Calculator AX display, TextEdit document text, disk bytes, and recorded frontmost app. A driver `ok` or `effect: unverifiable` was not treated as success.

### 2.1 Reused harness evidence

These earlier adapter v0.3 results still satisfy the named B2, B3, and B9 harness requirements. They were not rerun.

| Requirement | Evidence | Result |
| --- | --- | --- |
| B2 unique replace | `validation/fixture-short_replace.json` | `TOKEN-HOLD` became `TOKEN-NEW` in 5.839 s |
| B2 repeated token refused | `validation/fixture-repeated_match_refuse.json` | two `TOKEN` matches, no write |
| B2 selection marked | `validation/followup-selection_before_insert.json` | operator marker confirmed `TOKEN-HOLD` selection |
| B3 `cmd+s` disk oracle | `validation/fixture-save_evidence.json` | disk became `TOKEN-SAVED`; adapter still reported save unknown |
| B9 cancel during write | `validation/followup-cancel_during_wrap.json` | outcome `cancelled`, document unchanged, retry refused until observe, 0.644 s |
| B9 identical retry | `validation/followup-duplicate_retry_mid.json` | no second write, 0.036 s |
| Isolated RPC latency | `validation/latency-rpc.json` | `press_key` n=20 median 0.546 s p95 0.587 s; `type_text` n=5 median 0.653 s p95 0.691 s |

Those records are harness results. They do not replace the engine-level measurements below.

### 2.2 Fresh engine results

| Task | Engine result | Actions | RPC | Wall sum | Focus |
| --- | --- | --- | --- | --- | --- |
| B1 Calculator `6*7` | Pass. Display texts `6×7` and `42`. Follow-up B1 ran while Calculator `on_current_space` was false. Frontmost stayed Cursor for every B1 click | 5 | 17 | 12.211 s | none recorded |
| B2 engine selection | `get_window_state` exposed no selected-range field before or after `cmd+a` | observe only | included in B2 runs | — | — |
| B2 off-Space replace | Fail. `cmd+a` reported pressed; `type_text` inserted at the start. Visible text became `TOKEN-NEW` plus the original document | 2 | 13 | 6.238 s | none |
| B2 current-Space whole-document replace | Pass for whole-document replace. After `cmd+a`, observe still showed the original text and no selected range; `type_text` then produced the expected replacement. `cmd+a` 0.783 s, `type_text` 0.611 s | 2 | 5 | 2.131 s RPC sum | `cmd+a` reported a new TextEdit window observation |
| B3 off-Space `cmd+s` | Type confirmed. Save key reported pressed. Disk unchanged. Modified remained true | 2 | 6 | 4.209 s | none |
| B3 current-Space `cmd+s` | Disk contained `TOKEN-SAVED`. Modified became false. `type_text` 1.194 s, `cmd+s` 0.534 s. Observe before type already showed a leading `d` (`dSAVE NOTE...`); that character appeared after `open -a TextEdit` and before the Cua type | 2 | 4 | 2.023 s RPC sum | `open -a TextEdit` changed frontmost from Google Chrome to TextEdit and current Space from 26 to 1 |
| B4 pid targeting | Pass for app isolation. TextEdit received `B4-TYPED`. Calculator stayed `6×7` until a later Calculator click. `cmd+tab` was not used | 2 | 9 | 5.244 s | driver reported that the TextEdit type caused a different app to become frontmost |
| B9 engine duplicate click | Duplicate `1` clicks produced displays `1` then `11`. The raw engine applied the click twice | included | 12 | 6.651 s | none |
| B9 policy refusals | `hotkey`, `run_steps`, and `verify_state` denied by YAML policy. Foreground click denied by delivery-mode constraint | 4 refused calls | included | — | none |
| B9 engine cancel | `cua-driver call --help` has no cancel flag. Harness cancel remains the demonstrated cancel path | — | — | — | — |

B1 click latency in the follow-up was about 1.38–1.40 s per Calculator button. Observe calls were about 0.39–0.45 s. The first B1 run computed the same `6`, `6×`, `6×7` sequence and clicked Equals, but the display parser kept the first static text `6×7`. A later Calculator observe in B4 showed both `6×7` and `42`. The follow-up B1 used the numeric result text and recorded `42`.

B2 current-Space replace used whole-document `cmd+a` plus `type_text`. That is an engine path, not further TextEdit navigation work. The full B2 oracle still requires unique-match refusal and a readable or operator-marked selection. Those remain harness results. The raw engine still cannot read a selected range.

B3 current-Space save proves the shortcut can persist bytes when the fixture is on the current Space. The leading `d` was already present in the Accessibility observe before `type_text`. It is recorded as an activation artifact of `open -a TextEdit`, not as a Cua insert. Off-Space `cmd+s` did not persist.

B4 met the application-target oracle: input landed in the requested approved app and did not change the other app. The background-trial frontmost condition failed on the first B4 type, because the driver itself reported a frontmost change.

Raw Cua 0.37.0 does not prevent a duplicate Calculator click. Adapter v0.3 does prevent an identical retry after verified success. Engine cancellation is not exposed on the one-shot CLI. Cancellation remains a harness duty.

### 2.3 E1 limitations

- First-run B2/B3 fixtures were observed before Accessibility settled, and some keyboard actions ran while the fixture was off the current Space.
- Opening a fixture with `open -a TextEdit` changed Space and frontmost app. Later E3 trials should keep fixtures on the current Space without using that activation path unless the operator intends it.
- Calculator AX clicks succeeded while Calculator was off the current Space. TextEdit background keyboard save did not.
- `get_window_state` with `include_screenshot: false` returned a text tree and no image.
- No model-in-the-loop trial was run.

Evidence files: `e1/b1-followup.json`, `e1/b2-followup.json`, `e1/b2-current-space.json`, `e1/b3-followup.json`, `e1/b3-current-space.json`, `e1/b4.json`, `e1/b9.json`, `e1/summary.json`, `e1/followup-summary.json`.

## 3. E2 — pinned Cua 0.87.0 read-only inspection

0.87.0 was acquired into `/Users/tom/localpilot-upstream/cua-driver-0.87.0-inspect/`. The live `/Applications/CuaDriver.app` and the running 0.37.0 daemon were left in place. The 0.87.0 binary was used only for `--version`, bundle identity, codesign, and `--help`. `serve`, `mcp`, `list-tools`, `describe`, `call`, and `permissions` were not run against 0.87.0, because those commands can start a daemon or a permission host.

### 3.1 Provenance and integrity

| Item | Value |
| --- | --- |
| Release | `cua-driver-rs-v0.87.0`, commit `58fd2cf726de3cfae1cba29e0498a2fd97b2bdd1`, published 2026-12-27 |
| Tarball | `cua-driver-rs-0.87.0-darwin-universal.tar.gz` |
| Tarball SHA-256 | `ab9ba93f21673532bdcd206fffc2626d48056e2499ef7c3c8ec3508e7272a300` |
| `SHA256SUMS` file SHA-256 | `72121124bcdca28b2537740281cccebf75f240b16ecfd22809deec8338b85103` |
| Release-manifest SHA-256 | `f6ed1cbc28d1836b7bad54e97ef58e0e6ecffa444d5a13919b6576c513814424` |
| Extracted CLI SHA-256 | `05a72258b0dd58bcc2fca04f02f3e2506b3b87443b86494f0a6e256e3860b9f9` |
| Extracted app binary SHA-256 | `65dad5b7d1102c7543a2711de4b3b1e6b0fd5d695693da410347efde50c4ddfb` |
| Signature | Developer ID Application: Cua AI, Inc. (`YCK386LBJ7`), notarization stapled, `codesign --verify` OK |
| Binary `--version` | `cua-driver 0.87.0` |
| GitHub attestation API | HTTP 404. Attestation remains unverified |
| cosign | not installed. Sigstore bundles were downloaded and not independently verified |

Integrity rests on the matching `SHA256SUMS` entry, the matching tarball hash, and Apple codesign/notarization. The 404 attestation is recorded as unverified, not as an integrity failure.

### 3.2 Schemas, batching, cancellation, security, compact interfaces

Source-inspected from the 0.87.0 binary help, strings, and the tagged `SKILL.md` / `WORKFLOW.md` at commit `58fd2cf726de3cfae1cba29e0498a2fd97b2bdd1`. Runtime MCP of 0.87.0 was not executed.

**Compact / packed interface.** Default MCP is documented and described by this binary as packed tools `apps`, `computer`, and, when allowed, `browser`. `computer` returns a screenshot, numbered controls, and a single-use `view`, then accepts up to 12 actions. `cua-driver mcp --pid PID` serves only `computer`, locked to that process.

**Full registry.** This 0.87.0 binary help states: `--legacy-mcp`, `--socket`, `--text-only`, and embedded hosts serve the full registry. Tagged `SKILL.md` says the same. Later live cua.ai pages are not the source of truth for this pinned artifact. `--text-only` is documented as never sending image content. Binary strings also say `--text-only` cannot be combined with `CUA_DRIVER_MCP_ENVELOPES=1`, and that live mode makes `--text-only` unavailable because live mode returns window images.

**Legacy tools.** Binary strings contain `run_steps` and `hotkey`. `verify_state` count was 0. `select_text` count was 0. `AXSelectedText` and `AXSelectedTextRange` are present. Tagged 0.87.0 `WORKFLOW.md` describes `run_steps` as exact-action only: tools `click`, `hover`, `set_value`, `type_text`, `press_key`, `scroll`, `drag`; no role/name lookup; no wait/expect. Installed 0.37.0 `run_steps` still describes role/name targeting and wait/expect. 0.87.0 `type_text` remains an insert into the existing selection.

**Cancellation.** Binary strings include `request_cancelled`, `action_interrupted`, and `input_interrupted`. Tagged workflow text says never to replay canceled, partial, or unknown actions automatically. 0.87.0 MCP cancellation was not runtime-verified.

**Security boundaries.** Help still documents `standard`, `bounded`, and `unrestricted` permission modes, a narrow-only capability manifest, and `--approve-capability-manifest`. Strings include `user_busy` and `security_prompt_protected`. Foreground flags exist: `--allow-foreground` and `--foreground`. Default delivery remains background. `--direct` attributes TCC to the invoking host and is mutually exclusive with `--socket`.

**Implication for this 4B text-only host.** Packed MCP still returns a screenshot from `computer`. The documented text-only path expands to the full registry. A compact text-only 0.87.0 surface suitable for the current 16k adapter budget is not demonstrated. Adapter v0.3 remains necessary until a later approved runtime trial.

## 4. E3 — Peekaboo 4.11.1 approval package

E3 is not approved by this report. Nothing in this section was installed or executed on this Mac. Host macOS is 26.5.1, which meets the documented Peekaboo 15.0+ requirement.

### 4.1 Exact installation method

Use the signed 4.11.1 CLI only. Do not use Homebrew core `brew install peekaboo`. Official docs state that the core formula is source-built and lacks release signing. Do not install Peekaboo.app unless a later approval asks for the Bridge host. Do not launch OpenClaw.app. Do not attach Peekaboo to Molty.

Pinned identity:

| Item | Value |
| --- | --- |
| Version | 4.11.1 |
| Tag | `v4.11.1` |
| Commit | `587d099aebfad9b5b8764858f3b301d0fe800632` |
| Team | `FWJYW4S8P8`, Developer ID Application: OpenClaw Foundation |
| Published | 2026-12-23 |
| arm64 tarball | `peekaboo-macos-arm64.tar.gz` |
| arm64 SHA-256 | `9f85be8ec2129f6c9bb7d1f2cd54f3023c4b7489731ea0051bd3976263ff7fe4` |
| License | MIT |

Recommended isolated research install, after explicit E3 approval:

1. Create `/Users/tom/localpilot-upstream/peekaboo-4.11.1-inspect/`.
2. Download `https://github.com/openclaw/Peekaboo/releases/download/v4.11.1/peekaboo-macos-arm64.tar.gz`, `checksums.txt`, and `SIGNING-MANIFEST.json`.
3. Confirm the tarball SHA-256 equals `9f85be8ec2129f6c9bb7d1f2cd54f3023c4b7489731ea0051bd3976263ff7fe4`.
4. Extract into that research directory. Do not copy the binary into `/Applications`. Do not add it to a login `PATH` until codesign passes.
5. Official alternate, still requiring approval: `brew install openclaw/tap/peekaboo`. The current tap formula pins the same 4.11.1 arm64 URL and hash.

Do not use `npx -y @steipete/peekaboo mcp` for this isolated trial. That path is an MCP client convenience, not a pinned research install.

### 4.2 Signed binary and permission-owner verification

After install, and before any permission grant:

```bash
BIN=.../peekaboo   # the extracted 4.11.1 binary, not a shell alias
"$BIN" --version
codesign -dv --verbose=4 "$BIN"
codesign --verify --strict --verbose=2 "$BIN"
spctl --assess --type execute --verbose=4 "$BIN"
shasum -a 256 "$BIN"
```

Accept only:

- version `4.11.1`
- authority `Developer ID Application: OpenClaw Foundation (FWJYW4S8P8)`
- `codesign --verify` success
- Gatekeeper/notarization acceptance if `spctl` reports it

Then identify the permission owner from the process that will actually send input:

```bash
"$BIN" permissions status --all-sources
```

Grant Screen Recording, Accessibility, and, if background keyboard trials are approved, Event Synthesizing to that reported owner. Official docs say Bridge grants belong to the host process, not necessarily the CLI. For this isolated trial the intended owner is the signed Peekaboo CLI process, or the Peekaboo Bridge host only if a later approval starts one. Do not grant new permissions to Terminal merely because the shell launched the CLI, unless `permissions status` names that terminal as the owner. Do not grant Peekaboo permissions to `CuaDriver.app`, OpenClaw.app, or Molty.

OpenClaw.app contains Peekaboo strings including `textSelection` and `select-text`. The app must stay unlaunched. Its embedded host is not the E3 permission owner.

### 4.3 Required macOS permissions

Documented Peekaboo requirements:

| Permission | Need |
| --- | --- |
| Screen Recording | required |
| Accessibility | required |
| Event Synthesizing | required for background keyboard, some scrolls, background drag, and foreground synthetic pointer input. Background AX clicks do not need it |
| Apple Events Automation | not required |
| Clipboard | separate caller-local policy; not required for the first E3 trials |

Current host grants belong to `CuaDriver.app`. E3 cannot reuse those grants. The human operator must grant any new Peekaboo permission. This package does not grant them.

On this macOS 26.5.1 host, Accessibility remains under System Settings → Privacy & Security. Official Peekaboo docs also mention a macOS 27 Device Control path; that path is not the current host.

### 4.4 Narrow isolated testing configuration

E3, if approved, must stay exclusive and sequential:

- Stop the Cua 0.37.0 mutation path before any Peekaboo action. Do not run Cua and Peekaboo in the same action session.
- Do not issue a desktop lease. Do not start adapter `desktop__act`. Do not assign Molty.
- Do not launch OpenClaw.app or Peekaboo Bridge against OpenClaw.app.
- Use disposable TextEdit and Calculator fixtures only. Do not use `receiving-note.txt`.
- Keep fixtures on the current Space before the first action. Record current Space, frontmost app, and fixture window IDs.
- Prefer CLI or direct `peekaboo mcp` with no `--allow-foreground`. Background delivery first.
- Filter tools before any model is involved. Suggested allow set for the first trial: `permissions`, `app` list-only if needed, `window` list, `inspect_ui`, `select_text`, `click`, `type`, `press`. Suggested disable set: `agent`, `see` for the text-only inspect trial, `image`, `capture`, `browser`, `clipboard`, `menu`, `space`, `dock`, `dialog`, `daemon` mutation beyond the isolated process.
- Environment filters documented by Peekaboo: `PEEKABOO_ALLOW_TOOLS` and `PEEKABOO_DISABLE_TOOLS`. Exact accepted names must be confirmed from `peekaboo mcp --help` after install. That confirmation is unverified now.
- Do not change the model, memory, skills, WhatsApp, adapter v0.3, or the 0.37.0 policy/manifest.

### 4.5 Independent application-scope enforcement

Peekaboo documents tool filters and no Cua-style application allowlist. E3 therefore needs a harness outside Peekaboo:

1. Resolve the target PID and window ID before each mutation.
2. Allow only `com.apple.TextEdit` and `com.apple.calculator`.
3. Refuse desktop-scope, frontmost-scope, and title-only targeting.
4. Refuse launch, quit, Spaces, clipboard, and menu commands.
5. Treat a Peekaboo success receipt as insufficient. Re-read the independent oracle.

This wrapper is not implemented. It must exist before any E3 mutation trial.

### 4.6 Direct `select_text` benchmark

Documented, not demonstrated:

- `peekaboo select-text` / MCP `select_text` writes only `AXSelectedTextRange`.
- It does not focus, type, or use the clipboard.
- Missing or ambiguous literal matches refuse.
- Success requires the requested range and unchanged text.
- Unconfirmed writes are retry-unsafe.
- There is no keyboard fallback.

Isolated plan, after approval:

1. Open disposable `e3-select-unique.txt` containing one `TOKEN-HOLD`.
2. Observe with `inspect_ui` and a fresh exact-window snapshot.
3. Select `TOKEN-HOLD`.
4. Read back selection through `inspect_ui` / JSON `selected_text_range` if present, or an operator marker.
5. Confirm document text is unchanged.
6. Repeat on `e3-select-repeat.txt` containing two `TOKEN` matches. The call must refuse and leave the document unchanged.
7. Do not type after selection in this first selection trial.

Pass: unique selection confirmed, repeated token refused, text unchanged.

### 4.7 Text-only `inspect_ui` benchmark

Documented, not demonstrated:

- `inspect_ui` reads Accessibility without a screenshot.
- MCP `see` always returns an inline image. Text-only E3 observation must use `inspect_ui`, not `see`.
- `inspect_ui` requires an application/PID owner hint.
- Fresh complete exact-window observations can include `selected_text_range` for the uniquely focused field.

Isolated plan:

1. Observe Calculator and a disposable TextEdit window with `inspect_ui` only.
2. Record whether any image was returned.
3. Record element IDs, roles, labels, values, and selection fields.
4. Confirm Calculator display `0` and the TextEdit fixture text from the AX result, then independently from the app/oracle.
5. Do not call `see` in this text-only trial.

Pass: usable text observation, no image required, independent oracle matches.

### 4.8 Calculator, keyboard, and background-input benchmarks

Reuse the A1-E oracles. No model.

| ID | Plan | Pass |
| --- | --- | --- |
| B1 | Calculator already running, display `0`. Background click `6`, multiply, `7`, equals | display `42`. Record frontmost before and after |
| B2 | After a demonstrated unique `select_text`, replace `TOKEN-HOLD` with `TOKEN-NEW`. Separate repeated-token document must refuse | exact expected document; repeated token refused |
| B3 | Known edit, then background `cmd+s`. Operator or harness disk read | shortcut effect observed; save not inferred from a title change |
| B4 | Type into TextEdit, confirm Calculator unchanged, then click Calculator, confirm TextEdit unchanged | requested approved app is the only mutated target. Do not use `cmd+tab` |
| Keyboard | Background `press` of a named chord on the fixture | effect observed independently |
| Background input | All of the above with default background delivery | no unauthorized foreground escalation |

Keep the fixture on the current Space. E1 showed that current-Space and off-Space keyboard results can differ.

### 4.9 Cancellation and retry safety

Documented Peekaboo, not demonstrated here:

- MCP HTTP timeout at 120 s requests cancellation. Desktop state must be checked before retry.
- `select_text` unconfirmed writes are indeterminate and retry-unsafe.
- `type` in 4.11.1 confirms insertion so agents do not type twice.
- Duplicate or unverified clicks must be observed before any repeat.

E3 cancel plan, after approval:

1. Start a disposable type or select action.
2. Cancel the Peekaboo process or MCP call with SIGINT, using the method confirmed from the installed CLI help.
3. Independently read the fixture.
4. Retry only after observe. An identical retry after verified success must not write again.

Do not use Molty cancel. Do not mix Cua cancel with Peekaboo cancel in one session.

### 4.10 Complete rollback procedure

If E3 is approved and later must be undone:

1. Stop any Peekaboo MCP, daemon, or Bridge process started for the trial. Do not stop unrelated user apps.
2. Remove the isolated extract directory `/Users/tom/localpilot-upstream/peekaboo-4.11.1-inspect/`.
3. If the Homebrew tap formula was used instead, `brew uninstall peekaboo` from `openclaw/tap` only.
4. Confirm `command -v peekaboo` is empty and `/Applications/Peekaboo.app` is absent.
5. In System Settings, remove Screen Recording, Accessibility, and Event Synthesizing grants that were added for the Peekaboo owner. Leave existing CuaDriver grants unchanged unless the operator separately decides otherwise.
6. Close disposable E3 TextEdit documents without saving. Leave `receiving-note.txt` untouched.
7. Restart the bounded Cua 0.37.0 daemon with `desktop/desktopctl.sh start` if it was stopped. Confirm version `0.37.0`, policy hash `35c45de0...`, manifest hash `233d032c...`, and adapter hash `09909d66...`.
8. Confirm no lease, no Molty assignment, and unchanged model, memory, skills, and WhatsApp config.

## 5. Exact human operator steps to begin Peekaboo testing

These steps start only after a new explicit E3 approval. They are not authorized by the current E1/E2 approval.

1. Read this report and reply with an explicit E3 approval that names Peekaboo 4.11.1, the isolated install method, and which new macOS permissions may be granted.
2. Confirm the preserved baseline: adapter v0.3 hash `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`, Cua `0.37.0`, no lease, Peekaboo absent, `receiving-note.txt` hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`.
3. Place TextEdit `receiving-note.txt` and Calculator on the Space you will watch. Leave `receiving-note.txt` unmodified.
4. Stop the live Cua action path: `bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh stop`. Confirm no desktop lease.
5. Download and verify the pinned arm64 tarball into `/Users/tom/localpilot-upstream/peekaboo-4.11.1-inspect/` as in section 4.1. Do not use Homebrew core.
6. Run the codesign and `permissions status --all-sources` checks in section 4.2. Record the permission owner Peekaboo reports.
7. Grant only the approved permissions to that owner: Screen Recording and Accessibility; Event Synthesizing only if background keyboard trials are included. Do not grant these to OpenClaw.app, CuaDriver, or Molty.
8. Re-run `permissions status` and keep the output. Do not start Peekaboo Bridge against OpenClaw.app.
9. Create the independent TextEdit/Calculator allowlist wrapper before any mutation. Filter Peekaboo tools to the E3 allow set.
10. Run the no-model trials in this order: text-only `inspect_ui`, unique and repeated `select_text`, B1 Calculator, B3 keyboard save, background input, B4 app targeting, then cancel and duplicate retry.
11. Keep Cua stopped for the whole Peekaboo action session. Do not connect Peekaboo to Molty.
12. After the trials, either leave Peekaboo installed for review or execute the rollback in section 4.10, then restore the bounded Cua 0.37.0 daemon.

## 6. What this package did not do

- Install Peekaboo or Cua 0.87.0 into the live application path.
- Launch the 0.87.0 daemon, OpenClaw.app, or Peekaboo.
- Grant new macOS permissions.
- Issue a desktop lease or a Molty assignment.
- Change models, memory, skills, WhatsApp, adapter v0.3, or the 0.37.0 allowlists.
- Run B5–B8.
- Optimize TextEdit navigation.
- Implement LocalPilot.

## 7. Decision needed

E1 and E2 are complete as a research package. E3 remains unapproved. The next human decision is whether to approve isolated Peekaboo 4.11.1 installation, the named permission owner, and the new macOS grants required to begin section 5.

## Sources

- [Cua Driver 0.87.0 release](https://github.com/trycua/cua/releases/tag/cua-driver-rs-v0.87.0)
- [Tagged cua-driver SKILL.md](https://raw.githubusercontent.com/trycua/cua/cua-driver-rs-v0.87.0/libs/cua-driver/rust/Skills/cua-driver/SKILL.md)
- [Tagged cua-driver WORKFLOW.md](https://raw.githubusercontent.com/trycua/cua/cua-driver-rs-v0.87.0/libs/cua-driver/rust/Skills/cua-driver/WORKFLOW.md)
- [Peekaboo install](https://peekaboo.sh/install.html)
- [Peekaboo permissions](https://peekaboo.sh/permissions.html)
- [Peekaboo platform support](https://peekaboo.sh/platform-support.html)
- [Peekaboo MCP](https://peekaboo.sh/MCP.html)
- [Peekaboo select-text](https://peekaboo.sh/commands/select-text.html)
- [Peekaboo 4.11.1](https://github.com/openclaw/Peekaboo/releases/tag/v4.11.1)
- [openclaw/homebrew-tap peekaboo formula](https://raw.githubusercontent.com/openclaw/homebrew-tap/main/Formula/peekaboo.rb)
