# `core/measure.py`

> [!abstract] Pure formatting
> The tool computes measurements; this module formats them.

- `format_length(value, unit)` switches to kilometres at 1000 m.
- `format_area(value, unit)` switches to hectares at 10,000 m².
- Other units are printed as-is with two decimals.

No QGIS import, so formatting is unit-tested. `MeasureOverlay` handles display and
positioning.
