# `core/geometry_rules.py`

> [!abstract] Which layers and tolerances are valid
> Pure predicates used by the plugin and creators.

- `is_supported_geometry(layer)` accepts editable line/polygon layers.
- `geometry_kind()` maps QGIS geometry types to `KIND_LINE`/`KIND_POLYGON`.
- `effective_tolerance()` returns 0 for geographic CRS; otherwise the stored
  tolerance.
- `has_enough_points()` protects line/polygon construction.

No QGIS import: the GUI passes integers/enums, so unit tests run everywhere.
