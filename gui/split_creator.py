"""Split one selected line or polygon with a drawn stroke."""

from __future__ import annotations

from typing import Any

from qgis.core import (
    Qgis,
    QgsFeature,
    QgsMessageLog,
    QgsVectorLayerUtils,
)

from ..core.constants import LOG_TAG, PLUGIN_NAME
from .layer_utils import is_layer_alive
from .texts import (
    edit_mode_required_text,
    layer_gone_text,
    split_applied_text,
    split_edit_command_text,
    split_no_result_text,
    split_select_one_text,
)


class SplitCreator:
    """Split exactly one selected feature at a stroke.

    Args:
        iface: QGIS interface used for messages and canvas refresh.
    """

    def __init__(self, iface: Any) -> None:
        """Create the SplitCreator collaborator.

        Args:
            iface: QGIS interface used for messages and canvas refresh.
        """
        self.iface = iface

    def split(self, layer: Any, stroke_geometry: Any) -> bool:
        """Split the selected feature and return whether it changed.

        Args:
            layer: Editable line or polygon layer with exactly one selected
                feature.
            stroke_geometry: Line geometry in layer coordinates used as the
                cutting line.

        Returns:
            ``True`` when the original geometry was updated and the new parts
            were added; ``False`` otherwise.
        """
        if not is_layer_alive(layer):
            self._warn(layer_gone_text())
            return False
        if not layer.isEditable():
            self._warn(edit_mode_required_text(layer.name()))
            return False
        selected = layer.selectedFeatureIds()
        if len(selected) != 1:
            self._warn(split_select_one_text())
            return False
        feature = layer.getFeature(selected[0])
        if not feature.isValid() or feature.geometry().isEmpty():
            self._warn(split_no_result_text())
            return False
        points = stroke_geometry.asPolyline()
        if len(points) < 2:
            self._warn(split_no_result_text())
            return False
        geometry = feature.geometry()
        result, parts, _ = geometry.splitGeometry(points, True)
        if result != Qgis.GeometryOperationResult.Success or not parts:
            self._warn(split_no_result_text())
            return False
        return self._write(layer, feature, geometry, parts)

    def _write(self, layer: Any, feature: QgsFeature, geometry: Any, parts: list[Any]) -> bool:
        """Update the original and add the new parts in one undo command."""
        layer.beginEditCommand(split_edit_command_text())
        try:
            if not layer.changeGeometry(feature.id(), geometry):
                layer.destroyEditCommand()
                self._warn(split_no_result_text())
                return False
            for part in parts:
                added = QgsVectorLayerUtils.createFeature(layer, geometry=part)
                added.setAttributes(feature.attributes())
                if not layer.addFeature(added):
                    layer.destroyEditCommand()
                    self._warn(split_no_result_text())
                    return False
            layer.endEditCommand()
        except (RuntimeError, TypeError, ValueError) as exc:
            self._log(f"split failed: {exc}")
            layer.destroyEditCommand()
            self._warn(split_no_result_text())
            return False
        layer.triggerRepaint()
        self._refresh_canvas()
        self._info(split_applied_text())
        return True

    def _refresh_canvas(self) -> None:
        """Repaint the canvas."""
        try:
            self.iface.mapCanvas().refresh()
        except (AttributeError, RuntimeError):
            pass

    def _warn(self, message: str) -> None:
        """Show a warning."""
        self._log(message)
        try:
            self.iface.messageBar().pushWarning(PLUGIN_NAME, message)
        except (AttributeError, RuntimeError):
            pass

    def _info(self, message: str) -> None:
        """Show an information message."""
        try:
            self.iface.messageBar().pushInfo(PLUGIN_NAME, message)
        except (AttributeError, RuntimeError):
            pass

    @staticmethod
    def _log(message: str) -> None:
        """Write to the QGIS log."""
        QgsMessageLog.logMessage(str(message), LOG_TAG)
