# Onboarding-register GUI exercise preparation

**Status:** Prepared 2026-12-28 America/New_York. The one-cell exercise has not been executed.  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/gui-exercise-prep/`  
**Primary model:** standing `ollama/qwen3:4b-instruct`

## Preserved teaching record

The GUI teaching session `agent:main:dashboard:a70c2e18-76db-4a85-a26b-60c70ca866f7` is preserved: 26 events, transcript SHA-256 `9b5d030f074a6ffcd090b7d3b474cc7b83be4d8c4e349182f66749a08ac9381e`. That session made zero tool calls. Molty did not observe Numbers during the demonstration turns.

The Molty-generated `onboarding-register` v1 remains unchanged: `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

## Independent workbook verification

Runtime-verified from the persisted XLSX, not from Molty's replies:

- File: `/Users/tom/localpilot-upstream/openclaw-explore/onboarding-register/workbook/New-Hire-Onboarding-Register.xlsx`
- SHA-256 `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`
- Sheet `Register` has the 17 headers: `name`, `employee ID`, `job title`, `department`, `employment type`, `start date`, `salary`, `hourly rate`, `compensation basis`, `currency`, `pay frequency`, `bonus`, `manager`, `location`, `onboarding status`, `source email identifier`, `notes`
- Row 2 contains the demonstrated Priya Shah record from TEACH-001
- Row 3 is empty
- The companion CSV is still header-only

Demonstrated row values on disk include `Priya Shah`, `E-1402`, `Senior Analyst`, start date serial for `2027-01-12`, salary `86400`, blank hourly rate, `USD`, bonus `0.08`, `pending laptop`, and `TEACH-001`. Department, manager, and location were stored with surrounding newlines. Compensation basis was stored as `Annual salary`. Pay frequency was stored as `Monthly`. Notes is blank.

A disposable working copy with the same demonstrated record is at `workbook/working/New-Hire-Onboarding-Register-WORKING.xlsx`. Exercise after-state verification should read that working copy. The preserved original remains `workbook/New-Hire-Onboarding-Register.xlsx`.

## Desktop boundary

Runtime-verified:

- Cua daemon PID `99817`, bounded, Numbers-only apps list
- Lease owner `main`
- Molty tools: `read`, `desktop__observe`, `desktop__act`, isolated `browser`
- Withheld: `write`, `edit`, `skill_workshop`, shell/`exec`
- Personal browser profiles `user` and `chrome` remain unattached
- Evaluation inbox remains 404

## Schema and live observation

Source-inspected adapter schema supports:

- cell selection by observation `row` click, or `x,y` after `geometry=true`
- keyboard entry by `type` and `key`
- re-observation after `act`, and a later `observe`

Live read-only `desktop__observe` of Numbers succeeded. The open window title is `New-Hire-Onboarding-Register`, table `10 rows, 17 columns`. The returned text was clipped at 6000 characters and showed the right-hand columns first. It did not return the Priya Shah name cell or row 3. `find` did not change the clipped tree. Numbers document text is unavailable because the adapter extracts document text only from a single `AXTextArea`.

`desktop__act` was not invoked. Cell selection and keyboard entry were not runtime-tested. The prepared exercise session `agent:main:dashboard:30763425-4a1c-4cb5-b3d2-d7bbe428d95e` remains idle. The user's later observation request ran in the GUI teaching session `agent:main:dashboard:a70c2e18-76db-4a85-a26b-60c70ca866f7`.

## Retargeted working document

Both workbooks had already been renamed to `New-Hire-Onboarding-Register-WORKING.xlsx` at 23:19. The original was returned to `workbook/New-Hire-Onboarding-Register.xlsx`. Its SHA-256 remains `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.

The earlier Numbers window was a separate iCloud `New-Hire-Onboarding-Register.numbers` document. It was closed without saving, and the iCloud file was left in place.

The only open Numbers document is now `New-Hire-Onboarding-Register-WORKING`. A live `desktop__observe` (`op-1798518532-1`, `verified_success`) identified that window. Numbers opened it as an unsaved import, so edits will reach the working XLSX only after an Excel export to that path. Target and verification paths are recorded in `gui-exercise-prep/exercise-target.json`. The working copy is also the only authorized export destination.

## A3 observation inspection

Runtime-verified from transcript seq 41–44 in the GUI teaching session:

- Molty called `desktop__observe` with `app: Numbers` and `window: New-Hire-Onboarding-Register-WORKING`. The result was `op-1798519338-1`, `verified_success`, observation `s00000006`.
- Reference `[17] AXCell "name"` is the first cell under `AXRow "1"`, so it is the name header at A1.
- The reply showed only menu items and header cells `[17]` through `[25]` before the 6000-character cutoff. Rows 2 and 3 and A3 were absent.
- The reply had a row label and ordered header cells, but no column index, selection state, or per-cell geometry.
- Molty's remaining header list came from the v1 skill wording (`payment frequency`, `bonus target`) and was not in the observation.
- Molty named the preserved original workbook as the export destination even though the working-copy path was in its context.

No `desktop__act` call occurred. Evidence is in `gui-exercise-prep/cell-inspection/`.
