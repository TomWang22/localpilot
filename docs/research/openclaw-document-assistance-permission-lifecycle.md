# OpenClaw local document assistance and permission lifecycle

**Status:** Investigation recorded 2026-12-27 America/New_York. Corpus grant not applied. Personal agent tests not yet run.  
**Target:** OpenClaw `2026.12.21` at research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`. Runtime `/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/openclaw`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`. Config checksum remained `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`.  
**License:** OpenClaw MIT. Filesystem MCP `@modelcontextprotocol/server-filesystem@2.6.0`. `clawpdf` `0.3.4` MIT, acquisition from the installed OpenClaw runtime.

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Documented:** official OpenClaw docs in the installed runtime.
- **Source-inspected:** research clone or installed package source.
- **Runtime-verified:** a command or tool call executed on this Mac during this investigation.
- **Blocked:** the required app, node, model, or permission was absent and was not granted.
- **Unsupported:** the inspected product surface does not provide the requested behavior.

## Current preserved state

Runtime-verified:

- Native `tools.fs.workspaceOnly` remains `true`.
- MCP server `files` still launches `--read-only` against `/Users/tom/localpilot-upstream/openclaw-fs-probe` only.
- Exposed MCP tools remain `files__list_directory`, `files__search_files`, `files__get_file_info`, `files__read_text_file`, and `files__read_file`.
- `tools.profile` remains `minimal`. `pdf` and `view_image` remain excluded.
- Exec, elevated, browser, computer, nodes, and messaging tools remain denied.
- Dashboard returned HTTP 200. WhatsApp default remained linked, connected, and healthy.
- `/Applications/OpenClaw.app` is absent. Paired nodes: 0.
- Office corpus `/Users/tom/localpilot-upstream/openclaw-office-corpus` still exists and is unauthorized.
- No corpus-test messages were present in `agent:main:main` or `agent:research:main`.
- Isolation checksums for eval, onboard, personal, and the invoice skill were unchanged.

## Permission lifecycle

OpenClaw has no single ordinary-user grant registry covering CLI, dashboard, Mac app, nodes, native tools, and MCP.

| User need | Supported mechanism | This installation |
| --- | --- | --- |
| Authorize an existing folder | MCP allowed-directory args; Docker bind; paired-node **Existing folder**; change agent workspace | MCP probe only. Native roots stay at each agent workspace. |
| Read-only vs read-write | MCP `--read-only` / `--read-only-dir`; Docker `:ro`/`:rw`; session **Read only** | MCP `--read-only`. Native workspace remains writable by `write`/`edit`/`apply_patch`. |
| Retain authorization across sessions | MCP and sandbox config persist. Session folder binding is per session. Mac security-scoped access lasts only for the selected attachment read. | Probe MCP grant persists. |
| Authorize additional folders | Extra MCP directory args or a second MCP server; extra Docker binds; another node-folder session | Not done. |
| Inspect current grants | `openclaw mcp status`; Settings → MCP; session root; agent workspace path. MCP `list_allowed_directories` exists but is not exposed. | `mcp status --verbose` showed the probe launch line. |
| Revoke an individual grant | Remove a directory arg, disable or `mcp unset` a server, recreate sandbox, end a session | Not done. A second MCP server would make corpus revocation independent of the probe. |
| Reference authorized files through WhatsApp | Same agent tools after channel policy. Attachments are uploads. WhatsApp has no folder picker. | WhatsApp bound to Molty. |
| Understandable denial | Native: `Path escapes sandbox root (...)`. MCP: `Access denied - path outside allowed directories`. Mac TCC: `PERMISSION_MISSING` with a Grant card. | Native and MCP denials runtime-verified. Mac TCC blocked. |

Documented alternatives that were not applied:

- `tools.fs.workspaceOnly: false` would widen native access to host files the OS user can read.
- Session **Full access** requires `operator.admin` and unrestricted filesystem access.
- Docker binds can add extra folders with `ro`/`rw`, but sandbox mode is unconfigured.
- New Session **Existing folder on** a device requires a paired session host advertising `workerHost.deviceFolders`.

## macOS companion application

Blocked at runtime: the app is not installed, and this investigation did not install it or grant permissions.

Source-inspected and documented:

- The Mac app is a menu bar companion. Default UI is the Control UI in an app window. Native chat is experimental.
- Settings → This Mac → Permissions covers notifications, Accessibility, Screen Recording, microphone, camera, speech, location, and Event Posting. It is not a folder-grant manager.
- Documented Files and folders TCC for Desktop/Documents/Downloads applies to the process that performs the read. Workaround in the docs is to move files into the OpenClaw workspace.
- Composer **Attach…** uses `NSOpenPanel` with `canChooseDirectories = false`. Finder drop and paste are attachment intake.
- Security-scoped resource access is started while reading a selected attachment URL, then stopped. It is not a persistent folder authorization.
- Control UI file inputs are bridged to `NSOpenPanel`. Directories are allowed only when WebKit requests them.
- Local worker architecture: the app can host Gateway and node. `system.run` goes over a local Unix socket. Session hosting requires `nodeHost.workerRuns.enabled`. Existing-folder sessions bind the selected folder as the workspace root.
- This Mac permission page does not list Full Disk Access as an OpenClaw folder-grant control.

