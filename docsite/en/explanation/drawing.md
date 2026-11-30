# Drawing pipeline

> [!abstract] Press → record → release
> `FreehandTool` records device and layer coordinates, draws a rubber band and
> emits a layer-CRS geometry on release.

## Flow

1. `canvasPressEvent` validates the active layer and edit session.
2. The first point is recorded with `toLayerCoordinates(layer, event.pos())`.
3. `StrokeRecorder.add` samples by pixel distance or layer units.
4. `canvasMoveEvent` adds sampled points and updates the live measurement.
5. `canvasReleaseEvent` calls `add_final`, so the last Ctrl-snapped point is kept.
6. `geometryFinished` is emitted with the geometry and captured layer.

## Feature creation

`FeatureCreator` simplifies, validates, opens the attribute form (when enabled),
applies provider defaults with `QgsVectorLayerUtils.createFeature` and inserts the
feature inside one edit command.

## Live measurements

`MeasureOverlay` shows length or area while drawing. It uses `QgsDistanceArea`
with the layer CRS and ellipsoid, and hides on finish/cancel.

## Snapping

Ctrl snaps the first and last vertex through the QGIS snapping engine. Selection
is captured before the stroke; disabling the tool cancels an active stroke.
