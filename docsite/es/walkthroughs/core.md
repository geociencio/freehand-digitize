# Recorrido del Core

> [!abstract] Python puro, sin QGIS
> `core/` contiene reglas y estado testeables sin QGIS.

| Módulo | Idea clave |
| :--- | :--- |
| `constants.py` | Identidad y límites de tolerancia |
| `geometry_rules.py` | Tipos soportados y tolerancia efectiva |
| `measure.py` | Formato de longitud/área |
| `settings.py` | Persistencia con QGIS settings |
| `stroke.py` | Muestreo de vértices |

## Invariantes

- Sin imports de Qt/PyQGIS.
- Valores planos de entrada y salida.
- Claves de ajustes estables.
- El muestreo no emite puntos consecutivos duplicados.

Tests: `tests/core/`.
