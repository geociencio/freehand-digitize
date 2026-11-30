# Recorrido por módulos

> [!abstract] Mapa archivo por archivo
> La tabla relaciona los 25 módulos sustantivos con su responsabilidad y los
> métodos clave. La [API](../reference/api.md) generada contiene firmas y docstrings.

## Core

| Módulo | Responsabilidad | Empezar por |
| :--- | :--- | :--- |
| `core/constants.py` | Nombre, log, límites de tolerancia | constantes |
| `core/geometry_rules.py` | Tipos soportados, tipo geométrico, tolerancia efectiva | `is_supported_geometry`, `effective_tolerance` |
| `core/measure.py` | Formato de longitud/área | `format_length`, `format_area` |
| `core/settings.py` | Persistencia de tolerancia y muestreo | `ToleranceStore`, `SamplingStore` |
| `core/stroke.py` | Muestreo de vértices y punto final | `StrokeRecorder.add`, `add_final` |

## GUI

| Módulo | Responsabilidad | Empezar por |
| :--- | :--- | :--- |
| `gui/freehand_tool.py` | Pulsar/mover/soltar, snapping, banda, medida | `canvasPressEvent`, `canvasMoveEvent`, `canvasReleaseEvent` |
| `gui/feature_creator.py` | Simplificar, validar, formulario, insertar | `FeatureCreator.create` |
| `gui/geometry_factory.py` | Puntos → línea/polígono | `build_geometry` |
| `gui/reshape_creator.py` | Reformar entidades bajo un trazo | `ReshapeCreator` |
| `gui/difference_creator.py` | Target − cutter | `DifferenceCreator.apply` |
| `gui/clip_creator.py` | Target ∩ cutter | `ClipCreator.apply` |
| `gui/split_creator.py` | Dividir una entidad seleccionada | `SplitCreator.split` |
| `gui/difference_pick_tool.py` | Selección target/cutter con dos clics | `canvasPressEvent`, señales |
| `gui/difference_dialog.py` | Selección y etiquetas target/cutter | `DifferenceDialog` |
| `gui/sampling_dialog.py` | Ajustes de muestreo | `SamplingDialog` |
| `gui/cursor.py` | Cursor lápiz y fallback | `build_pencil_cursor` |
| `gui/layer_utils.py` | Guardia de capa borrada | `is_layer_alive` |
| `gui/qt_compat.py` | Compatibilidad Qt5/Qt6 | constantes y `exec_dialog` |
| `gui/texts.py` | Textos traducibles | acciones/tooltips/diálogos |
| `gui/i18n.py` | Catálogos y traductor | `install_translations` |
| `gui/icons.py` | Iconos claro/oscuro | `action_icon`, `is_dark_theme` |
| `gui/help.py` | Guía offline + fallback | `open_help`, `help_html_path` |
| `gui/measure_overlay.py` | Etiqueta en el canvas | `MeasureOverlay` |

## Plugin

| Módulo | Responsabilidad | Empezar por |
| :--- | :--- | :--- |
| `__init__.py` | `classFactory` de QGIS | `classFactory` |
| `freehand_plugin.py` | Acciones, toolbar, habilitación, ciclo de vida | `initGui`, `unload`, `_update_ui_state` |

## Orden de lectura

1. `core/stroke.py` → `gui/freehand_tool.py`
2. `gui/geometry_factory.py` → `gui/feature_creator.py`
3. `gui/difference_*` → `gui/clip_creator.py` → `gui/split_creator.py`
4. `gui/texts.py` → `gui/i18n.py` → `gui/icons.py` → `gui/help.py`
5. `freehand_plugin.py` para el cableado y el ciclo de vida.
