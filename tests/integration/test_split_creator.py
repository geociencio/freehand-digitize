"""Integration tests for splitting a selected feature with a stroke."""

from __future__ import annotations

import unittest

from tests.integration.qgis_env import ensure_qgis_app, requires_qgis

SQUARE = [(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)]


@requires_qgis
class TestSplitCreator(unittest.TestCase):
    """Split requires one selection, preserves attributes and is one undo."""

    @classmethod
    def setUpClass(cls) -> None:
        ensure_qgis_app()
        from qgis.core import QgsFeature, QgsGeometry, QgsPointXY

        from freehand_digitize.gui.split_creator import SplitCreator
        from tests.integration.fakes import FakeIface, make_layer

        cls.QgsFeature = QgsFeature
        cls.QgsGeometry = QgsGeometry
        cls.QgsPointXY = QgsPointXY
        cls.SplitCreator = SplitCreator
        cls.FakeIface = FakeIface
        cls.make_layer = staticmethod(make_layer)

    def _line(self, points):
        return self.QgsGeometry.fromPolylineXY([self.QgsPointXY(x, y) for x, y in points])

    def _polygon(self, points):
        return self.QgsGeometry.fromPolygonXY([[self.QgsPointXY(x, y) for x, y in points]])

    def _add(self, layer, geometry, name="feature"):
        feature = self.QgsFeature(layer.fields())
        feature.setGeometry(geometry)
        feature.setAttribute(1, name)
        layer.dataProvider().addFeature(feature)
        layer.selectByIds([feature.id()])
        layer.startEditing()
        iface = self.FakeIface(layer=layer)
        self.addCleanup(iface.close)
        return feature.id(), iface

    def test_line_split(self) -> None:
        layer = self.make_layer("LineString")
        _, iface = self._add(layer, self._line([(0, 0), (10, 0)]))
        creator = self.SplitCreator(iface)
        self.assertTrue(creator.split(layer, self._line([(5, -2), (5, 2)])))
        self.assertEqual(len(list(layer.getFeatures())), 2)
        self.assertTrue(all(f["name"] == "feature" for f in layer.getFeatures()))

    def test_polygon_split(self) -> None:
        layer = self.make_layer("Polygon")
        _, iface = self._add(layer, self._polygon(SQUARE))
        creator = self.SplitCreator(iface)
        self.assertTrue(creator.split(layer, self._line([(5, -2), (5, 12)])))
        self.assertEqual(len(list(layer.getFeatures())), 2)

    def test_selection_is_required(self) -> None:
        layer = self.make_layer("Polygon")
        _, iface = self._add(layer, self._polygon(SQUARE))
        layer.removeSelection()
        creator = self.SplitCreator(iface)
        self.assertFalse(creator.split(layer, self._line([(5, -2), (5, 12)])))
        self.assertTrue(iface.messages.warnings)

    def test_stroke_miss_does_not_edit(self) -> None:
        layer = self.make_layer("LineString")
        _, iface = self._add(layer, self._line([(0, 0), (10, 0)]))
        count = len(list(layer.getFeatures()))
        creator = self.SplitCreator(iface)
        self.assertFalse(creator.split(layer, self._line([(5, 5), (5, 8)])))
        self.assertEqual(len(list(layer.getFeatures())), count)
        self.assertTrue(iface.messages.warnings)

    def test_split_is_one_undo(self) -> None:
        layer = self.make_layer("LineString")
        _, iface = self._add(layer, self._line([(0, 0), (10, 0)]))
        count = len(list(layer.getFeatures()))
        creator = self.SplitCreator(iface)
        self.assertTrue(creator.split(layer, self._line([(5, -2), (5, 2)])))
        layer.undoStack().undo()
        self.assertEqual(len(list(layer.getFeatures())), count)


if __name__ == "__main__":
    unittest.main()
