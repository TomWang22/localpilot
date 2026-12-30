"""Live lease, approval, and desktop observation ports with injected readers."""

from __future__ import annotations

import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


class FileLeaseTests(unittest.TestCase):
    def test_active_main_lease_is_accepted(self) -> None:
        from localpilot.live_ports import FileLease

        path = Path(tempfile.mkdtemp()) / "lease.json"
        path.write_text(json.dumps({"owner": "main", "expires": int(time.time()) + 600}))
        self.assertTrue(FileLease(path, owner="main").is_active())

    def test_missing_or_expired_lease_is_inactive(self) -> None:
        from localpilot.live_ports import FileLease

        missing = Path(tempfile.mkdtemp()) / "lease.json"
        self.assertFalse(FileLease(missing, owner="main").is_active())
        expired = Path(tempfile.mkdtemp()) / "lease.json"
        expired.write_text(json.dumps({"owner": "main", "expires": int(time.time()) - 5}))
        self.assertFalse(FileLease(expired, owner="main").is_active())

    def test_other_owner_lease_is_inactive(self) -> None:
        from localpilot.live_ports import FileLease

        path = Path(tempfile.mkdtemp()) / "lease.json"
        path.write_text(json.dumps({"owner": "research", "expires": int(time.time()) + 600}))
        self.assertFalse(FileLease(path, owner="main").is_active())


class FileApprovalTests(unittest.TestCase):
    def test_approval_file_grants_only_the_named_task(self) -> None:
        from localpilot.live_ports import FileApproval

        path = Path(tempfile.mkdtemp()) / "approval.json"
        path.write_text(json.dumps({"task_id": "task-live-1", "granted": True}))
        approval = FileApproval(path)
        self.assertTrue(approval.is_granted("task-live-1"))
        self.assertFalse(approval.is_granted("other-task"))


class LiveDesktopObserverTests(unittest.TestCase):
    def test_observe_normalizes_calculator_textedit_and_disk_without_screenshots(self) -> None:
        from localpilot.live_ports import LiveDesktopObserver

        observer = LiveDesktopObserver(
            calculator_reader=lambda: {
                "display": "\u200e60",
                "screenshot_fields_present": False,
            },
            textedit_reader=lambda: "Total: 60\n",
            disk_reader=lambda: "Total: 60\n",
        )
        calculator = observer.observe("calculator")
        textedit = observer.observe("textedit")
        disk = observer.observe("disk")
        self.assertEqual(calculator["display_normalized"], "60")
        self.assertFalse(calculator["screenshot_fields_present"])
        self.assertEqual(textedit["text"], "Total: 60")
        self.assertEqual(disk["text"], "Total: 60")

    def test_screenshot_fields_are_rejected(self) -> None:
        from localpilot.live_ports import LiveDesktopObserver

        observer = LiveDesktopObserver(
            calculator_reader=lambda: {
                "display": "\u200e0",
                "screenshot_fields_present": True,
            },
            textedit_reader=lambda: "",
            disk_reader=lambda: "",
        )
        with self.assertRaises(RuntimeError):
            observer.observe("calculator")


if __name__ == "__main__":
    unittest.main()
