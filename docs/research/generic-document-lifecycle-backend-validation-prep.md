# Generic document lifecycle backend validation preparation

Date: 2026-12-29
Status: executed. The result is recorded in `docs/research/generic-document-lifecycle-backend-validation-result.md`.

This is a direct synthetic backend check. It does not involve a model. It is not the held-out evaluation and not a skill-revision session.

## Goal

Open the authorized synthetic workbook, confirm document identity, bind the resulting Numbers window through the bounded Cua adapter, and observe the header row. Do not modify spreadsheet contents.

## Prepared command

The validation script refuses to start unless `LOCALPILOT_DOCUMENT_BACKEND_VALIDATION_APPROVED=1`.

```text
python3 scripts/run_document_lifecycle_backend_validation.py \
  --config ../localpilot-upstream/capability-demo/config/evaluation-surface.json \
  --adapter ../localpilot-upstream/capability-demo/adapter/desktop_adapter.py \
  --evidence ../localpilot-upstream/capability-demo/evidence/backend-validation \
  -- \
  --root ../localpilot-upstream/capability-demo/adapter \
  --agent main \
  --driver /Applications/CuaDriver.app/Contents/MacOS/cua-driver \
  --socket ~/Library/Caches/cua-driver/cua-driver.sock \
  --evidence ../localpilot-upstream/capability-demo/evidence/backend-validation/adapter
```

The script records the resolved open command, exit status, and stderr, then requires a bound window titled `Capability-Register` and observed headers `item`, `quantity`, `location`. It independently re-reads those headers from disk and checks that the authorized workbook and learned skill hashes are unchanged.

## Current blockers, reported before any live action

Read-only checks at preparation time:

- Numbers is running as pid `70239`, started at 21:30:05 EST during the failed demonstration. The only open document is `New-Hire-Onboarding-Register-WORKING`, `modified=false`. Teaching working XLSX hash remains `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64`.
- The bounded Cua Driver is still pid `46999`, started at 20:16:37 EST with the complete-record capability manifest. Idle timeout is 30 minutes and has been exceeded. Capability-demo `policy.yaml` matches the running user-policy hash `5d02c665193c3c6bc95ece56a7ff1587220fbdc3f265ef890487836b48b3f7b0`. The daemon was not started from the capability-demo adapter root.
- The capability-demo adapter has no `lease.json`.
- The preserved authorized workbook hash remains `929cf06ee167fca6cd6093b451cf1482637c9db975d4dfb8e260c78b39df7a78`. That file is missing `_rels/.rels`, `xl/_rels/workbook.xml.rels`, and a spreadsheetml content-type override. Numbers imported it during the demonstration and then closed it.
- Learned skill hash remains `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

A proposed Numbers-importable replacement was written to `../localpilot-upstream/capability-demo/validation/proposed-Capability-Register.xlsx`, SHA-256 `50780d3c85e1032aa94964529d3f28ae660886809a562554e9abdb025b9fc0c4`. It has the same synthetic headers and empty second row. It was not copied over the preserved authorized fixture. LocalPilot can read its headers. Numbers import of that proposed file is unverified.

## Required actions before validation

Do not perform these until approved:

1. Confirm the teaching Numbers document is still unmodified, then close Numbers without saving.
2. Stop the idle-expired Cua Driver pid `46999` and start a bounded daemon from the capability-demo adapter `policy.yaml` and `manifest.yaml`.
3. Create an observe-mode desktop lease for agent `main` on the capability-demo adapter.
4. Replace the authorized workbook with a Numbers-importable synthetic file and update `original_sha256` in the evaluation config. Keep the preserved demo fixture hash in the demonstration record.
5. Run the prepared validation script with approval.

No additional Accessibility or assistive-access grant is required if window identification uses the existing bounded Cua Driver. System Events listing remains unused. No daemon restart or permission change was performed in this preparation.

## Not started

The validation script was not run against Numbers. The authorized workbook was not opened. Spreadsheet contents were not modified. No model was loaded. OpenClaw configuration was not changed. The held-out evaluation was not run. The learned skill was not revised.
