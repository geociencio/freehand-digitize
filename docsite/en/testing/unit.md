# Unit tests

> [!abstract] No QGIS required
> `make test` runs pure tests and skips integration modules.

## Coverage

- `test_constants.py` — bounds and defaults.
- `test_geometry_rules.py` — supported types, kinds, tolerance.
- `test_measure.py` — length/area formatting.
- `test_settings.py` — stores, defaults and migration.
- `test_stroke.py` — sampling, duplicates and final point.
- `test_python_compat.py` — parses plugin modules with Python 3.9.
- `test_help_html.py`, `test_i18n_catalogs.py`, `test_metadata.py`,
  `test_release_notes.py` — repository/documentation invariants.

Run one module with the standard `unittest` command shown in the repository README.
