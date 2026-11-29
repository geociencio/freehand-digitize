"""Integration tests for the feature clip operation."""

from __future__ import annotations

import unittest

from tests.integration.qgis_env import ensure_qgis_app, requires_qgis

SQUARE_A = [(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)]
SQUARE_B = [(5, 0), (15, 0), (15, 10), (5, 10), (5, 0)]
SQUARE_FAR = [(20, 0), (30, 0), (30, 10), (20, 10), (20, 0)]


@requires_qgis
class TestClipCreator(unittest.TestCase):
    """Clip updates only the target, preserves attributes and undo."""

    @classmethod
    def setUpClass(cls) -> None:
        ensure_qgis_app()
        from qgis.core import QgsFeature, QgsGeometry, QgsPointXY
        from qgis.PyQt import sip
        from qgis.PyQt.QtCore import QObject

        from freehand_digitize.gui.clip_creator import ClipCreator
        from tests.integration.fakes import FakeIface, make_layer

        cls.QgsFeature = QgsFeature
        cls.QgsGeometry = QgsGeometry
        cls.QgsPointXY = QgsPointXY
        cls.QObject = QObject
        cls.sip = sip
        cls.ClipCreator = ClipCreator
        cls.FakeIface = FakeIface
        cls.make_layer = staticmethod(make_layer)

    def _add(self, layer, points, name="feature"):
        geometry = self.QgsGeometry.fromPolygonXY([[self.QgsPointXY(x, y) for x, y in points]])
        feature = self.QgsFeature(layer.fields())
        feature.setGeometry(geometry)
        feature.setAttribute(1, name)
        layer.dataProvider().addFeature(feature)
        return feature.id()

    def _layer(self, target, cutter):
        layer = self.make_layer("Polygon")
        target_id = self._add(layer, target, "target")
        cutter_id = self._add(layer, cutter, "cutter")
        layer.startEditing()
        iface = self.FakeIface(layer=layer)
        self.addCleanup(iface.close)
        return layer, iface, target_id, cutter_id

    def test_polygon_clip_updates_only_target(self) -> None:
        layer, iface, target_id, cutter_id = self._layer(SQUARE_A, SQUARE_B)
        original_cutter = layer.getFeature(cutter_id).geometry().asWkt()
        creator = self.ClipCreator(iface)
        self.assertTrue(creator.apply(layer, target_id, cutter_id))
        result = layer.getFeature(target_id).geometry()
        self.assertAlmostEqual(result.area(), 50.0, places=3)
        self.assertEqual(layer.getFeature(target_id)["name"], "target")
        self.assertEqual(layer.getFeature(cutter_id).geometry().asWkt(), original_cutter)

    def test_clip_is_one_undo(self) -> None:
        layer, iface, target_id, cutter_id = self._layer(SQUARE_A, SQUARE_B)
        original = layer.getFeature(target_id).geometry().asWkt()
        count = layer.undoStack().count()
        creator = self.ClipCreator(iface)
        self.assertTrue(creator.apply(layer, target_id, cutter_id))
        self.assertEqual(layer.undoStack().count(), count + 1)
        layer.undoStack().undo()
        self.assertEqual(layer.getFeature(target_id).geometry().asWkt(), original)

    def test_no_overlap_does_not_edit(self) -> None:
        layer, iface, target_id, cutter_id = self._layer(SQUARE_A, SQUARE_FAR)
        original = layer.getFeature(target_id).geometry().asWkt()
        count = layer.undoStack().count()
        creator = self.ClipCreator(iface)
        self.assertFalse(creator.apply(layer, target_id, cutter_id))
        self.assertEqual(layer.getFeature(target_id).geometry().asWkt(), original)
        self.assertEqual(layer.undoStack().count(), count)
        self.assertTrue(iface.messages.infos)

    def test_deleted_layer_is_rejected(self) -> None:
        doomed = self.QObject()
        iface = self.FakeIface()
        self.addCleanup(iface.close)
        self.sip.delete(doomed)
        self.assertFalse(self.ClipCreator(iface).apply(doomed, 1, 2))
        self.assertTrue(iface.messages.warnings)


if __name__ == "__main__":
    unittest.main()
