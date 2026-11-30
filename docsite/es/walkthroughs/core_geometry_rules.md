# `core/geometry_rules.py`

> [!abstract] Qué capas y tolerancias son válidas
> Predicados puros usados por el plugin y los creadores.

- `is_supported_geometry(layer)` acepta capas editables de línea/polígono.
- `geometry_kind()` mapea tipos QGIS a `KIND_LINE`/`KIND_POLYGON`.
- `effective_tolerance()` devuelve 0 en CRS geográfico.
- `has_enough_points()` protege la construcción.

Sin imports QGIS: la GUI pasa enteros/enums y los tests corren sin QGIS.
