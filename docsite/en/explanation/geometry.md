# Geometry and CRS

> [!abstract] Store in layer coordinates
> Canvas coordinates are for display; layer coordinates are for storage.

## Type rules

- Supported layers: line and polygon.
- Polygon rings close automatically.
- Clip/split results must keep the layer geometry type.
- Invalid results are rejected; the user decides whether to keep an invalid
  created feature.

## CRS

`toLayerCoordinates(layer, event.pos())` handles on-the-fly reprojection. Live
measurements use `QgsDistanceArea` with the layer CRS and ellipsoid; geographic
layers use metres, projected layers use their map units.

## Tests

Geometry rules are unit-tested without QGIS; the tool and creators are tested with
memory layers in QGIS.
