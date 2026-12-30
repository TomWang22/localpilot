# OpenClaw A1-R correction proposal

**Status:** Proposed 2026-12-28 America/New_York for review. Not applied.  
**Parent record:** `docs/research/openclaw-a1-r-result.md`  
**Scope:** Reconcile the Molty prompt with the already authorized desktop profile, and distinguish whole-field replacement from targeted text editing.  
**Unchanged boundaries:** TextEdit and Calculator only. No new apps, no shell, no browser, no email, no personal documents, no Cua upgrade, no model change.

A1-R failed because `set_value` on the TextEdit text area replaced the whole document with `ACCEPTED`. The compiled prompt also still forbade desktop use even though the desktop tools were authorized and used.

## Issue 1. Contradictory desktop prohibition

Runtime-verified: the A1-R system prompt injected this `AGENTS.md` limit:

```text
Workspace files only. No shell, desktop, browser, email send, or unsolicited messages.
```

The same prompt exposed `desktop__observe` and `desktop__act`, and the assignment required those tools. A1 followed the prohibition and never called a desktop tool. A1-R followed the assignment and did call desktop tools. The prohibition is therefore still active text, and it is not a reliable control.

### Minimal prompt correction

Change only the Limits line in the explore workspace `AGENTS.md`, and only for the authorized desktop profile:

```text
- Use desktop__observe and desktop__act only for apps named in the current assignment. Keep the approved-app allowlist. No shell, browser, email send, or unsolicited messages.
- Workspace file tools stay limited to the paths and tools the assignment names.
```

Keep these existing limits:

- No shell.
- No browser.
- No email send.
- No unsolicited messages.
- Keep existing files unless the user asked to change them.

Do not add a general desktop permission. Do not mention apps outside the current allowlist. Do not treat the assignment as authority to edit any other document.

This proposal does not apply the `AGENTS.md` edit. Applying it requires separate approval.

## Issue 2. Adapter text-editing semantics

Source-inspected adapter behavior:

- `desktop__observe` returns accessibility rows. `[N]` is an element index in the latest snapshot.
- `find` passes Cua `query`. A matching substring inside the TextEdit text area can return only that substring, as A1-R's first observation did with `Status: HOLD`.
- `set_value` requires a row and writes that element's value.
- `type` maps to Cua `type_text`.
- `key` maps to Cua `press_key`.
- After an action, the adapter rereads the window and reports tree lines that were absent before the action. It does not require the document text to equal an expected result.
- A later observation with no actionable rows makes the previous row numbers unusable. A1-R then received `Row N is not an actionable row`.

Source-inspected Cua Driver 0.37.0 behavior:

- `set_value` writes `AXValue` on a native text field. That replaces the whole element value.
- `type_text` inserts through `AXSelectedText` into the targeted element or the focused element. It inserts at the current selection. It does not by itself replace one named line.
- `press_key` and hotkeys can move the caret or change the selection, if delivery succeeds.

The TextEdit document is one `AXTextArea`. Document lines are text inside that element. They are not separate rows. A1-R's row 1 was the whole text area. Row 3 was the zoom button.

The adapter descriptions do not state these distinctions. The model-visible `desktop__act` text says only that `type` and `set_value` use `text`.

### Can Cua Driver edit one TextEdit line?

Cua Driver already has the primitives needed for a targeted edit: select or place the caret, then insert or replace the selected text. `set_value` is the wrong primitive for changing one line of a multi-line text area, because it writes the whole value.

Reliable targeted editing of TextEdit with those primitives is unverified. This investigation did not run a selection-and-insert trial, and it did not run another Molty assignment. The adapter does not currently present a targeted-edit action, a selection action, or a post-edit document check. The current surface is not clear enough for this assignment.

## Minimal adapter correction

Do not add apps, coordinates-only editing, or a new driver. Change only the compact adapter contract.

1. **Describe the two write modes separately.**
   - `set_value` replaces the entire value of the target row.
   - On a TextEdit document, the text-area row is the whole document.
   - `type` inserts at the current selection and does not replace unselected text.
   - Row numbers are accessibility elements from the latest observation. They are not document line numbers.

2. **Refuse unsafe whole-document replacement.**
   - If the target is an `AXTextArea` and the current value contains more than the replacement text, refuse `set_value`.
   - Return the current document text and say that `set_value` would replace the whole document.
   - Allow `set_value` on that text area only when the assignment explicitly requests replacement of the entire field, or when the current value is empty.
   - Keep `set_value` available for single-value controls where whole-value replacement is the control's normal edit, such as a Calculator display if that later becomes an approved action. A1-R did not need Calculator writes.

3. **Add one targeted edit action, still bounded to the observed text area.**
   - Proposed name: `replace_text`.
   - Arguments: `row`, `find`, `text`.
   - The adapter, not the model, finds `find` inside the current text-area value, refuses if the match is missing or not unique, selects that exact span, inserts `text`, and then rereads the document.
   - This uses existing Cua selection and `type_text` behavior. It does not widen the app allowlist.
   - Whether that sequence works reliably on background TextEdit remains a later disposable-fixture check, after approval. Do not run that check as a Molty assignment.

4. **Verify document state, not dispatch success.**
   - After any text write, reread the full text-area value.
   - For `replace_text`, succeed only if the reread value equals the previous value with the one requested span replaced.
   - For a refused or failed write, return the actual current document text.
   - Do not report success from `effect: confirmed` alone.
   - If `find` returns no document text, say that the observation contained no document text. Do not leave the model with only an invalidated-snapshot sentence and no current value.
   - Keep returning the current text-area value after a failed find, so a missing line is visible as absence from the document.

5. **Keep save verification separate.**
   - A save succeeds only when a later observation no longer shows the document as edited and the expected text is still present.
   - Disk content alone is not enough, because A1-R left `ACCEPTED` on disk while observations still showed `Edited`.

## What this proposal does not do

- It does not loosen the TextEdit and Calculator allowlist.
- It does not authorize shell, browser, email, or personal-document access.
- It does not change the model, context size, Tool Search, or Cua Driver version.
- It does not apply the `AGENTS.md` or adapter edits.
- It does not prepare or issue another Molty assignment.

## Review questions

1. Approve the `AGENTS.md` Limits rewrite for the desktop profile only?
2. Approve adapter refusal of multi-line `AXTextArea` `set_value`?
3. Approve a later disposable-fixture check of adapter-mediated `replace_text` before any new Molty assignment?
