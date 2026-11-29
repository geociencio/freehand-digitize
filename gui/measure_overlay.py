"""Small canvas overlay showing live length/area measurements."""

from __future__ import annotations

from typing import Any

from qgis.gui import QgsMapCanvasItem
from qgis.PyQt.QtCore import QPointF, QRectF, Qt
from qgis.PyQt.QtGui import QColor, QFont

try:
    ALIGN_LEFT = Qt.AlignmentFlag.AlignLeft
except AttributeError:  # pragma: no cover - PyQt5
    ALIGN_LEFT = Qt.AlignLeft


class MeasureOverlay(QgsMapCanvasItem):
    """Draw a measurement label near the cursor."""

    def __init__(self, canvas: Any) -> None:
        super().__init__(canvas)
        self._text = ""
        self._position = QPointF()
        self.setZValue(1000)

    @property
    def text(self) -> str:
        """Return the current label text."""
        return self._text

    def set_measure(self, text: str, position: Any) -> None:
        """Update the label and its device position."""
        self._text = text
        self._position = QPointF(position)
        self.update()

    def clear(self) -> None:
        """Hide the label."""
        self._text = ""
        self.update()

    def paint(self, painter: Any, option: Any, widget: Any = None) -> None:  # noqa: ARG002
        """Paint the label with a light background."""
        if not self._text:
            return
        rect = QRectF(self._position.x() + 12, self._position.y() - 28, 180, 24)
        painter.setPen(QColor("#1f4e79"))
        painter.setBrush(QColor(255, 255, 255, 220))
        painter.drawRoundedRect(rect, 4, 4)
        painter.setFont(QFont("Sans Serif", 9))
        painter.drawText(rect.adjusted(5, 0, -5, 0), ALIGN_LEFT, self._text)

    def boundingRect(self) -> QRectF:  # noqa: N802 - Qt API name
        """Return a conservative bounding rectangle."""
        return QRectF(self._position.x() + 8, self._position.y() - 32, 190, 32)