## Document processing

| Mechanism | Local path or attachment | Formats | Deterministic vs model | Current availability |
| --- | --- | --- | --- | --- |
| Native `read` | Local path inside workspace | Text, CSV, Markdown; images attach; PDF/DOCX/XLSX refused as binary documents | Deterministic file read. Image attach needs a vision-capable model. | Available, workspace-bound. Current model `qwen3:4b-instruct` is text-only. |
| `document-extract` plugin | Used by `pdf` for local files and attachments | PDF only | Deterministic PDFium/`clawpdf` text and page render | Plugin enabled. No standalone agent tool. |
| `pdf` tool | Local path, `file://`, URL, inbound media ref | PDF | Native Anthropic/Google PDF, else extract then model | Excluded by `minimal`. Also follows `workspaceOnly`. |
| `nano-pdf` skill | Local path via CLI | PDF edit | External model-backed CLI | Binary absent. Exec denied. Install not approved. |
| Knowledge plugin | Vault records and attached evidence files | Stored originals; OCR not implemented | FTS over vault, not a disk index | Plugin disabled. |
| `view_image` / media understanding | Local image path or inbound image | Common images | Model vision/OCR | `view_image` excluded. `tools.media` unset. llama.cpp plugin enabled by default but no OCR model configured. |
| Office/spreadsheets | Native `read` refuses DOCX/XLSX. `web_fetch` can parse remote Office via a fetch provider. `textutil` exists on the host. | DOCX/XLSX fixtures are valid ZIP Office files | Deterministic conversion needs a parser or shell | No agent Office parser. Exec denied. |
| MCP filesystem tools | Local path in allowed directories | Text decode; binary refused or raw bytes via unexposed `read_media_file` | Deterministic. `search_files` is filename glob, never content. | Probe only. |
| Memory search | Workspace memory files and configured extra paths | Markdown memory | Hybrid memory retrieval | Does not index the office corpus. |
| Spotlight | Host `mdfind` exists | OS index | Deterministic OS search | No OpenClaw Spotlight integration found. Exec denied. |

Runtime-verified document facts:

- `clawpdf` extracted the corpus PDF text locally.
- The corpus PDF is an uncompressed one-page fixture whose source stream contains the visible contract text. A text read of that fixture can leak the strings without a PDF parser. Ordinary compressed PDFs would not behave this way.
- One-off MCP `--read-only` against the corpus, outside OpenClaw config: listed the corpus; filename search found `finance/invoices`; content glob `**/*copper-lantern*` found nothing; invoice `.txt` read succeeded; DOCX/XLSX/PNG text reads failed with a NUL-byte refusal; probe README was denied; `write_file` was absent.
- Current OpenClaw MCP `files__list_directory` denied the corpus with `Access denied - path outside allowed directories`.
- Native factory `ls`/`read` denied corpus and probe paths with `Path escapes sandbox root`.
- `textutil` converted the corpus DOCX to the same contract text as the PDF.
- Corpus currently contains one `.xlsx`.

Privacy and enforcement:

- MCP and native tools run as OS user `tom`. Application allowlists are not a separate OS sandbox.
- PDF extraction is local. Model analysis, if enabled, sends extracted text or page images to the selected model.
- WhatsApp and dashboard attachments upload file bytes into OpenClaw media storage.
- Knowledge stores attached originals in its vault. OCR is not implemented.

## Authorization proposal

Not applied.

Recommended narrow change: add a second read-only MCP server `office` for `/Users/tom/localpilot-upstream/openclaw-office-corpus`, leave the existing `files` probe server unchanged, keep native `workspaceOnly: true`, keep `--read-only`, expose only list/search/info/text-read tools, and keep current denies.

This preserves the verified probe grant and makes corpus revocation a single server disable or unset.

Expected after that grant:

- Text invoice discovery, text reads, recency via `get_file_info`, duplicate/ambiguous text files, content search by listing and reading text files, WhatsApp requests using the same tools, and denial after revoke.
- Word, Excel, and PNG receipt reads should still fail unless a later approved parser or vision path is added.
- The uncompressed PDF fixture may still yield readable strings from a raw text read. That is not general PDF extraction.
- Two-spreadsheet comparison cannot run until a second disposable workbook is added.

Rejected for this step: unrestricted filesystem access, Full Disk Access, shell, Mac app install, personal directories, model downloads, and completing the agent assignments.

## End-user operation

Manual configuration:

- Native workspace and `workspaceOnly`: config or agent workspace settings.
- MCP servers: CLI `openclaw mcp ...` or Control UI **Settings → MCP**, plus tool `alsoAllow` because `minimal` hides MCP tools.
- Session permission mode: Control UI session picker.
- Extra folders for sandboxed agents: Docker bind config.
- Existing device folders: New Session workspace picker after pairing a session-host node.
- Mac TCC: Settings → This Mac → Permissions after installing the app.

Natural language after a grant:

- Ask Molty or Clawrence, including WhatsApp self-chat to Molty, to list, find by name, read text, and compare timestamps.
- Ask the agent to explain a denial. The raw tool errors are technical; the model may paraphrase them.
- The user cannot grant a new folder by asking in chat. Folder authorization remains an operator configuration step.
