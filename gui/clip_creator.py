"""Clip a target feature by another feature in the same layer."""

from __future__ import annotations

from typing import Any

from qgis.core import QgsGeometry, QgsMessageLog, QgsWkbTypes

from ..core.constants import LOG_TAG, PLUGIN_NAME
from .layer_utils import is_layer_alive
from .texts import (
    clip_applied_text,
    clip_edit_command_text,
    clip_empty_text,
    clip_rejected_text,
    clip_type_text,
    difference_invalid_text,
    difference_no_overlap_text,
    difference_same_feature_text,
    edit_mode_required_text,
    layer_gone_text,
)


class ClipCreator:
    """Replace the target geometry with ``target ∩ cutter``.

    Args:
        iface: QGIS interface used for messages and canvas refresh.
    """

    def __init__(self, iface: Any) -> None:
        """Create the ClipCreator collaborator.

        Args:
            iface: QGIS interface used for messages and canvas refresh.
        """
        self.iface = iface

    def apply(self, layer: Any, target_id: int, cutter_id: int) -> bool:
        """Update *target_id* with its intersection with *cutter_id*.

        Args:
            layer: Editable line or polygon layer that owns both features.
            target_id: Feature whose geometry is replaced.
            cutter_id: Feature used as the clipping mask; it is not modified.

        Returns:
            ``True`` when the target geometry was updated, ``False`` when
            validation rejected the operation.
        """
        if not is_layer_alive(layer):
            self._warn(layer_gone_text())
            return False
        if target_id == cutter_id:
            self._warn(difference_same_feature_text())
            return False
        if not layer.isEditable():
            self._warn(edit_mode_required_text(layer.name()))
            return False
        result = self._result(layer, target_id, cutter_id)
        if result is None:
            return False
        return self._write(layer, target_id, result)

    def _result(self, layer: Any, target_id: int, cutter_id: int) -> QgsGeometry | None:
        """Return the validated intersection or ``None`` after a warning."""
        features = self._features(layer, target_id, cutter_id)
        if features is None:
            return None
        target, cutter = features
        result = self._intersection(target.geometry(), cutter.geometry())
        if result is None:
            return None
        return self._validated_result(layer, result)

    def _features(self, layer: Any, target_id: int, cutter_id: int) -> tuple[Any, Any] | None:
        """Return valid, non-empty target/cutter features."""
        target = layer.getFeature(target_id)
        cutter = layer.getFeature(cutter_id)
        if (
            not target.isValid()
            or not cutter.isValid()
            or target.geometry().isEmpty()
            or cutter.geometry().isEmpty()
        ):
            self._warn(difference_invalid_text())
            return None
        return target, cutter

    def _intersection(self, target: QgsGeometry, cutter: QgsGeometry) -> QgsGeometry | None:
        """Return the intersection or warn for no-overlap/engine errors."""
        if not target.intersects(cutter):
            self._info(difference_no_overlap_text())
            return None
        try:
            result = target.intersection(cutter)
        except (RuntimeError, TypeError, ValueError) as exc:
            self._log(f"clip intersection failed: {exc}")
            self._warn(difference_invalid_text())
            return None
        if result is None or result.isEmpty():
            self._warn(clip_empty_text())
            return None
        return result

    def _validated_result(self, layer: Any, result: QgsGeometry) -> QgsGeometry | None:
        """Validate validity and layer geometry type."""
        if not result.isGeosValid():
            self._warn(difference_invalid_text())
            return None
        if QgsWkbTypes.geometryType(result.wkbType()) != layer.geometryType():
            self._warn(clip_type_text())
            return None
        return result

    def _write(self, layer: Any, target_id: int, result: QgsGeometry) -> bool:
        """Apply the intersection in one edit command."""
        layer.beginEditCommand(clip_edit_command_text())
        try:
            changed = layer.changeGeometry(target_id, result)
        except (RuntimeError, TypeError) as exc:
            self._log(f"clip changeGeometry failed: {exc}")
            changed = False
        if not changed:
            layer.destroyEditCommand()
            self._warn(clip_rejected_text(layer.name()))
            return False
        layer.endEditCommand()
        layer.triggerRepaint()
        self._refresh_canvas()
        self._info(clip_applied_text())
        return True

    def _refresh_canvas(self) -> None:
        """Repaint the map canvas."""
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
