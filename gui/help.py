"""Open the bundled offline user guide."""

from __future__ import annotations

from pathlib import Path

from qgis.PyQt.QtCore import QUrl
from qgis.PyQt.QtGui import QDesktopServices

HELP_FALLBACK_URL = (
    "https://github.com/geociencio/freehand-digitize/blob/main/docs/user/USER_GUIDE.md"
)


def help_html_path() -> Path:
    """Return the packaged offline guide path.

    Returns:
        Path of ``help/index-en.html`` inside the plugin root, whether or not
        the file exists.
    """
    return Path(__file__).resolve().parent.parent / "help" / "index-en.html"


def open_help() -> bool:
    """Open the local guide; fall back to GitHub when it is unavailable.

    Returns:
        ``True`` when the local file was opened, ``False`` for the fallback.
    """
    path = help_html_path()
    if path.is_file() and QDesktopServices.openUrl(QUrl.fromLocalFile(str(path))):
        return True
    QDesktopServices.openUrl(QUrl(HELP_FALLBACK_URL))
    return False
