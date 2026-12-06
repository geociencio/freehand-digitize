# Freehand Digitize — Curated Working State

> Companion to the locally generated `AI_CONTEXT.md`. This file is tracked;
> generated context artifacts are not.

## Current state (2026-12-05)

- **2.1.0**: approved and public in the QGIS plugin repository.
- **2.2.0**: approved and public in the QGIS plugin repository; latest stable,
  10 downloads. GitHub Release: https://github.com/geociencio/freehand-digitize/releases/tag/v2.2.0
  - Clip (`target ∩ cutter`), Split, live length/area.
  - Offline Help (`help/index-en.html`), prefixed tooltips, theme-aware icons,
    guide icon table.
- **Tests**: 183 (70 unit + 113 integration); QGIS 3.28/4.2 and Docker/Qt5 green.
- **Tooling**: qgis-manage 0.18.1; qgis-plugin-analyzer 1.21.1.
- **Docs**: MkDocs Material 32 pages/locale + generated API; `make docs-site-check`.
- **Quality**: qgis-analyzer 1.21.1 / qgis-manage 0.18.1; Google docstrings;
  0 docstring findings; 7 LOW (4 GOD_OBJECT, 3 MAGIC_NUMBER).
- **AI context**: local-only; `make context`/`context-check`; no CI gate.
- **MkDocs/Zensical**: Material EOL May 2027; port deferred until i18n support.

## Architecture

- `core/` is QGIS/Qt-free: constants, geometry rules, measure, settings, stroke.
- `gui/` owns PyQGIS/Qt: tool, creators, dialogs, i18n, icons, help, overlay.
- `freehand_plugin.py` wires actions, toolbar, enablement and lifecycle.

## Invariants

- Store geometry in layer CRS via `toLayerCoordinates`.
- One user action = one undo command.
- Reject deleted layers with `is_layer_alive`/`sip.isdeleted`.
- Preserve target attributes; never modify the cutter.
- Toolbar order: Add, Reshape, Difference/cut, Clip, Split, Sampling, Tolerance,
  Help.
- One selected feature for Split; clip/split must keep the layer geometry type.

## Known traps

- `QgsGeometry.reshapeGeometry` can return Success without changing WKT.
- Edit-buffer FIDs can be negative/zero.
- `QgsWkbTypes`/Qt enums differ between Qt5 and Qt6; use `gui/qt_compat.py`.
- `mkdocs-static-i18n` is frozen; external `ai-ctx` ignores `context_docs`.

## Pending

1. Run manual tests for the corrected Help; decide whether to approve 2.2.1.
2. Start 2.3.0 planning (Backspace, smoothing, pause/resume, shortcuts, ring, part, overlap guard).
2. Native review of `pt_BR`, `fr`, `de`, `it`, `id`.
3. Publish MkDocs to GitHub Pages.
4. Start 2.3.0 (remaining roadmap).

## References

- `AGENTS.md` — canonical rules.
- `.agent-state/next_steps.md` — handover.
- `docs/maintainer/PLAN_V2_2_0_GEOMETRY_EDITING.md`.
- `docs/maintainer/PLAN_CODE_WALKTHROUGH_VAULT.md`.
- `docs/maintainer/AI_CONTEXT_CORE_REVIEW.md`.
- `docs/releases/notes/v2.2.0.md`.
