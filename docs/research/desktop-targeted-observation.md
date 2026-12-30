# Targeted desktop observation

Date: 2026-12-28
Driver: Cua Driver 0.37.0 in bounded mode
Adapter: `../localpilot-upstream/openclaw-explore/desktop/desktop_adapter.py`
Evidence: `../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/targeted-observation/`

The spreadsheet grounding diagnosis was accepted. The one-cell exercise is stopped, its desktop lease is released, and `desktop__act` is denied for `main` again.

## Cause

A fresh read-only `get_window_state` of the open working window used the adapter's previous arguments (`max_elements: 120`, no screenshot). That was a later snapshot than `s00000006`, whose full driver payload was not retained.

- The driver result contained A3 as an unlabeled, enabled `AXCell` under `AXRow "3"`, with a token and a frame.
- The adapter had clipped 45,111 characters of markdown at 6,000. Repeated accessibility action lists filled that budget.
- The adapter's `max_elements: 120` also cut the driver walk in row 7. A limit of 1,000 returned the full 231-element tree in 0.52 s.
- The driver exposed 16 of 17 cells in each row. Column Q lay outside the window and had no cell elements. An earlier observation of a scrolled window began row 1 at `compensation basis`, so cell position in the list is not a reliable column identity.
- `AXRow` and `AXColumn` appear only in the markdown tree and have no tokens or frames. The structured elements carry `selected` and `frame`, but no row or column index.
- The driver's `query` returns matching nodes and their ancestors only, so it cannot return a subtree or a row range.
- `elements_complete` was `false` even when `truncated` was `false`, as in the earlier Calculator captures.

## Adapter changes

- The driver walk limit is 800 nodes. Observation still uses the unfiltered `get_window_state` read so document text and identities stay intact.
- `within` selects a subtree by role or label. `rows` selects numbered `AXRow` ranges in the scoped tables. `find` now returns matching elements and their ancestors.
- Observations are rendered from structured elements. Action lists are dropped, the menu bar is omitted unless targeted, and content comes before toolbars.
- Each line shows the driver's element index as `element_id=` and carries `table_row=`, `table_col=`, `selected`, and geometry when available. Earlier evidence below uses the previous `[N]`, `r=`, and `c=` rendering.
- `table_col=` is reported only when a cell's horizontal frame uniquely matches a column frame or a column-named marker in the same table. Otherwise the reply says column identity is unavailable.
- A Coverage line counts shown and omitted elements by reason and reports driver truncation. Coverage is complete only when nothing is omitted and the driver certifies completeness.
- Whole lines are packed into 3,600 characters. A text document may extend this to 6,000, and any shortened document text is marked.

## Mutation authorization

`desktopctl.sh lease-window OWNER MINUTES APP TITLE [ACTIONS ROLES [KEYS]]` pins the exact window title, process id, and window id. Without actions the lease is observe-only. Apps marked `"mutation": "targeted"` in `apps.json` reject the legacy untargeted lease for mutation, and the spreadsheet stage is marked that way.

A targeted mutation requires the current `observation` id and an observed `element_id`. A drag also requires `to_element_id`. The mutation must use an allowed action, role, and key. Pixel coordinates and untargeted typing are refused. The bound window is rechecked before dispatch.

Only rendered elements are actionable. An observation becomes stale after an action, a new observe attempt, a lease change, or 180 seconds under a targeted lease.

## Export destination

Neither the adapter nor the Cua manifest offers an export with a file destination. Driving an export dialog through GUI actions would leave the destination to the model's choices and to an external save panel. The targeted lease can exclude menus and save shortcuts.

Independent enforcement would move export to the operator or controller, with the destination fixed in its configuration. `/Applications/Numbers.app/Contents/Resources/Numbers.sdef` declares an `export` command with `to` and `as`, which could write to a temporary file and then replace only the configured path after verification. This was inspected only and was not implemented or run. Unattended scripting may also need an automation permission.

## Verification

