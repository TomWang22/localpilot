# Generic document lifecycle open-path investigation

Date: 2026-12-29
Status: investigated. The failed closed-state demonstration remains accepted.

This investigation inspected `scripts/evaluation_mcp.py`, `src/localpilot/document_lifecycle.py`, the evaluation-surface authorization path, the preserved demonstration trace, and macOS unified logs from the open attempt. It did not reopen the workbook, restart the Cua Driver, grant permissions, run a model, or modify spreadsheet contents.

## Resolved path and open request

`documents/Capability-Register.xlsx` resolved through the capability-demo allow roots to:

`/Users/tom/localpilot-upstream/capability-demo/authorized/documents/Capability-Register.xlsx`

That path is the approved document. The live opener ran:

```text
open -a Numbers /Users/tom/localpilot-upstream/capability-demo/authorized/documents/Capability-Register.xlsx
```

The evaluation MCP did not persist the `open` process exit status or stderr. Those values are therefore unknown. Unified logs show `open` pid `70238` starting at 2026-12-29 21:30:05.361 EST, 77 ms after the `document_open` call, and asking LaunchServices to launch 1 item.

## What Numbers received

Runtime-verified from unified logs and later process inspection:

- Numbers launched as pid `70239` at 21:30:05 EST from a previously closed state.
- At 21:30:06.851 EST Numbers restored state: `shouldRestoreState=1`.
- At 21:30:06.859 EST it reopened an autoreopen record and loaded a document of type `com.apple.iwork.numbers.sffnumbers`.
- At 21:30:08.359 EST that restored document window was shown.
- At 21:30:08.364 EST Numbers received a second open, `openDocumentWithContentsOfURL`.
- At 21:30:08.672 EST it read that document as `org.openxmlformats.spreadsheetml.sheet` and began import.
- Import progress ended at 21:30:08.751 EST. Numbers then presented an alert for that imported document and logged `willClose`.
- After the demonstration, Numbers still had only `New-Hire-Onboarding-Register-WORKING`. `lsof` showed only the iCloud teaching document. `Capability-Register.xlsx` was not open.

macOS therefore restored the previous teaching document, and Numbers did receive the requested `.xlsx`. The imported workbook did not remain open. The alert title and message were redacted in the unified log.

The authorized fixture is a three-part ZIP produced by the test writer: empty `[Content_Types].xml`, `xl/workbook.xml` without relationships, and `xl/worksheets/sheet1.xml`. LocalPilot can read that fixture. Numbers began an OOXML import and then closed it. The fixture hash remained `929cf06ee167fca6cd6093b451cf1482637c9db975d4dfb8e260c78b39df7a78`.

## Window enumeration

`LiveDesktop.list_windows` used System Events through `osascript` and ignored a nonzero `osascript` status. A failed enumeration was treated as an empty window list.

During the open attempt:

- `osascript` pid `70240` started at 21:30:05.656 EST.
- tccd evaluated `kTCCServiceAccessibility` for responsible subject `/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node`.
- tccd logged `Failed to match existing code requirement` for that subject and `AUTHREQ_RESULT` `authValue=0`.
- System Events then repeated accessibility checks about every 0.5 to 0.7 seconds until the tool returned at 21:30:28.365 EST. That interval matches the opener wait loop.
- The current operator `osascript` System Events listing is refused with `osascript is not allowed assistive access`.

Window enumeration failed because of assistive access. The lifecycle then reported `No matching application window was found after open.`

## Cua manifest

Binding did not call the Cua Driver. `evaluation_mcp.py` enumerated windows through System Events, and the adapter evidence directory for the run remained empty because observe never ran.

The running bounded Cua Driver was pid `46999`, started at 20:16:37 EST with the complete-record capability manifest. After the demonstration, `desktop_adapter.py --pin-window` refused because the capability manifest idle timeout had been exceeded. That idle timeout did not cause the failed bind. It would have blocked later Cua observation.

## Outcome reporting defect

`evaluation_surface.EvaluationSurface.handle` maps every exception to `outcome: not_started`. After `open -a Numbers` had already launched Numbers, restored the teaching document, and delivered the `.xlsx`, the tool still reported a pre-dispatch refusal.

## Evidence

Investigation artifacts are in `../localpilot-upstream/capability-demo/evidence/live-demo-20261229/investigation/`.

The later offline correction is recorded in `docs/research/generic-document-lifecycle-open-correction.md`. Live backend validation remains unexecuted.
