# QGIS/Qt traps

> [!warning] These are the expensive mistakes
> Most regressions come from CRS, edit-buffer IDs, stale layers and Qt enum
> differences.

## Coordinates

`QgsMapMouseEvent.mapPoint()` is in **project CRS**. Always convert:

```python
point = tool.toLayerCoordinates(layer, event.pos())
```

## Edit-buffer IDs

New features can have negative FIDs. `layer.getFeature(negative_id)` is valid.
Never reject an ID just because it is `< 0`.

## Deleted layers

Use `is_layer_alive(layer)` (checks `sip.isdeleted`) before any QGIS call. Clear
references after `destroyed`; do not call a deleted wrapper.

## Geometry operations

- `reshapeGeometry` can return `Success` without changing WKT; compare WKT.
- `splitGeometry` returns `(result, new_geometries, topological_points)`.
- Clip result type must match the layer geometry type.
- Difference/clip with no overlap should not create an empty undo command.

## Qt5/Qt6

Use `gui/qt_compat.py`: `QAction` location, mouse buttons, keys, cursors,
rubber-band enums and `QPalette.ColorRole.Window`. Never use flat enums in new
code; run `make qt6-check`.
