"""Integration tests for action-prefixed tooltips."""

from __future__ import annotations

import unittest

from tests.integration.qgis_env import ensure_qgis_app, requires_qgis


@requires_qgis
class TestActionTooltips(unittest.TestCase):
    """Every action tooltip starts with its action name."""

    @classmethod
    def setUpClass(cls) -> None:
        ensure_qgis_app()
        from freehand_digitize.gui import texts

        cls.texts = texts

    def test_tooltips_start_with_action(self) -> None:
        cases = (
            (self.texts.action_tooltip, "Add —"),
            (self.texts.reshape_action_tooltip, "Reshape —"),
            (self.texts.difference_action_tooltip, "Difference/cut —"),
            (self.texts.clip_action_tooltip, "Clip —"),
            (self.texts.split_action_tooltip, "Split —"),
            (self.texts.sampling_action_tooltip, "Sampling —"),
            (self.texts.help_action_tooltip, "Help/user guide —"),
            (self.texts.tolerance_tooltip, "Tolerance —"),
            (self.texts.tolerance_tooltip_geographic, "Tolerance —"),
        )
        for getter, prefix in cases:
            with self.subTest(getter=getter.__name__):
                self.assertTrue(getter().startswith(prefix), getter())


if __name__ == "__main__":
    unittest.main()