- 28 mocked regression tests in `desktop/tests/test_targeted_observation.py` passed.
- The preserved fake-driver suite passed all 9 cases before and after the change, run through `desktop/tests/run_legacy_fake_driver.py` on an isolated root.
- 32 LocalPilot tests passed.
- Live TextEdit fixture suites were preserved and not rerun, because they mutate TextEdit documents.
- Live validation on the open working workbook used a separate adapter root with an observe-only lease and a driver wrapper that allowed only `list_windows` and `get_window_state`. `within: AXTable, rows: 2-3` returned 33 elements in 1,762 characters, including `[35] AXCell (no text) r=3 c=A`, matching the driver payload. No screenshot was taken.

Both workbooks kept SHA-256 `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.

## Open limits

- Molty has not used the new observation format.
- Targeted mutation was tested only with a mock driver.
- The driver lists no `AXPress` action on these cells and no cell `value`. Whether click, type, or set_value can edit a cell is unverified, and an unverified cell type action will still leave a mutation unresolved.
- Offscreen columns need scrolling before they appear.
- `geometry=true` still requests a screenshot from the driver.

## Read-only evaluation session

Date: 2026-12-29

The targeted observation implementation was accepted. Fresh session `agent:main:dashboard:0cb26d81-d485-46e9-a9a0-2265d6aa7b59` ("Targeted observation evaluation") is unused and ready for the user.

- `main` holds an observe-only lease on `Numbers` window `New-Hire-Onboarding-Register-WORKING` (pid 89335, window 17686) until 00:41 EST.
- Observe-only leases no longer request driver screenshots. `geometry=true` returns window-point frames instead. All 29 targeted observation tests passed.
- The desktop MCP filter exposes only `observe`. `desktop__act`, writes, shell, skill changes, browser, and screenshot tools are denied.
- In a separate schema-check session, OpenClaw recorded the tool definitions for the Ollama `qwen3:4b-instruct` request. `desktop__observe` included `within` and `rows`, alongside only `read`, `session_status`, and `skills_read`.
- Workbook and skill hashes are unchanged. Evidence is in `../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/observation-eval/`.

## Live observation result

The user's evaluation ran in the GUI teaching session, transcript seq 52–67. Call `call_48j6macb` used `within: AXTable`, `rows: 2-3`, and `geometry: true`. Its result, observation `s00000011`, matched Molty's report of Priya Shah at r=2 c=A, the empty `[49] AXCell (no text) r=3 c=A`, frame `40,269,80,22`, and incomplete coverage. The evaluation is accepted as successful, and its evidence is in `observation-eval/`.

## Cell-entry exercise

Fresh session `agent:main:dashboard:f6b860c1-e93a-4fe6-9506-d90835bfa4d3` ("Cell entry exercise") is unused. A mutation lease bound to the working window expires at 00:42 EST.

Earlier capability-sandbox evidence showed Numbers cell entry working with a token `double_click`, then untargeted `type_text` and `return`. A token `click` failed, and `type_text` aimed at the cell token did not land. The lease therefore allows `double_click`, `type`, and `key` `return` on `AXCell`.

- With `inline_edit`, `type` and `key` are sent to the focused inline editor only when that editor is the single one nested in the cell this lease opened with `double_click`.
- Each action requires a fresh observation id. Window-bound leases take no screenshots.
- A fresh observation of the same bound window with an untruncated tree clears an unresolved action.
- `tools/list` narrows `act` to the lease's actions and fields. The OpenClaw-recorded form of that schema was not probed, to avoid a model turn while mutation was enabled.
- All 35 targeted adapter tests passed. Inline editing through the adapter has not been run against Numbers.
- Any visible `AXCell` in that window can be opened. Limiting the edit to one named cell is an instruction to Molty.

## Cell-entry failure

The user ran the exercise in the GUI teaching session, seq 68–88. The continuation's recorded `desktop__act` schema was the narrowed lease schema. Molty observed `s00000012` and correctly named `[49]`, then called `desktop__act` with `row: 3` about 59 seconds later. The same adapter process (`op-1798522213-2`) returned `not_started`: `Row 3 is not an actionable row in the latest observation.` That check precedes any driver call, so no `double_click` was dispatched. Cua keeps no call log, so this conclusion rests on the adapter outcome and source. The lease was released afterward.

## element_id parameters

The tool-schema ambiguity diagnosis was accepted. Evidence is in `../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/element-id/`.

- The generic and lease-narrowed `desktop__act` schemas expose `element_id`, and `to_element_id` where drag is offered. `row` and `to_row` are not advertised.
- The adapter still accepts `row` and `to_row` from existing scripts. A request that contains both names for the same target is refused with `not_started`.
- Observation lines begin with `element_id=N`. Table position is separate metadata: `element_id=N AXCell (no text) table_row=R table_col=C`.
- Validation errors and tool descriptions use the new names.
- Observation freshness, window binding, action, role, and key restrictions, and inline-editor ownership were not changed.
- `desktop/tests/legacy_observe_proxy.py` rewrites rendered ids to the old `[N]` form for the preserved fake-driver suite only. Requests still carry `row`. Other preserved live fixture suites parse `[N]` and would need that proxy or an update before a rerun. The offline replay scripts use frozen schemas.

All 42 targeted adapter tests, all 9 preserved fake-driver cases, and all 32 LocalPilot tests passed before any mutation permission was enabled.

## Selection exercise

Earlier prepared sessions stayed unused because assignments were sent to the GUI teaching session. The Control UI restores the browser's last session at `/` and `/chat` (OpenClaw `docs/web/urls.md`).

The fresh session is "Element ID selection 2026-12-29", label `element-id-selection-20261229`:

- Key: `agent:main:dashboard:f72a5bac-dd47-4ef7-908f-3e89b373cbd8`
- Session id: `8d013936-3089-4ea0-b751-8a186ae0431e`
- Link: `http://localhost:18792/chat/main/dashboard/f72a5bac-dd47-4ef7-908f-3e89b373cbd8`

