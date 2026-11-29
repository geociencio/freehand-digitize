"""Theme-aware action icons with native QGIS fallbacks."""

from __future__ import annotations

from pathlib import Path

from qgis.core import QgsApplication
from qgis.PyQt.QtGui import QIcon, QPalette

ICON_ROOT = Path(__file__).resolve().parent.parent / "icons"
DARK_LIGHTNESS_THRESHOLD = 128
ACTION_ICON_FALLBACKS = {
    "add": "mActionCaptureLine.svg",
    "reshape": "mActionReshape.svg",
    "difference": "mActionEditCut.svg",
    "clip": "mActionEditCut.svg",
    "split": "mActionSplitFeatures.svg",
    "sampling": "mActionOptions.svg",
    "help": "mActionHelpContents.svg",
}


def is_dark_theme() -> bool:
    """Return whether the active QGIS palette is dark."""
    color = QgsApplication.palette().color(QPalette.ColorRole.Window)
    return color.lightness() < DARK_LIGHTNESS_THRESHOLD


def icon_variant() -> str:
    """Return the icon folder for the active theme."""
    return "dark" if is_dark_theme() else "light"


def icon_path(stem: str, variant: str | None = None) -> Path:
    """Return the path of a themed icon."""
    return ICON_ROOT / (variant or icon_variant()) / f"{stem}.svg"


def action_icon(stem: str, fallback: str | None = None) -> QIcon:
    """Load a themed icon and fall back to the native QGIS icon."""
    icon = QIcon(str(icon_path(stem)))
    if not icon.isNull():
        return icon
    return QgsApplication.getThemeIcon(fallback or ACTION_ICON_FALLBACKS[stem])
