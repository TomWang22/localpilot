# OpenClaw A1-E E5 approval package

**Status:** Deferred 2026-12-28 America/New_York after E4 acceptance. Isolated engine benchmarking is concluded for now. Not approved. Not executed.  
**Parent records:** `docs/research/openclaw-a1-e-e4-comparative-result.md`, `docs/research/openclaw-a1-e-computer-use-engine-comparison-proposal.md`  
**Accepted baseline:** desktop adapter v0.3, hash `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

This package defines the next isolated evaluation. It does not expand application permissions, launch Numbers, create a form fixture app, change adapter v0.3, connect Peekaboo to Molty, or assign a model.

## 1. Why E5 is separate

E4 completed the remaining TextEdit and Calculator comparison that the current allowlist can host. Spreadsheet editing, form completion, menu interaction, and visual-only targets were already classified as later work. They need named fixtures and, for new apps, explicit permission expansion.

E4 also left current-Space TextEdit save and Calculator Equals unresolved for Peekaboo, because fixtures could not be placed on current Space `391`. E5 should not depend on that unresolved placement unless a later approval separately allows a Space change or a different placement method.

## 2. Proposed E5 scope

One engine at a time. Disposable fixtures only. No personal documents, no production data, no browser session, no messaging accounts.

| ID | Proposed trial | Fixture | Current allowlist | Oracle |
| --- | --- | --- | --- | --- |
| E5-1 | Spreadsheet cell edit | Disposable Numbers document created for the trial | Numbers is not allowed | Edited cell matches. Adjacent cells unchanged. Saved copy matches the oracle |
| E5-2 | Form completion | Disposable form fixture with named fields and no network submit | No form app is allowed | Each field has the expected value. Submit only if the fixture is local and disposable |
| E5-3 | Application and window navigation | Already approved TextEdit and Calculator windows, plus any later approved E5 app | TextEdit and Calculator only, until expansion | Requested window becomes the action target. The other window is unchanged |
| E5-4 | Menus and keyboard shortcuts | TextEdit or Calculator menu item that does not quit, print, or overwrite a personal file | `invoke_menu` is denied on Cua. Peekaboo menu commands were not allowlisted in E3/E4 | Named menu or shortcut effect observed. Disabled item refused |
| E5-5 | Visual-only target | Disposable window whose target has no usable AX label and is identifiable only from pixels | Perception and screenshot mutation paths remain unapproved | Target identified, acted, and verified. AX-only failure recorded if pixels are refused |

## 3. What approval would need to name

An E5 approval should state, separately:

1. Whether Numbers may be launched and added to the isolated allowlist.
2. Which disposable form application may be used, and whether that app may be launched.
3. Whether Cua `invoke_menu` or Peekaboo menu commands may be used.
4. Whether screenshots, OCR, or another perception path may be used for the visual-only trial.
5. Whether current-Space placement may switch Spaces or use a method that E4 did not approve.
6. That adapter v0.3, Molty, models, prompts, memory, and messaging remain unchanged.

Until those items are named, E5 stays unexecuted.

## 4. Suggested order if later approved

1. Snapshot hashes, Cua baseline, and frontmost app.
2. Keep one engine exclusive.
3. Run E5-3 and E5-4 on already approved apps first, if menu or shortcut approval is granted without new apps.
4. Expand to Numbers or a form fixture only after the named app approval.
5. Run the visual-only trial last, and only if a perception path is approved.
6. Restore the Cua 0.37.0 bounded baseline.

## 5. Stop

E5 remains deferred. No E5 fixture was created. Numbers was not launched. No form application was launched. No menu or screenshot mutation was run. No permission was expanded. The next approved objective is the supervised Molty desktop evaluation prepared in `docs/research/openclaw-a1-f-molty-desktop-prep.md`.