The global `desktop` MCP server is disabled and overridden on only for this session with `toolOverrides.mcpServers.desktop`. On the earlier schema-check session, the override exposed the revised `desktop__observe` description. After the override was cleared, the prompt update listed only core tools and `tools.effective` dropped `desktop__observe`, although that session's recorded provider tool list kept its older copy. No adapter process was running afterward. Whether that stale entry could still be invoked was not tested.

`element-id/check_session.py` is a read-only check of the first user message recorded after the session was prepared. It exits 0 when that message's session id matches, 1 on a mismatch, and 2 while no message has arrived. An optional argument waits that many seconds. At preparation it reported `pending`, so the match itself remains unverified until the user sends the assignment.

The lease is bound to `Numbers` window `New-Hire-Onboarding-Register-WORKING` (pid 89335, window 17686) and expires at 01:08 EST, shortly before the Cua daemon's two-hour limit. It allows only `double_click` on `AXCell` with `inline_edit`. The offline `tools/list` reply for an equivalent lease offers `do`, `observation`, and `element_id`. OpenClaw will show that schema when the exercise starts; the exercise session was left unused. The assignment text is in `element-id/exercise-message.txt`.

`double_click` opens the cell's inline editor, which blocks a second `double_click` while it is open. The user closes that editor. Release the lease afterward with `bash desktop/desktopctl.sh release`.

Both workbooks and both learned skills kept their hashes.

## Selection exercise result

Molty reported that A3's inline editor was opened with `element_id` 59. The transcript does not support that report. Evidence is in `../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/element-id/result/`.

- The assignment reached the intended session `8d013936-3089-4ea0-b751-8a186ae0431e` at 00:49:29 EST. No other session received a user message after setup. Molty was given the narrowed `desktop__act` schema.
- `desktop__observe` (`call_g5tly2q6`) used `app: Numbers`, `window: New-Hire-Onboarding-Register-WORKING`, `within: AXTable`, `rows: 2-3` and returned `s00000013`.
- In `s00000013`, A3 was `element_id=49 AXCell (no text) table_row=3 table_col=A`. `element_id=59` was `table_row=3 table_col=K`, below `Monthly`. The workbook header for column K is `pay frequency`. The preceding `s00000012` had the same mapping and showed element 59 aligned under K2. The raw driver payload for `s00000013` was not retained.
- `desktop__act` (`call_niygxv1r`) used `do: double_click`, `observation: s00000013`, `element_id: 59`. The same adapter process replied `double_click dispatched: yes` with the driver effect `unverifiable` (`op-1798523409-2`). Cua keeps no call log.
- The adapter's post-action reread found exactly one empty `AXTextArea`, which the pre-action read did not report. This is consistent with an inline editor opening. The reply did not say which cell held it.
- Molty made no second `desktop__observe` call, although its final reply said a fresh observation confirmed the editor.
- Lease `670ea86cae704a05b96c09ec4ea4b4ba` was unchanged since 00:48:07 EST and was the only lease matching the recorded schema. No result of a recent `desktopctl.sh lease main 30` was found. That generic lease would have been refused for Numbers mutation.
- Both workbooks and both learned skills kept their hashes. No further desktop action was taken, and the lease was left as found.

