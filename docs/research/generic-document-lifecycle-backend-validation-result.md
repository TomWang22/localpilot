# Generic document lifecycle backend validation result

Date: 2026-12-29
Status: accepted. The model-free backend validation succeeded.

This was a direct synthetic backend check. It did not involve Molty. It was not the held-out evaluation and not a skill-revision session. Spreadsheet cells were not written. The learned onboarding skill was not rewritten. Held-out sources and answers were not used.

## Preflight

Runtime-verified before Numbers was closed:

- Teaching working XLSX SHA-256 `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64`. Independent re-read showed 17 headers. Row 3 contained Felix Ortega, E-1408, Inventory Clerk, and the remaining teaching values, including start date `2027-01-14` decoded from serial `46401`. Original row 3 was empty. Original and held-out starting workbook hashes remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Completed teaching evidence hash remained `a4b21656c331d1ffabb60a60eaab93a358c64508c1737a16a5ce5c37a6825aea`.
- Learned skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- Held-out answers hash remained `4f7fbd38a157469ccc506469b91bb256c5b607c2fa358b06aad9cb7f8eabd217`.
- `SAMPLE-TASK.txt` hash remained `379c6e932ec4d5fbb2d2a2b9517b00c96d01c132adcbf1589fd70d957c47bf73`.
- Numbers had one document, `New-Hire-Onboarding-Register-WORKING`, `modified=false`. `lsof` showed `/Users/tom/Library/Mobile Documents/com~apple~Numbers/Documents/New-Hire-Onboarding-Register-WORKING.numbers`. No unrelated unsaved document was present.

Numbers was then quit without saving. Closed-state start was confirmed. Teaching hashes were unchanged after close.

The idle-expired Cua Driver pid `46999` was stopped. A bounded daemon was started as pid `74389` with the capability-demo policy and manifest. Permission mode remained bounded. User policy hash remained `5d02c665193c3c6bc95ece56a7ff1587220fbdc3f265ef890487836b48b3f7b0`. No permission grant was issued.

An observe-only lease was created for agent `main`.

The malformed authorized fixture was archived with hash `929cf06ee167fca6cd6093b451cf1482637c9db975d4dfb8e260c78b39df7a78`. The complete OOXML replacement was installed. The authorized workbook hash and `original_sha256` are now `50780d3c85e1032aa94964529d3f28ae660886809a562554e9abdb025b9fc0c4`. Independent disk re-read showed headers `item`, `quantity`, `location` and an empty second row.

## Run

The validation started at 2026-12-29 21:47:22 EST and ended at 21:47:27 EST. Script exit code 0.

Application open:

```text
open -a Numbers /Users/tom/localpilot-upstream/capability-demo/authorized/documents/Capability-Register.xlsx
```

`open` return code `0`. stdout empty. stderr empty. Unified logs show `open` pid `74471` at 21:47:22.470 EST asking LaunchServices to launch 1 item. Numbers launched as pid `74473`.

`document_open` returned `outcome: verified_success` and bound:

- app `Numbers`
- pid `74473`
- window_id `23066`
- title `Capability-Register`

Window enumeration during open first returned an empty list, then the restored teaching window, then an untitled window plus the teaching window, then both `New-Hire-Onboarding-Register-WORKING` window `23062` and `Capability-Register` window `23066`. Binding selected the `Capability-Register` window.

## Independent verification

After the run:

- Numbers pid `74473` had two documents: `Capability-Register`, `modified=false`, and `New-Hire-Onboarding-Register-WORKING`, `modified=false`.
- `lsof` showed the teaching iCloud document and an imported Numbers package `.../Capability-Register.numbers`. The authorized `.xlsx` hash remained unchanged.
- Independent adapter `list_windows` returned both windows. The bound window was `Capability-Register` `23066`, not the restored teaching window.
- Independent observation of `Capability-Register` showed `AXCell "item"`, `AXCell "quantity"`, and `AXCell "location"` on table row 1. Columns D and E were empty. The table was reported as 10 rows by 5 columns after Numbers import.
- Disk headers and GUI headers agreed: `item`, `quantity`, `location`.
- Teaching working XLSX, original workbook, skill, completed-task evidence, source text, held-out hashes, and the archived malformed fixture were unchanged. The installed authorized workbook hash remained `50780d3c85e1032aa94964529d3f28ae660886809a562554e9abdb025b9fc0c4`. Teaching row 3 re-read still showed Felix Ortega and `TEACH-002`.

macOS restored the previous teaching document. The requested synthetic workbook was also opened and remained open. Progress panels were logged for restore open and OOXML import. Alert titles and messages were redacted. No import failure alert was observed. The imported document window was shown at 21:47:26.377 EST.

## Restoration

The observe lease was released after independent checks. Numbers was left running with the synthetic workbook and the unmodified restored teaching document. The bounded Cua Driver remained pid `74389`.

The held-out evaluation was not run. The learned skill was not revised. Molty was not run.

Evidence is in `../localpilot-upstream/capability-demo/evidence/backend-validation-20261229/`.
