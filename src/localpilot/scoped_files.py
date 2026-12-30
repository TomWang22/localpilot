"""Authorization-gated directory discovery and file reading.

Paths are resolved before access. Allow roots grant access. Deny roots,
denied file names, path traversal, and symlink escapes are refused.
"""

from __future__ import annotations

from pathlib import Path

TEXT_SUFFIXES = {".txt", ".eml", ".md", ".csv", ".json", ".html"}
BINARY_DOCUMENT_SUFFIXES = {".xlsx", ".xls", ".numbers", ".pdf"}


def _is_within(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


class ScopedFilesystem:
    def __init__(
        self,
        *,
        allow_roots: list[Path],
        deny_roots: list[Path] | None = None,
        deny_names: set[str] | None = None,
    ) -> None:
        if not allow_roots:
            raise ValueError("At least one authorized root is required.")
        self.allow_roots = [Path(root).resolve() for root in allow_roots]
        self.deny_roots = [Path(root).resolve() for root in (deny_roots or [])]
        self.deny_names = {name.lower() for name in (deny_names or set())}

    def list_directory(self, path: str) -> list[dict[str, str]]:
        resolved = self.resolve_authorized(path, expect_dir=True)
        entries: list[dict[str, str]] = []
        for child in sorted(resolved.iterdir(), key=lambda item: item.name.lower()):
            if child.name.startswith("."):
                continue
            kind = "directory" if child.is_dir() else "file"
            entries.append({"name": child.name, "kind": kind})
        return entries

    def read_text(self, path: str) -> str:
        resolved = self.resolve_authorized(path, expect_dir=False)
        suffix = resolved.suffix.lower()
        if suffix in BINARY_DOCUMENT_SUFFIXES:
            raise PermissionError("Binary documents cannot be read as text.")
        if suffix and suffix not in TEXT_SUFFIXES:
            raise PermissionError("That file type is not authorized for text reading.")
        return resolved.read_text(encoding="utf-8")

    def resolve_authorized(self, path: str, *, expect_dir: bool | None = None) -> Path:
        raw = str(path or "").strip()
        if not raw:
            raise PermissionError("A path is required.")
        candidate = Path(raw)
        matches: list[Path] = []
        if candidate.is_absolute():
            matches.append(candidate)
        else:
            matches.extend(root / candidate for root in self.allow_roots)
        authorized: list[Path] = []
        for match in matches:
            try:
                resolved = match.resolve()
            except OSError as exc:
                raise PermissionError("The path could not be resolved.") from exc
            if self._allowed(resolved):
                authorized.append(resolved)
        if not authorized:
            raise PermissionError("The path is outside the authorized directories.")
        resolved = authorized[0]
        if not resolved.exists():
            raise PermissionError("The authorized path does not exist.")
        if expect_dir is True and not resolved.is_dir():
            raise PermissionError("The authorized path is not a directory.")
        if expect_dir is False and not resolved.is_file():
            raise PermissionError("The authorized path is not a file.")
        return resolved

    def _allowed(self, resolved: Path) -> bool:
        if resolved.name.lower() in self.deny_names:
            return False
        if any(_is_within(resolved, root) or resolved == root for root in self.deny_roots):
            return False
        return any(_is_within(resolved, root) or resolved == root for root in self.allow_roots)