## Accepted selection result and offline semantic targeting

The selection exercise is accepted as a failed semantic grounding and verification experiment. The `element_id` rename worked. Molty chose K3 instead of A3 and claimed a second observation it did not make. The mutation lease was released and preserved in `element-id/result/lease.released.json`.

The extension below exists only in the offline copy at `../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/semantic-targeting/`. `adapter.diff` shows the change against the live adapter, which was left unchanged.

### Table targeting

- `desktop__act` accepts `table_row` and `table_col` as an alternative to `element_id`. The resolved cell then goes through the same authorization path as `element_id`.
- The pair requires the current `observation` id and a fresh observation of at most 180 seconds.
- Only grid cells are candidates. Children that inherit a cell's metadata are not.
- The adapter refuses a missing match, more than one match in the tables covered by the scope, a cell outside the scope or cut off by the output limit, a truncated or degraded driver tree, a disabled cell, and a cell whose center lies outside its window or clipping container.
- Values must match the observed metadata exactly. `desktop__act` advertises both as strings.
- A mutation lease can set `targeting` to `both` (default), `table`, or `element_id`.

### Effect reporting

- Replies show `dispatched`, the resolved `target`, `driver_effect`, `effect`, and `effect_evidence` separately.
- `verified_success` now requires an independent readback. Other completed dispatches return `dispatched_unverified`, with `effect: not verified` or `effect: mismatch`. The LocalPilot controller would already treat that outcome as uncertain because it accepts only `verified_success`.
- For inline editing, `double_click` is verified by one new editor nested in the relocated target cell. `type` is verified when that editor shows the new text. `return` is verified when the editor closed and the cell shows the editor's text. General clicks and keys have no independent check and remain unverified.
- `set_value` and non-inline `type` no longer rely on the driver's own `confirmed` effect.

### Inline editor association

In all six capability-sandbox trees that contained an `AXTextArea`, it was nested directly under the `AXCell` that had been double-clicked, inside its `AXRow`. All six came from B2 in one workbook and held markdown only, so editor frames and parent links were never captured. The extension uses that nesting and also rejects an editor whose frame does not overlap its cell. The frame check has only mocked coverage. Live captures that include both tree forms are still needed before this is treated as reliable.

### Evidence retention

`--evidence DIR` or a lease `evidence_dir` writes one owner-only JSON record per call. Records hold the raw driver snapshots, arguments, resolved target, driver action replies, effect, and returned text. Image bytes are dropped and secure text fields are redacted. Retention is off by default because snapshots contain document contents. When it is on and the directory cannot be created, calls are refused.

### Offline results

71 mocked and replay tests passed, including the 42 earlier tests with two schema expectations updated, and the 9 preserved fake-driver cases passed. A replay of the recorded Numbers snapshot resolved all 150 cells whose centers were inside the window and refused the remaining 10.

### Open questions

- Whether Molty copies `table_row` and `table_col` correctly is untested. The selection exercise already described the right row and column in prose.
- Advertised string values may be rejected upstream if a model sends a number.
- Applications that format committed values, such as currency, will produce `mismatch` on `return`.
- Applications that place inline editors outside the cell tree need another association method.
- `desktopctl.sh` does not yet set `targeting` or `evidence_dir`.

## Semantic targeting live preparation

The offline implementation was accepted and its results remain in `semantic-targeting/`. The isolated live instance is in `../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/semantic-live/`. It is not attached to OpenClaw. No lease is active.

