"""Complete header observation despite viewport limits."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


class HeaderObservationTests(unittest.TestCase):
    def test_incomplete_header_observation_is_not_complete(self) -> None:
        from localpilot.header_observation import headers_are_complete

        headers = {chr(ord("A") + index): f"h{index}" for index in range(16)}
        self.assertFalse(headers_are_complete(headers, expected_columns=17))

    def test_all_observed_headers_are_complete(self) -> None:
        from localpilot.header_observation import headers_are_complete

        headers = {chr(ord("A") + index): f"h{index}" for index in range(17)}
        self.assertTrue(headers_are_complete(headers, expected_columns=17))

    def test_merged_observations_fill_an_offscreen_column(self) -> None:
        from localpilot.header_observation import merge_header_observations

        first = {chr(ord("A") + index): f"h{index}" for index in range(16)}
        second = {"Q": "notes"}
        merged = merge_header_observations(first, second)
        self.assertEqual(merged["A"], "h0")
        self.assertEqual(merged["Q"], "notes")
        self.assertEqual(len([value for value in merged.values() if value]), 17)

    def test_complete_observation_retries_after_viewport_adjustment(self) -> None:
        from localpilot.header_observation import complete_header_observation

        state = {"viewport": False}

        def observe() -> dict[str, str]:
            headers = {chr(ord("A") + index): f"h{index}" for index in range(16)}
            if state["viewport"]:
                headers["Q"] = "notes"
            return headers

        def reveal() -> None:
            state["viewport"] = True

        headers = complete_header_observation(observe, reveal_offscreen=reveal)
        self.assertEqual(headers["Q"], "notes")
        self.assertEqual(len(headers), 17)

    def test_complete_observation_does_not_invent_a_missing_header(self) -> None:
        from localpilot.header_observation import complete_header_observation

        def observe() -> dict[str, str]:
            return {chr(ord("A") + index): f"h{index}" for index in range(16)}

        headers = complete_header_observation(observe, reveal_offscreen=lambda: None)
        self.assertNotIn("Q", headers)
        self.assertEqual(len([value for value in headers.values() if value]), 16)


if __name__ == "__main__":
    unittest.main()
