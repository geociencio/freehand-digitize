# Freehand Digitize — Working Context

> Session bundle for AI agents. Canonical rules live in
> [`AGENTS.md`](AGENTS.md); this file summarizes the current state and is reset
> at the start of each session.

## What this plugin is

A QGIS plugin that restores the freehand line/polygon digitizing features of the
classic [`freehandEditing`](https://github.com/vinayan/freehandEditing) plugin
for **QGIS 3.28–4.x** (Qt5/Qt6), without external Python dependencies.

## Current state (2026-11-29)

- Version **2.1.0** on GitHub; portal 2.1.0 submitted, awaiting approval.
- 2.2.0 implemented but unreleased: Clip, Split, live measurements, offline help,
  action-prefixed tooltips, theme-aware icons and the bilingual MkDocs docs.
- 2.0.1 fixes the deleted-layer `RuntimeError` with `sip.isdeleted` and the
  layer `destroyed` signal.
- Feature parity restored: tolerance spinbox + persistence, geographic-CRS
  policy, CTRL snapping (first/last vertex), pencil cursor, layer-CRS geometry,
  attribute form, provider defaults, undo command, invalid-geometry prompt,
  layer enablement, secondary-button finish, ESC cancel.
- Freehand reshape (new in 2.0.0): a stroke reshapes the geometries under it;
  a selection filters the targets; one undo command per operation.
- Sampling settings: pixels or layer units (metres/degrees), separate per-unit
  distances, geographic-CRS warning; the tool recovers the options at press.
- Edit-session gating: create/reshape are enabled only while the layer is in
  edit mode; stopping editing cancels the stroke and deactivates the tool.
- Feature difference: subtract a selected or mouse-picked cutter from a target;
  same-layer only, cutter untouched, one undo; empty/invalid results rejected.
- Tests: **183** (70 unit + 113 integration), green on QGIS 3.28/4.2 and Docker.
- Docs: 32 pages/locale + generated API; qgis-analyzer 1.20 `docs validate` has
  no findings.
- QA: `pyproject.toml`/`uv.lock`, Makefile, ruff, flake8, mypy, analyzer,
  qgis-manage, pre-commit, CI, Docker, detect-secrets baseline.
- Agentic system: Agentic Forge vendored in `.agent/`, project state in
  `.agent-state/`, roles in `opencode.json`, config in `forge.toml`.
- Docs: `docs/user/USER_GUIDE.md`, `docs/ARCHITECTURE_EN.md`,
  `docs/maintainer/PLAN_FREEHAND_PARITY.md`,
  `docs/maintainer/FEATURE_PARITY.md`,
  `docs/maintainer/uv_modernization_guide.md`, the maintainer style/commit/
  logging/user-guide conventions and `docs/maintenance/DEVELOPMENT_LOG.md`.
- `make docs-check` validates relative Markdown links (script:
  `scripts/check_docs.py`).

## Architecture

```
core/     pure Python: constants, geometry rules, stroke sampling, settings
gui/      PyQGIS/Qt: freehand tool, creators, sampling dialog, cursor, geometry factory, compat
freehand_plugin.py   wiring: action, spinbox, signals, lifecycle
```

- `core/` has no QGIS/Qt imports.
- `core/settings.py` stores tolerance and sampling options; `core/stroke.py`
  implements pixel/layer thinning.
- `gui/difference_creator.py` applies `QgsGeometry.difference`; the dialog and
  pick tool choose the target/cutter.
- `gui/qt_compat.py` centralizes PyQt5/PyQt6 and QGIS enum differences.
- The tool captures the layer at press time and emits
  `geometryFinished(geometry, layer)`; `FeatureCreator` persists the feature and
  `ReshapeCreator` modifies the features under a reshape stroke.

## Commands

```bash
uv sync --frozen
make test            # unit (no QGIS)
make test-qgis       # integration (host QGIS)
make pre-release     # all blocking gates
make zip             # package + validate ZIP
```

## Decisions

- **English UI source + six catalogs** (`es`, `pt_BR`, `fr`, `de`, `it`, `id`);
  README, CHANGELOG, user guide and code/docs are English; internal plans,
  parity reports and logs may stay Spanish. The analyzer `MISSING_I18N` rule stays disabled because catalogs are
  maintained through `make transup`/`make i18n-check`.
- **Edit-session gating**: create/reshape require an active edit session; the
  plugin never calls `startEditing()` and deactivates on `editingStopped`.
- **Lines allow 2 points**; polygons require 3 distinct points before closing.
- **Reshape target**: features under the stroke; a selection restricts the set;
  the raw stroke is used (no tolerance) and the operation is one undo command.
- **Sampling**: pixels (default 1.5) or layer units (separate distances);
  geographic CRS warns that degrees are latitude-dependent.
- **Difference**: same-layer target/cutter only; the target is updated, the
  cutter is not, and empty/invalid results leave the target unchanged.
- **`supportsQt6` is not used**: deprecated by qgis-manage 0.17; QGIS 4 Ready is
  `qgisMaximumVersion = 4.99`.
- Repository: <https://github.com/geociencio/freehand-digitize>; metadata URLs point there.

## Release

- Tag `v2.0.2` created and pushed; GitHub Release published with the ZIP and
  SHA256 assets.
- 2.0.0 ZIP is **approved and public** on plugins.qgis.org (plugin ID 7091).
- 2.0.1 ZIP is approved and public (103 downloads).
- 2.0.2 ZIP is **approved and public** on the portal (15 downloads).
- 2.1.0 tag and GitHub Release are published; ZIP is built/validated and
  deployed locally. **Uploaded to the portal; awaiting approval.**
- 2.1.0 catalogs are initial translations; native review is pending.

## Pending

- Await 2.1.0 portal approval (2.2.0 release gate); native translation review remains open.
- Offline Help action is implemented for 2.2.0 (unreleased): toolbar, Help menu,
  Vector menu, bundled `help/index-en.html`, GitHub fallback. Package verified
  with `help/index-en.html`; no version bump.
- 2.2.0 clip, split, live length/area, action-prefixed tooltips, theme-aware
  icons and the guide icon table are implemented unreleased; 2.3.0 contains the
  remaining roadmap features.
- A bilingual MkDocs Material developer docs site (32 pages/locale + API)
  builds; public APIs now use Google-style Args/Returns docstrings. Publishing to
  GitHub Pages remains.
- Optional: real QGIS 3.28 smoke test (the ZIP declares 3.28).
- Roadmap approved; no stage started. On request, Stage 1 is
  Backspace-to-remove-vertex for 2.1.0.
- QA gate fixed: `test-qgis` auto-detects/uses `QGIS_PYTHON` and fails if QGIS
  is unavailable (`REQUIRE_QGIS=1`).
- English i18n base + `es`/`pt_BR`/`fr`/`de`/`it`/`id` catalogs implemented
  (unreleased); version stays 2.0.2 and release is gated until 2.0.2 is public
  in the portal.
- Versioned release notes implemented under `docs/releases/notes/`; the release
  workflow uses `--notes-file` and `make release-notes-check`.
- QGIS integration tests use `tests/run_integration.py`, which flushes Qt
  `DeferredDelete` objects before exit to avoid intermittent teardown aborts.
- P0 snapping/pick fixes are implemented unreleased: terminal Ctrl snap,
  negative/zero FIDs, no-overlap difference and display labels; 157 tests.
- P1 docs/CI/packaging hardening is implemented; QGIS 3.28 passes 93/93 and
  `.ts` catalogs are in the ZIP.

- AI context: 5.1.1 makes `context --check` non-writing and tamper-aware. Caveats/fixes: [AI_CONTEXT_CORE_REVIEW.md](../docs/maintainer/AI_CONTEXT_CORE_REVIEW.md).
