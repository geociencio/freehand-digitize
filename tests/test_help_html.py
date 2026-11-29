"""Tests for the generated offline help."""

from __future__ import annotations

import unittest
from pathlib import Path

HELP = Path(__file__).resolve().parent.parent / "help" / "index-en.html"
STEMS = ("add", "reshape", "difference", "clip", "split", "sampling", "help")


class TestHelpHtml(unittest.TestCase):
    """The offline guide embeds the packaged SVGs with relative paths."""

    def test_action_icons_are_present(self) -> None:
        html = HELP.read_text(encoding="utf-8")
        for stem in STEMS:
            with self.subTest(stem=stem):
                self.assertIn(f'src="../icons/light/{stem}.svg"', html)

    def test_no_source_relative_icon_paths(self) -> None:
        html = HELP.read_text(encoding="utf-8")
        self.assertNotIn('src="../../icons/', html)


if __name__ == "__main__":
    unittest.main()
