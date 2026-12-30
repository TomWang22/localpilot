# Generic document lifecycle open-path correction

Date: 2026-12-29
Status: implemented and tested offline. Live backend validation was not run.

This record covers the outcome-reporting and window-identification correction required after the accepted closed-state demonstration failure. It does not authorize a live Numbers open, held-out evaluation, or skill revision.

## Defects corrected

- `EvaluationSurface.handle` mapped every exception to `outcome: not_started`, including failures after `open -a Numbers` had already launched the application.
- `LiveDesktop.list_windows` used System Events through `osascript` and treated a failed enumeration as an empty window list.
- The evaluation MCP did not persist the `open` command, exit status, or stderr.

## Correction

- Unauthorized opens and other confirmed pre-dispatch refusals remain `outcome: not_started`.
- A successful `open` followed by window-enumeration failure, idle-timeout refusal, or missing requested window is `outcome: dispatched_unverified`.
- `LiveDesktop` records the open command, return code, stdout, and stderr.
- Window identification now uses the bounded capability-demo adapter. That adapter calls Cua `list_windows` for the approved Numbers pid. `list_windows` is not advertised on the adapter MCP catalog. Molty still receives only the evaluation tools for a read-only session.
- A failed adapter enumeration raises. It is not treated as a missing window.
- System Events and `osascript` are no longer used for evaluation window listing. No second accessibility mechanism was added.

Authorization and filesystem isolation are unchanged. Molty was not granted unrestricted shell access.

## Tests

`python3 -m unittest discover -s tests -q` ran 169 tests and passed.

Covered offline:

- Authorized closed-state open still binds a matching fake window.
- Unauthorized open remains `not_started` and does not dispatch.
- Bind failure after launch is `dispatched_unverified`.
- Enumeration failure is reported as enumeration failure, not as a missing window.
- Live open records command, exit status, and stderr.
- Adapter enumeration failure raises instead of returning an empty list.

## Not run

The prepared model-free backend validation was not executed. Numbers was not closed. The Cua Driver was not restarted. No permission was granted. Spreadsheet contents were not modified. The held-out evaluation was not run. The learned skill was not revised.
