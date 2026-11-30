# Testing

> [!abstract] 183 tests
> 70 unitarios sin QGIS; 113 de integración con QGIS real.

## Suites

| Capa | Ruta | Requiere QGIS | Demuestra |
| :--- | :--- | :---: | :--- |
| Unitaria | `tests/core`, `tests/test_*` | No | reglas, trazo, ajustes, formato, HTML de ayuda |
| Integración | `tests/integration` | Sí | herramienta, creadores, diálogos, ciclo de vida, iconos, i18n |

## Comandos

```bash
make test          # solo unitarios
make test-qgis     # QGIS del host
make docker-test   # contenedor QGIS
make pre-release   # todas las puertas
```

## Entornos

- QGIS 4.2.2 / Qt6.
- QGIS 3.28 / Qt5 (Docker).
- `qgis/qgis:latest` / Qt5.

## Mapa de tests

| Área | Tests principales |
| :--- | :--- |
| Dibujo | `test_freehand_tool`, `test_geometry_factory`, `test_feature_creator` |
| Edición | `test_difference_creator`, `test_clip_creator`, `test_reshape_creator`, `test_split_creator` |
| UI | `test_difference_dialog`, `test_difference_pick_tool`, `test_sampling_dialog` |
| Ciclo de vida | `test_plugin`, `test_qgis_gate` |
| Documentación | `test_help_html`, `test_i18n_catalogs`, `test_text_tooltips` |

Los tests de integración crean capas en memoria y un `QgisInterface` falso; nunca
tocan el perfil del usuario.
