# Tests unitarios

> [!abstract] Sin QGIS
> `make test` ejecuta tests puros y omite los de integración.

## Cobertura

- `test_constants.py` — límites y defaults.
- `test_geometry_rules.py` — tipos, kinds y tolerancia.
- `test_measure.py` — formato de longitud/área.
- `test_settings.py` — stores, defaults y migración.
- `test_stroke.py` — muestreo, duplicados y punto final.
- `test_python_compat.py` — parsea módulos con Python 3.9.
- `test_help_html.py`, `test_i18n_catalogs.py`, `test_metadata.py`,
  `test_release_notes.py` — invariantes de repositorio/documentación.

Ejecuta un módulo con el comando `unittest` del README.
