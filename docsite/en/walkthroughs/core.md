# Core walkthrough

> [!abstract] Pure Python, no QGIS
> `core/` holds rules and state that can be tested without QGIS.

| Module | Key idea |
| :--- | :--- |
| `constants.py` | Plugin identity and tolerance limits |
| `geometry_rules.py` | Supported types and effective tolerance |
| `measure.py` | Length/area formatting |
| `settings.py` | QGIS settings persistence |
| `stroke.py` | Vertex sampling |

## Invariants

- No Qt/PyQGIS imports.
- Plain values in, plain values out.
- Settings keys are stable and migration-safe.
- Sampling never emits duplicate consecutive points.

Tests: `tests/core/`.
