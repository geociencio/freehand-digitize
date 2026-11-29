"""Integration tests for the theme-aware action icons."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tests.integration.qgis_env import ensure_qgis_app, requires_qgis


@requires_qgis
class TestThemeIcons(unittest.TestCase):
    """The icon loader picks light/dark variants and falls back safely."""

    @classmethod
    def setUpClass(cls) -> None:
        ensure_qgis_app()
        from freehand_digitize.gui import icons

        cls.icons = icons

    def test_all_variants_exist(self) -> None:
        for stem in self.icons.ACTION_ICON_FALLBACKS:
            for variant in ("light", "dark"):
                self.assertTrue(self.icons.icon_path(stem, variant).is_file())

    def test_variant_follows_theme(self) -> None:
        with patch("freehand_digitize.gui.icons.is_dark_theme", return_value=True):
            self.assertEqual(self.icons.icon_variant(), "dark")
        with patch("freehand_digitize.gui.icons.is_dark_theme", return_value=False):
            self.assertEqual(self.icons.icon_variant(), "light")

    def test_missing_variant_falls_back_to_native(self) -> None:
        with (
            tempfile.TemporaryDirectory() as temp,
            patch("freehand_digitize.gui.icons.ICON_ROOT", Path(temp)),
        ):
            icon = self.icons.action_icon("clip", "mActionEditCut.svg")
        self.assertFalse(icon.isNull())


if __name__ == "__main__":
    unittest.main()
