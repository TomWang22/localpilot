"""Controller-owned Numbers export to the working workbook path only."""

from __future__ import annotations

import hashlib
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

ExportRunner = Callable[[str, Path], None]


@dataclass
class ExportResult:
    ok: bool
    path: str = ""
    reason: str = ""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


class ControlledWorkbookExport:
    def __init__(
        self,
        *,
        document_name: str,
        working_path: Path,
        original_path: Path,
        original_sha256: str,
        runner: ExportRunner,
    ) -> None:
        self.document_name = document_name
        self.working_path = Path(working_path)
        self.original_path = Path(original_path)
        self.original_sha256 = original_sha256
        self.runner = runner

    def export(self) -> ExportResult:
        if self.working_path.resolve() == self.original_path.resolve():
            return ExportResult(ok=False, reason="Working path must not be the original workbook.")
        if sha256_file(self.original_path) != self.original_sha256:
            return ExportResult(ok=False, reason="Original workbook hash changed before export.")
        fd, tmp_name = tempfile.mkstemp(
            prefix="register-export-",
            suffix=".xlsx",
            dir=str(self.working_path.parent),
        )
        os.close(fd)
        tmp_path = Path(tmp_name)
        try:
            self.runner(self.document_name, tmp_path)
            if sha256_file(self.original_path) != self.original_sha256:
                return ExportResult(ok=False, reason="Original workbook hash changed during export.")
            if not tmp_path.is_file() or tmp_path.stat().st_size == 0:
                return ExportResult(ok=False, reason="Export did not produce a workbook.")
            os.replace(tmp_path, self.working_path)
            if sha256_file(self.original_path) != self.original_sha256:
                return ExportResult(ok=False, reason="Original workbook hash changed after replace.")
            return ExportResult(ok=True, path=str(self.working_path), reason="")
        except Exception as exc:
            return ExportResult(ok=False, reason=str(exc))
        finally:
            if tmp_path.exists() and tmp_path != self.working_path:
                tmp_path.unlink(missing_ok=True)
