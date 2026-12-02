# Changelog

## [Unreleased]

## [2.2.0] - 2026-12-02

### Added

- Clip feature: intersect the target with a selected or mouse-picked cutter.
- Split a selected line/polygon with a stroke; attributes preserved, one undo.
- Live length/area overlay while drawing.
- Offline Help action opening the bundled `help/index-en.html`, with a GitHub
  fallback and toolbar/Help/Vector menu entries.
- Theme-aware icon set for all actions, with light/dark SVGs and native fallback.
- User guide action table with the real SVG icons.
- Bilingual MkDocs Material developer documentation (32 pages per language).
- Google-style `Args`/`Returns` docstrings validated by qgis-analyzer 1.21.
- `ai-context-core` 5.1.1 local-only context compilation (no CI gate).

### Changed

- Action tooltips now start with the action name (`Add — …`).
- Documentation now includes a source-code reading view in HTML and Obsidian.

## [2.1.0] - 2026-11-29

> Translation note: Spanish preserves the previous wording; the `pt_BR`, `fr`,
> `de`, `it` and `id` catalogs are initial community drafts. Native review is
> pending and feedback is welcome.

### Added

- English source UI with `es`, `pt_BR`, `fr`, `de`, `it` and `id` catalogs.
- Documentation index, contribution/security/support files and templates.
- Sample GeoJSON data and a real QGIS 3.28 CI job.

### Changed

- Action tooltips now start with the action name, e.g. `Add — …` or
  `Difference/cut — …`.

- English is now the UI source language; the Spanish catalog preserves the
  previous wording, and `pt_BR`, `fr`, `de`, `it` and `id` catalogs are included.
- Ship the six `.ts` catalogs alongside `.qm`; add sample data and verify QGIS
  3.28 in CI.
- Release gated until the 2.0.x portal submissions were resolved.

### Fixed

- Terminal Ctrl snapping now keeps the snapped last vertex even when the cursor
  stops before release.
- Feature difference accepts valid edit-buffer features with negative or zero
  FIDs.
- A non-overlapping cutter no longer creates an empty edit command.
- Difference labels prefer the layer display expression/field.



## [2.0.2] - 2026-11-21

### Fixed

- Residual `RuntimeError` paths when the target layer is deleted during
  creation, reshape, difference or a stroke: guards in `FeatureCreator`,
  `ReshapeCreator`, `FreehandTool` and the plugin completion callbacks.
- The operation is cancelled with a translated warning and no partial edit.

## [2.0.1] - 2026-11-21

### Fixed

- `RuntimeError: wrapped C/C++ object of type QgsVectorLayer has been deleted`
  when the active layer was removed: the plugin now uses `sip.isdeleted`, clears
  the stored reference before disconnecting signals, and reacts to the layer's
  `destroyed` signal.
- Plugin unload no longer fails after the active layer has been deleted.
- The difference pick tool is released if its layer is destroyed.

## [2.0.0] - 2026-11-19

Modern rewrite of the plugin with full functional parity with
[`freehandEditing`](https://github.com/vinayan/freehandEditing) and support for
QGIS 3.28–4.x (Qt5/Qt6).

### Added

- **Freehand reshape** of existing line/polygon features under the stroke, with an
  optional selection filter, multi-feature support and a single undo command.
- **Vertex sampling settings**: choose one vertex every N device pixels or N
  layer units, with separate per-unit distances and a geographic-CRS warning.
- **Feature difference**: subtract a selected or mouse-picked cutter from a target
  feature in one undo command (same layer; cutter untouched).
- Adjustable simplification tolerance (0–5, 3 decimals) in the digitize toolbar,
  persisted in `QgsSettings` with migration of the legacy
  `/freehandEdit/tolerance` key.
- `Ctrl` snapping of the first and last vertex using the QGIS snapping engine.
- Pencil cursor (XPM) with a cross-cursor fallback.
- QGIS attribute form, with click suppression while it is modal.
- Provider defaults through `QgsVectorLayerUtils.createFeature`.
- Edit commands (`beginEditCommand`/`endEditCommand`) so the feature can be
  undone as a single operation.
- Invalid-geometry prompt (“use it anyway?”).
- Action enabled only for editable line/polygon vector layers, synchronised with
  the active layer and with tool changes.
- `core/` (QGIS-free) and `gui/` (PyQGIS) architecture with PyQt5/PyQt6 shims.
- Agentic system (Agentic Forge), unit and integration tests, CI, pre-commit and
  `qgis-manage` packaging.
- Maintainer documentation: architecture, style guide, commit guidelines,
  development log and link checker (`make docs-check`).
- English user guide for features and workflows.
- Internationalization: `QCoreApplication.translate` integration, an English
  catalog (`i18n/freehand_digitize_en.ts/.qm`), locale detection with Qt
  fallback, and `make transup`/`make i18n-check`.

### Changed

- Create/reshape actions are enabled only while the active layer is in edit
  mode; stopping editing cancels an in-progress stroke. The plugin no longer
  starts edit sessions automatically.
- The stroke is stored in layer coordinates (`toLayerCoordinates`), not in the
  project CRS; the risk of geometries in the wrong CRS is removed.
- Stroke sampling uses device-pixel distance, not `mapUnitsPerPixel` over layer
  coordinates.
- The secondary button finishes the stroke (original behaviour) instead of
  cancelling it; `Esc` still cancels.
- Simplification is no longer fixed at 2 px: it uses the configured tolerance.
- Invalid geometries are no longer fixed silently: the user is asked.

### Fixed

- Features created in the project CRS when the layer used a different CRS.
- Missing provider defaults and attribute form.
- Missing undo command for the created feature.
- Action always enabled on point or non-editable layers.
- `QAction` imported in a non-portable way between PyQt5/PyQt6.

### Removed

- Dependency on the upstream PyQt4/QGIS 2 code; it is kept as a reference in
  `freehandEditing/` (excluded from the ZIP).
- `supportsQt6` in `metadata.txt` (deprecated with qgis-manage 0.17; QGIS 4
  Ready is marked with `qgisMaximumVersion >= 4.0`).

[Unreleased]: https://github.com/geociencio/freehand-digitize/compare/v2.2.0...HEAD
[2.2.0]: https://github.com/geociencio/freehand-digitize/compare/v2.1.0...v2.2.0
[2.1.0]: https://github.com/geociencio/freehand-digitize/compare/v2.0.2...v2.1.0
[2.0.2]: https://github.com/geociencio/freehand-digitize/compare/v2.0.1...v2.0.2
[2.0.1]: https://github.com/geociencio/freehand-digitize/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/geociencio/freehand-digitize/releases/tag/v2.0.0