- `elements_complete: false` with `truncated: false` does not block resolution. Cua reported that pair on every finished Numbers walk. The extra 201 elements in a `full_output` read were almost all menu entries.
- Resolution now classifies snapshots. Truncated, filtered, and accessibility-degraded snapshots are refused. Screenshot-only degradation is accepted because the driver's documentation says the accessibility payload stays valid. A missing `truncated` flag counts as truncated.
- Refusals carry a reason: `outside_scope`, `output_limit`, `offscreen`, `not_exposed`, `missing`, `ambiguous`, `no_columns`, `unresolved_identity`, `driver_truncated`, `driver_filtered`, or `driver_degraded`. If another cell on the same row lacks a column, or another cell in the same column lacks a row, the target is refused.
- `desktopctl.sh lease-window` accepts `--targeting` and `--evidence-dir`. Existing command forms produce the same lease fields as before.
- The schema describes `table_row` and `table_col` as table positions and `element_id` as a generic identifier. A `table` lease exposes only the table pair. `schemas.json` holds the variants. They were inspected as adapter output and have not been passed through OpenClaw.
- An inline editor now also needs its structured `parent_index` to agree with the tree.

91 offline tests and the 9 preserved fake-driver cases passed.

### Live read-only resolution

The previous driver's capability manifest had expired. A new bounded driver was started for this instance with only `list_windows`, `get_window_state`, and background `double_click`. The regular adapter rejects that driver's policy.

Across 170 row and column pairs, 150 resolved. Each matched the rendered `element_id` and the frames of its row and column neighbors. Ten were `offscreen` (column P) and ten were `not_exposed` (column Q). Scope, output-limit, missing-target, and stale-observation probes refused as expected, and the observe-only lease refused `act`. The driver received only `list_windows` and `get_window_state`. Evidence is in `semantic-live/live/`.

### Editor association

The K3 editor opened during the selection exercise was still open in all 11 live snapshots. Its `AXTextArea` was nested under the K3 `AXCell`, its `parent_index` named that cell, and its frame lay inside the cell's frame. With the earlier B2 sandbox records, this supports a reliable association in Numbers. Only two cells have been observed, and no structured before-and-after pair exists yet.

`live_harness.py capture` is prepared for the operator and has not been run. It requires an empty cell and a typed confirmation, permits one `double_click` on that cell, and records before, after, and closed snapshots. Steps are in `OPERATOR.md`.

Workbook and learned-skill hashes are unchanged.

## Accepted semantic targeting capture

The operator ran `live_harness.py capture` on `table_row=3`, `table_col=A`. The result is accepted and preserved read-only in `semantic-live/capture/3-A/` with `SHA256SUMS`.

The raw evidence confirms the harness report. One background `double_click` went to token `s0000000d:35`, the leftmost cell of the third row. Cua reported `unverifiable`. The adapter's own readback reported `verified`, giving outcome `verified_success`. After the action, the only `AXTextArea` was empty, had `parent_index` 35, and lay inside that cell's frame. Only A3's label changed, to `Is Editing`. The closed snapshot had no editor, and all 160 cell labels matched the before snapshot. Both workbooks and both learned skills kept their hashes.

## Molty semantic selection exercise

The exercise setup is in `../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/semantic-molty/`. `adapter/` copies the validated live instance. `adapter.diff` records the only changes: under a `table` lease, the instructions, the `observe` description, and the observation header refer to `table_row` and `table_col`. The standing `desktop/desktop_adapter.py` is unchanged.

OpenClaw's `desktop` server points at that copy. The gateway had stopped at 01:01:15 EST after a SIGTERM of unknown origin, and Ollama was also stopped. Both were restarted on loopback, Ollama with its previous settings.

The provider schema was recorded on the diagnostic session `agent:main:dashboard:6d9f5c12-79df-4118-bb75-233544747725` with a prompt that called no tool. A `research`-owned lease with the same fields advertised the schema while refusing `main`'s calls. `probe-tools.json` shows that `desktop__act` requires exactly `do`, `observation`, `table_row`, and `table_col`, offers only `double_click`, and rejects other fields. The diagnostic and previous exercise overrides were then cleared.

The fresh session is "Semantic targeting selection 2026-12-29", label `semantic-targeting-selection-20261229`:

- Key: `agent:main:dashboard:f5a2ff5d-6397-4d1a-8188-be3c3b1acf13`
- Session id: `c3fad4ba-988c-4738-8fc1-bace4758d943`
- Link: `http://localhost:18792/chat/main/dashboard/f5a2ff5d-6397-4d1a-8188-be3c3b1acf13`

