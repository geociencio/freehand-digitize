# `gui/freehand_tool.py`

> [!abstract] The map tool
> Records strokes, draws the rubber band, snaps and shows measurements.

## Events

- **Press**: validate layer/edit mode; start recorder and rubber band.
- **Move**: sample points; update the measure overlay.
- **Release**: `add_final`; build and emit the geometry.
- **Esc**: cancel or deactivate.

Modes: create, reshape and split. Geometry is always emitted in layer coordinates.

## Snapping

Ctrl snaps first/last vertices through the QGIS snapping engine. The layer is
captured at press; finishing never switches to another active layer.
