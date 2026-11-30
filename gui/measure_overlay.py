"""Small canvas overlay showing live length/area measurements."""

from __future__ import annotations

from typing import Any

from qgis.gui import QgsMapCanvasItem
from qgis.PyQt.QtCore import QPointF, QRectF
from qgis.PyQt.QtGui import QColor, QFont

from .qt_compat import ALIGN_LEFT


class MeasureOverlay(QgsMapCanvasItem):
    """Draw a measurement label near the cursor.

    Args:
        canvas: Map canvas the overlay item is attached to.
    """

    def __init__(self, canvas: Any) -> None:
        """Create the measurement overlay.

        Args:
            canvas: Map canvas that owns the canvas item.
        """
        super().__init__(canvas)
        self._text = ""
        self._position = QPointF()
        self.setZValue(1000)

    @property
    def text(self) -> str:
        """Return the current label text.

        Returns:
            The last value passed to :meth:`set_measure`, or an empty string
            when the label is hidden.
        """
        return self._text

    def set_measure(self, text: str, position: Any) -> None:
        """Update the label and its device position.

        Args:
            text: Measurement text to paint; an empty string hides the label.
            position: Device-space cursor position used to anchor the label.
        """
        self._text = text
        self._position = QPointF(position)
        self.update()

    def clear(self) -> None:
        """Hide the label."""
        self._text = ""
        self.update()

    def paint(self, painter: Any, option: Any, widget: Any = None) -> None:  # noqa: ARG002
        """Paint the label with a light background.

        Args:
            painter: QPainter used to draw the label.
            option: Style option supplied by Qt; unused by this item.
            widget: Optional target widget supplied by Qt; unused by this item.
        """
        if not self._text:
            return
        rect = QRectF(self._position.x() + 12, self._position.y() - 28, 180, 24)
        painter.setPen(QColor("#1f4e79"))
        painter.setBrush(QColor(255, 255, 255, 220))
        painter.drawRoundedRect(rect, 4, 4)
        painter.setFont(QFont("Sans Serif", 9))
        painter.drawText(rect.adjusted(5, 0, -5, 0), ALIGN_LEFT, self._text)

    def boundingRect(self) -> QRectF:  # noqa: N802 - Qt API name
        """Return a conservative bounding rectangle.

        Returns:
            The canvas rectangle that contains the label and its padding.
        """
        return QRectF(self._position.x() + 8, self._position.y() - 32, 190, 32)