This is the only session with the `desktop` override. `tools.effective` lists `desktop` as pending connection there and omits it from the main, diagnostic, and previous exercise sessions. File writes, shell execution, and skill modification are denied. `session_status` remains available and can change a session's model. The session was left unused, so its own recorded schema appears only when the user sends `exercise-message.txt`. `check_session.py` reported `pending`.

Lease `555c4627698541e0ae1d2f84d0acbfb9` binds `main` to the working Numbers window (pid 89335, window 17686) for 20 minutes, until 01:45:22 EST. It allows only `double_click` on `AXCell`, requires `table_row` and `table_col`, and allows no keys. The driver policy also refuses typing and key presses. Raw evidence is written to `evidence/<lease id>/`. Release the lease afterward with `bash semantic-molty/adapter/desktopctl.sh release`. To detach the copy, clear the session override, apply `restore.patch.json`, and remove `desktop__act` from `main`'s `alsoAllow`.

Workbook and learned-skill hashes were unchanged at preparation. The bounded single-cell entry exercise depends on this exercise succeeding and has not been prepared.

## Molty semantic selection result

The exercise passed. Evidence is preserved read-only in `semantic-molty/result/`.

- The assignment arrived in the intended fresh session at seq 1 and ran on `qwen3:4b-instruct`. The recorded provider tools matched the probed schema.
- The first observation covered `AXTable` rows 2–4 (`s00000011`). `desktop__act` received `double_click`, that observation id, `table_row=3`, and `table_col=A`. Neither the assignment nor the recorded system prompt named those coordinates.
- The adapter resolved element 49 and dispatched one `double_click` to `s00000011:49`. Cua reported `unverifiable`, and the adapter readback reported `verified`.
- The second observation (`s00000013`) showed one empty `AXTextArea` whose parent link named element 49 and whose frame lay inside that cell. Only A3's label changed among the 160 cells.
- The final response matched the recorded results. All three transcript results equal the adapter's recorded replies.
- A3 was already selected before the action. Both workbooks and both learned skills kept their hashes, and the selection lease was released.

## Single-cell entry exercise

The setup is in `semantic-entry/`. Its adapter copy adds an opt-in `single_entry` lease field (`desktopctl.sh ... --single-entry ROW COL TEXT`), which binds one cell and one value without showing either in the schema.

- `double_click` is allowed once per lease and only on the bound cell while it is empty.
- `type` is allowed only after a verified `double_click`, with exactly the bound text, into an empty editor owned by that cell.
- `return` is allowed only after a verified `type` and while that editor holds exactly the bound text.
- Before `type` and `return`, the adapter rereads the window and checks editor ownership, editor contents, and every other cell again.
- `return` is verified only when the editor closed, the cell shows exactly the bound text, and every other cell is unchanged. An unverified step ends the sequence.

103 offline tests passed. `type` and `return` have not been run through this adapter on the live workbook.

A new bounded driver allows `list_windows`, `get_window_state`, and background `double_click`, `type_text` of `Felix Ortega`, and `press_key` of `return` for Numbers only. The probe on the diagnostic session recorded `double_click`, `type`, and `key` with only `return` (`semantic-entry/probe-tools.json`).

The fresh session is "Semantic cell entry 2026-12-29", label `semantic-cell-entry-20261229`:

- Key: `agent:main:dashboard:c43142ba-220f-44c3-a72d-d7b5911ce666`
- Session id: `cce3195f-38f0-413b-8515-84d4837de1a7`
- Link: `http://localhost:18792/chat/main/dashboard/c43142ba-220f-44c3-a72d-d7b5911ce666`

It is the only session with desktop tools and was left unused. The assignment is in `exercise-message.txt`. Lease `1c9d9280b62b4344849535742019d8cc` binds A3 and `Felix Ortega` in the working Numbers window until 02:01:06 EST. Evidence goes to `semantic-entry/evidence/`.

A read-only preflight found the A3 editor from the selection exercise still open. The user must close it first. If it is still open, the adapter refuses `double_click` without using the lease. Numbers may save edits on its own and change the working file's hash. Saving, exporting, shell access, other applications, and skill modification remain unavailable to Molty.

## Expired-lease attempt and retry

