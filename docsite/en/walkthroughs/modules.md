# Module walkthroughs

> [!abstract] File-by-file map
> The table below maps the 25 substantive modules to their responsibilities and
> the key methods to inspect. The generated [API](../reference/api.md) contains
> signatures and docstrings.

## Core

| Module | Responsibility | Start with |
| :--- | :--- | :--- |
| `core/constants.py` | Plugin name, log tag, tolerance bounds | constants |
| `core/geometry_rules.py` | Supported types, geometry kind, effective tolerance | `is_supported_geometry`, `effective_tolerance` |
| `core/measure.py` | Length/area formatting | `format_length`, `format_area` |
| `core/settings.py` | Tolerance and sampling persistence | `ToleranceStore`, `SamplingStore` |
| `core/stroke.py` | Vertex sampling and final point | `StrokeRecorder.add`, `add_final` |

## GUI

| Module | Responsibility | Start with |
| :--- | :--- | :--- |
| `gui/freehand_tool.py` | Press/move/release, snapping, rubber band, measurement | `canvasPressEvent`, `canvasMoveEvent`, `canvasReleaseEvent` |
| `gui/feature_creator.py` | Simplify, validate, form, insert | `FeatureCreator.create` |
| `gui/geometry_factory.py` | Points → line/polygon | `build_geometry` |
| `gui/reshape_creator.py` | Reshape features under a stroke | `ReshapeCreator` |
| `gui/difference_creator.py` | Target − cutter | `DifferenceCreator.apply` |
| `gui/clip_creator.py` | Target ∩ cutter | `ClipCreator.apply` |
| `gui/split_creator.py` | Split one selected feature | `SplitCreator.split` |
| `gui/difference_pick_tool.py` | Two-click target/cutter pick | `canvasPressEvent`, signal emits |
| `gui/difference_dialog.py` | Target/cutter selection and labels | `DifferenceDialog` |
| `gui/sampling_dialog.py` | Pixel/layer-unit sampling settings | `SamplingDialog` |
| `gui/cursor.py` | Pencil cursor and fallback | `build_pencil_cursor` |
| `gui/layer_utils.py` | Deleted-layer guard | `is_layer_alive` |
| `gui/qt_compat.py` | Qt5/Qt6 shims | constants and `exec_dialog` |
| `gui/texts.py` | Translatable UI strings | action/tooltips/dialog messages |
| `gui/i18n.py` | Catalog discovery and translator installation | `install_translations` |
| `gui/icons.py` | Light/dark action icons | `action_icon`, `is_dark_theme` |
| `gui/help.py` | Offline guide + GitHub fallback | `open_help`, `help_html_path` |
| `gui/measure_overlay.py` | Canvas label | `MeasureOverlay` |

## Plugin

| Module | Responsibility | Start with |
| :--- | :--- | :--- |
| `__init__.py` | QGIS `classFactory` | `classFactory` |
| `freehand_plugin.py` | Actions, toolbar order, enablement, lifecycle | `initGui`, `unload`, `_update_ui_state` |

## Reading order

1. `core/stroke.py` → `gui/freehand_tool.py`
2. `gui/geometry_factory.py` → `gui/feature_creator.py`
3. `gui/difference_*` → `gui/clip_creator.py` → `gui/split_creator.py`
4. `gui/texts.py` → `gui/i18n.py` → `gui/icons.py` → `gui/help.py`
5. `freehand_plugin.py` for wiring and lifecycle.
