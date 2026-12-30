"""Live Numbers observation and AppleScript export helpers."""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Callable

from localpilot.register import (
    SavedDateError,
    parse_observation_headers,
    parse_observation_row,
    read_xlsx_row,
    read_xlsx_verification_row,
)

ObserveFn = Callable[[str], str]


class LiveRegisterObserver:
    def __init__(
        self,
        observe_text: ObserveFn,
        working_path: Path | None = None,
        saved_row: int | None = None,
    ) -> None:
        self.observe_text = observe_text
        self.working_path = Path(working_path) if working_path is not None else None
        self.saved_row = saved_row

    def observe_headers(self) -> dict[str, str]:
        return parse_observation_headers(self.observe_text("1"))

    def observe_row(self, table_row: str) -> dict[str, str]:
        return parse_observation_row(self.observe_text(table_row), table_row)

    def read_saved_row(self) -> dict[str, str]:
        if self.working_path is None:
            raise RuntimeError("Working workbook path is required for saved-row verification.")
        if self.saved_row is None:
            raise RuntimeError("Saved workbook row is required for verification.")
        try:
            _headers, row = read_xlsx_verification_row(self.working_path, int(self.saved_row))
        except SavedDateError:
            _headers, row = read_xlsx_row(self.working_path, int(self.saved_row))
        return row


def numbers_export_runner(document_name: str, destination: Path) -> None:
    dest = str(Path(destination).resolve())
    script = (
        'tell application "Numbers"\n'
        f'  set targetDoc to first document whose name is "{document_name}"\n'
        f'  export targetDoc to POSIX file "{dest}" as Microsoft Excel\n'
        "end tell\n"
    )
    completed = subprocess.run(
        ["osascript", "-e", script],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=60,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.strip() or "Numbers export failed")
    if not Path(destination).is_file():
        raise RuntimeError("Numbers export did not create the destination file")