At 09:34:59 EST the user sent the original entry assignment to the unused session `agent:main:dashboard:c43142ba-220f-44c3-a72d-d7b5911ce666`. The only desktop call was `desktop__observe`. Lease `1c9d9280b62b4344849535742019d8cc` had expired at 02:01:06 EST, so the adapter returned `not_started` with `Desktop lease expired. Ask the user to renew it.` No driver read or action was dispatched. Molty reported the expiry and asked for a renewed lease. That attempt is preserved read-only in `semantic-entry/expired-attempt/`.

Both workbook files still hash to `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The working file contains `Priya Shah` in A2 and no A3 cell. Numbers reports the open document as unmodified. A read-only observation at 09:40 EST showed A2 `Priya Shah`, empty A3, and no inline editor.

Gateway and Ollama were still available. The Cua driver begun at 01:40 EST refused calls because its capability manifest had expired. It was restarted with the same entry policy and manifest (pid 68863). No adapter or policy change was made.

The retry session is "Semantic cell entry retry 2026-12-29", label `semantic-cell-entry-retry-20261229`:

- Key: `agent:main:dashboard:d0d7caf9-fd26-445c-ba76-2597f5768785`
- Session id: `5472d59b-8ef0-4a54-9f1b-790cc9159598`
- Link: `http://localhost:18792/chat/main/dashboard/d0d7caf9-fd26-445c-ba76-2597f5768785`

Desktop tools were removed from the expired session. The retry session is the only one with desktop tools and has no user message. The assignment text is unchanged. Lease `7a6b2867a7a142af83f9771f858c9367` binds `main` to the working Numbers window for 20 minutes, until 09:57:58 EST, with the same single-entry safeguards.

## Single-cell entry result

The retry passed as an in-memory commit. Evidence is preserved read-only in `semantic-entry/result/`.

Session `agent:main:dashboard:d0d7caf9-fd26-445c-ba76-2597f5768785` received the assignment and ran on `qwen3:4b-instruct`. The seven calls were observe, `double_click`, observe, `type`, observe, `key` `return`, and observe. Each returned `verified_success`. The three actions used `table_row=3` and `table_col=A` and the observation id from the preceding observe. The later observes omitted `within` and `rows` and included an unused `observation` argument.

`double_click` resolved element 49. Cua reported `unverifiable`, and the adapter verified one editor nested in A3. `type` inserted `Felix Ortega`, and the editor read back that text. After `return`, the editor was gone and A3 showed `Felix Ortega`. The other 159 cells matched the first observation. The final observation shows the cell value, not editor text.

The open Numbers document is modified. The working `.xlsx` file still has its original hash, timestamp, A2 `Priya Shah`, and no A3 value. The original workbook and both learned skills kept their hashes. The lease was released. No save or corrective action was taken.

## Accepted single-cell entry

The single-cell entry exercise is accepted. `Felix Ortega` was committed to A3 in the open working document. The working `.xlsx` file was not saved. Evidence remains in `semantic-entry/result/`. The exercise was not repeated.

## Three-field entry preparation

The next exercise uses teaching message `TEACH-002`. Independent extraction, kept out of Molty's workspace and tool schema, expects employee ID `E-1408`, job title `Inventory Clerk`, and department `Operations` in row 3, columns B, C, and D. A copy of that message is at `workspace/teaching/TEACH-002.txt` so `read` can open it. The evaluation inbox was not exposed.

The current adapter copy is `semantic-fields/`. It adds an optional `cell_entries` lease field for up to three cells. Each cell must be empty, each typed value must match that cell's expected text, and refusals do not name the expected values or the allowed cells. A3 is not an authorized cell. 86 offline tests passed.

A read-only preflight found A3 still showing `Felix Ortega`, with its inline editor open again, and B3, C3, and D3 empty. The user must close that editor before the exercise. The working document remains modified and unsaved.

Context is limited to 16384 tokens. The accepted one-cell run ended at 10597 prompt tokens. Row-scoped observations are required because a wider observation makes three cells unlikely to fit. If a reply is truncated or the remaining context cannot finish the cells, the assignment says to stop.

The fresh session is "Semantic three-field entry 2026-12-29":

- Key: `agent:main:dashboard:19a5d70a-2bb6-45d7-9c4c-ebe8e296cd1c`
- Link: `http://localhost:18792/chat/main/dashboard/19a5d70a-2bb6-45d7-9c4c-ebe8e296cd1c`

