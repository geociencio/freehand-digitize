# `core/stroke.py`

> [!abstract] Sampling and final point
> `StrokeRecorder` decides which pointer positions become vertices.

## `add(layer_point, device_point)`

- Rejects duplicate points.
- Enforces the sampling threshold in pixels or layer units.
- Adds accepted points to the recorder.
- Returns whether a point was added.

## `add_final(layer_point, device_point)`

Bypasses the sampling threshold so a Ctrl-snapped last vertex is not lost. It
still rejects exact duplicates and respects the maximum point cap.

## Tests

`test_stroke.py` covers pixel/layer thresholds, duplicates, cap and final point.
