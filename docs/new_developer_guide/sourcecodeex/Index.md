---
tags:
  - freehand-digitize
  - code-walkthrough
  - moc
aliases:
  - Freehand Digitize source code index
cssclass: freehand-moc
lang: en
documented_version: 2.2.0
---

# Freehand Digitize — Source Code Examples (MOC)

> [!abstract] Purpose
> One note per Python module, with entry-point context, flow, real signatures,
> contracts, edge cases and tests. Companion to the HTML new-developer guide.

## Start here

- [[root]] → [[freehand_plugin]] → [[gui_freehand_tool]] → [[gui_feature_creator]]
- For a small binary editor: [[gui_clip_creator]]
- For the Core/GUI boundary: [[core_package]] → [[core_stroke]] → [[gui_freehand_tool]]

## Module map

| Note | Path | Layer | Summary |
|---|---|---|---|
| [[root]] | `__init__.py` | Plugin | Exposes `classFactory(iface)`, the only symbol QGIS needs to instantiate the plugin. |
| [[freehand_plugin]] | `freehand_plugin.py` | Plugin | `FreehandDigitizePlugin` owns actions, toolbar order, enablement, pick/dialog flow and unload. |
| [[core_package]] | `core/__init__.py` | Core | Marks the QGIS/Qt-free business layer; intentionally has no re-exports. |
| [[core_constants]] | `core/constants.py` | Core | Plugin identity, logging tag and tolerance bounds shared by the GUI and tests. |
| [[core_geometry_rules]] | `core/geometry_rules.py` | Core | Pure predicates for supported layers, geometry kind, vertex minimums, tolerance and point conversion. |
| [[core_measure]] | `core/measure.py` | Core | Formats length and area values for the live overlay. |
| [[core_settings]] | `core/settings.py` | Core | `ToleranceStore`, `SamplingStore` and `SettingsBackend` isolate QgsSettings keys, defaults and legacy migration. |
| [[core_stroke]] | `core/stroke.py` | Core | `SamplingOptions` and `StrokeRecorder` decide which pointer positions become vertices. |
| [[gui_package]] | `gui/__init__.py` | GUI | Marks the QGIS/Qt layer; no re-exports. |
| [[gui_freehand_tool]] | `gui/freehand_tool.py` | GUI | The QgsMapTool that records strokes, draws the rubber band, snaps vertices, measures and emits layer-CRS geometry. |
| [[gui_feature_creator]] | `gui/feature_creator.py` | GUI | Simplifies, validates, applies provider defaults and inserts a created feature inside one undo command. |
| [[gui_geometry_factory]] | `gui/geometry_factory.py` | GUI | Converts recorded points into a QgsGeometry line or closed polygon. |
| [[gui_reshape_creator]] | `gui/reshape_creator.py` | GUI | Reshapes line/polygon geometries crossed by a stroke, optionally filtered by selection, in one undo. |
| [[gui_difference_creator]] | `gui/difference_creator.py` | GUI | Replaces the target with `target.difference(cutter)`; attributes stay, cutter untouched. |
| [[gui_clip_creator]] | `gui/clip_creator.py` | GUI | Replaces the target with `target.intersection(cutter)` and validates the result type. |
| [[gui_split_creator]] | `gui/split_creator.py` | GUI | Splits exactly one selected feature with a stroke, copies attributes and writes one undo command. |
| [[gui_difference_pick_tool]] | `gui/difference_pick_tool.py` | GUI | A two-click QgsMapTool that emits target, cutter, duplicate and cancel signals. |
| [[gui_difference_dialog]] | `gui/difference_dialog.py` | GUI | Lets the user confirm target and cutter IDs; `operation="clip"` changes the title only. |
| [[gui_sampling_dialog]] | `gui/sampling_dialog.py` | GUI | Edits the pixel/layer-unit sampling settings and writes them through SamplingStore. |
| [[gui_texts]] | `gui/texts.py` | GUI | All user-facing strings: actions, tooltips, dialogs, errors and warnings, with the `FreehandDigitize` translation context. |
| [[gui_i18n]] | `gui/i18n.py` | GUI | Finds and installs the best `.qm` for the current locale, with full-locale then language fallback. |
| [[gui_icons]] | `gui/icons.py` | GUI | Loads light/dark action SVGs based on palette lightness, with native QGIS fallback. |
| [[gui_help]] | `gui/help.py` | GUI | Opens the bundled `help/index-en.html`, falling back to the GitHub user guide. |
| [[gui_measure_overlay]] | `gui/measure_overlay.py` | GUI | A QgsMapCanvasItem that draws the live length/area text near the cursor. |
| [[gui_layer_utils]] | `gui/layer_utils.py` | GUI | `is_layer_alive` checks `sip.isdeleted` before QGIS calls. |
| [[gui_qt_compat]] | `gui/qt_compat.py` | GUI | Scoped Qt constants and dialog execution shared by Qt5/Qt6. |
| [[gui_cursor]] | `gui/cursor.py` | GUI | Builds the XPM pencil cursor with a cross-cursor fallback. |

## Reading paths

| Goal | Order |
|---|---|
| Create a feature | [[root]] → [[freehand_plugin]] → [[gui_freehand_tool]] → [[core_stroke]] → [[gui_geometry_factory]] → [[gui_feature_creator]] |
| Edit a geometry | [[gui_difference_pick_tool]] → [[gui_difference_dialog]] → [[gui_difference_creator]] → [[gui_clip_creator]] |
| Reshape / split | [[gui_reshape_creator]] / [[gui_split_creator]] → [[gui_layer_utils]] |
| UI strings and icons | [[gui_texts]] → [[gui_i18n]] → [[gui_icons]] |
| Safety and compatibility | [[gui_layer_utils]] → [[gui_qt_compat]] → [[freehand_plugin]] |

> [!tip] HTML reading view
> Open [index.html](index.html) for the offline, styled version of these notes.

## Conventions

- `Core` notes are QGIS/Qt-free.
- `GUI` notes own PyQt/PyQGIS.
- `Plugin` notes wire actions and lifecycle.
- Every note records `source_sha256`; regenerate/update it when the module changes.
- Notes are written for Obsidian: callouts and Mermaid diagrams.
- The HTML narrative is [index.html](../index.html); this folder is the source-level companion.

## Open in Obsidian

Open `docs/new_developer_guide/sourcecodeex` as a vault (or copy it into an
existing vault). Enable the **Mermaid** core plugin for the relationship
diagrams. Links intentionally stay inside this folder.