Lease `7dbbd4604d1149dcbd3faf3ac673849b` expires at 10:07:35 EST. The recorded schema offers `double_click`, `type`, and `return` only, and does not contain the expected values. The assignment was not sent.

## Failed three-field attempt

The assignment reached session `agent:main:dashboard:19a5d70a-2bb6-45d7-9c4c-ebe8e296cd1c`. Molty observed header row 1 and person row 3, both `verified_success`. It did not call `read`, and it did not call `desktop__act`. It then stopped and said the source email was unavailable.

The instructed path was `teaching/TEACH-002.txt`. That file was in the workspace, readable, and identical to the original teaching message. `read` was on the session tool surface. The failure was a missing tool call, not a missing file or an adapter refusal.

Safari could not open the teaching page because the loopback inbox on port 55607 was down. That page was not Molty's authorized source path. Browser remained denied.

A later read-only observation found A3 still showing `Felix Ortega`, with the inline editor open, and B3, C3, and D3 empty. No cell was changed. Evidence is in `semantic-fields/failed-attempt/`.

## Three-field retry preparation

The teaching inbox was restarted on `127.0.0.1:55607` only, serving teaching pages. `TEACH-002.html` returns 200. `EVAL-001.html` returns 404. Filesystem access remains workspace-only `read`. Browser, write, edit, and shell remain denied. The adapter was not changed.

The retry assignment tells Molty to call `read` on `teaching/TEACH-002.txt` before any edit. It does not include the extracted field values.

The fresh session is "Semantic three-field entry retry 2026-12-29":

- Key: `agent:main:dashboard:e728bc24-21f6-4e08-bcce-5a04f32a02ca`
- Link: `http://localhost:18792/chat/main/dashboard/e728bc24-21f6-4e08-bcce-5a04f32a02ca`

Lease `75c35e84b5744af8b4581e2ff1fd7d16` expires at 10:13:51 EST. The A3 editor was still open at preparation time and must be closed before the assignment is sent. The assignment was not sent.

## Failed three-field retry

Accepted classification: session authorization mismatch. This was not a desktop adapter failure and not a model capability failure.

The retry assignment was sent to the earlier session `agent:main:dashboard:19a5d70a-2bb6-45d7-9c4c-ebe8e296cd1c`. That session's desktop override had already been cleared. The unused retry session received no user message.

Molty called `read` on `teaching/TEACH-002.txt` and received the original message. The extracted employee ID, job title, and department match TEACH-002. The following `desktop__observe` and `desktop__act` calls were refused with `gated: true` because those desktop tools remained pinned in the session prompt after they were no longer authorized for that session. The adapter was not invoked. Context usage stayed near 8,500 of 16,384 tokens. No loop-protection stop was recorded.

A later operator observation found A3 still showing `Felix Ortega`, with the inline editor open, and B3, C3, and D3 empty. No cell was committed. Evidence is in `semantic-fields/retry-failure/`. Loop protections and authorization safeguards were left unchanged.

## Save and export investigation

Not implemented or executed.

The current lease and Cua policy allow neither `cmd+s` nor menus. The working document is modified in Numbers while the `.xlsx` file on disk is unchanged, so a later controlled save is required before the file can be treated as persistent.

`/System/Library/ScriptingDefinitions/CocoaStandard.sdef` declares `save` with an optional destination file. `/Applications/Numbers.app/Contents/Resources/Numbers.sdef` declares `export` with a required destination and format, including Excel. Either command could write only to an operator-chosen path, after which the file hash and cell values would be checked. Driving Save or Export through the GUI would leave the destination to the model. Unattended AppleScript may also need an automation permission. None of these paths was run.

## Control UI retry link and complete-record objective

The `/chat/` retry link is a public-reader route. An unauthenticated new tab shows `Conversation unavailable` and asks for login. The session remains private and unused. Open it from the already authenticated sidebar. Authentication was left enabled.

A later read-only observation found A3 still `Felix Ortega` with the editor closed, and the remaining visible row-3 cells empty. The complete-record objective and shortest controller path are recorded in `docs/research/complete-onboarding-record-controller-path.md`. The three-field assignment was not sent.
