# Next Steps — Freehand Digitize 2.0.2

**Updated:** 2026-11-29
**Session:** start_2026-11-29

## ✅ Current state

- **Plugin 2.0.2** implemented with full `freehandEditing` parity plus freehand
  reshape, sampling, edit-session gating and feature difference: tolerance
  spinbox/persistence, geographic-CRS policy, pixel/layer-unit sampling, CTRL
  snapping, pencil cursor, layer-CRS geometry, attribute form, provider defaults,
  undo, validity prompt, layer enablement, secondary-release finish and ESC cancel.
- **2.0.1** fixes the editing-signal lifecycle; **2.0.2** guards the remaining
  deleted-layer paths in creators/tool/callbacks and is **kept by the user**.
- **Architecture**: `core/` (no QGIS/Qt) + `gui/` (PyQGIS) +
  `freehand_plugin.py` (wiring); Qt5/Qt6 shims in `gui/qt_compat.py`.
- **Tests**: 150 total — 61 unit (no QGIS) and 89 integration (incl. QGIS gate),
  green against both QGIS 4.2.2 (host, Qt6) and the QGIS container (Qt5);
  `make test` reports the integration layer as skipped when QGIS is absent.
- **QA gate fixed**: `test-qgis` auto-detects a QGIS Python (or uses
  `QGIS_PYTHON`) and fails with `REQUIRE_QGIS=1` if QGIS is missing.
- **QA**: ruff, flake8, mypy (core), qgis-analyzer (`--max-cc 10`),
  `qgis-manage validate --strict`, `package --repo-check`, `validate --zip`,
  `security --portal` (0 findings) and `pyqgis4-checker` (0 enum errors) green;
  CI/pre-commit/Docker/detect-secrets configured.
- **i18n**: English source UI with `es`, `pt_BR`, `fr`, `de`, `it`, `id`
  catalogs; locale loader, master data JSON, `make i18n-check` and catalog tests.
- **Release notes**: `docs/releases/notes/vX.Y.Z.md`, template, validator and
  `--notes-file` in the release workflow.
- **Stable QGIS tests**: `tests/run_integration.py` flushes Qt `DeferredDelete`
  before exit; no intermittent teardown abort.
- **Docs**: English README, CHANGELOG, metadata and user guide; architecture,
  style/commit/user-guide conventions, a development log and `make docs-check`;
  internal plan, parity report, development log and logging guide remain Spanish.
- **Agentic**: framework vendored in `.agent/`, state in `.agent-state/`,
  roles in `opencode.json`, config in `forge.toml`.

## 🧪 Verification commands

```bash
UV_CACHE_DIR=$PWD/.uvcache uv sync --frozen
make test
make test-qgis
make lint && make flake8 && make mypy
make analyzer
make agent-validate
make qgis-validate
make zip
```

## 📌 Remaining

1. **2.0.2 is approved and public** on the portal (15 downloads). The 2.1.0
   release gate is open.
2. **2.1.0 portal**: submitted; awaiting plugins.qgis.org approval. This is the
   gate for the 2.2.0 release.
3. **Help/user-guide action implemented** (unreleased 2.2.0), offline HTML
   with GitHub fallback; package includes `help/index-en.html`.
4. **v2.2.0 implemented** (unreleased): clip, split, live length/area,
   action-prefixed tooltips, theme-aware icons and the guide icon table; release
   only after 2.1.0 portal approval.
5. **MkDocs docs** built with 32 pages/locale; docstrings/API parameters complete;
   publish to GitHub Pages next.
6. **AI context** is local-only (`make context`); curated state at
   `.ai-context/current_state.md`; no CI gate.
6. **Feature roadmap approved**; no stage started. Stage 1 (Backspace) moves to
   2.2.0 after 2.1.0 portal approval.
7. **English i18n base + five catalogs implemented** (unreleased). Version stays
   2.0.2. **Gated:** 2.0.2 portal upload/approval; do not tag/publish 2.1.0
   until 2.0.2 is public in the portal.
8. **Versioned release notes implemented**: `docs/releases/notes/vX.Y.Z.md`,
   `make release-notes-check` and the release workflow now use `--notes-file`.
9. **P0 implemented**: terminal Ctrl snap, negative/zero FIDs, no-overlap
   difference and display labels; 157 tests.
10. **P1 implemented**: docs index/contribution files, CI hardening, `.ts`
   packaging and QGIS 3.28 verification (93/93).
11. 2.1.0 is released on GitHub; portal upload and native translation review remain.
12. Sync the remaining documentation drift (`FEATURE_PARITY`, `ARCHITECTURE_EN`,
   README, CHANGELOG, `pyproject.toml`).
13. Run the real QGIS 3.28 smoke test (or raise `qgisMinimumVersion`).
14. Optional: add `ai-context-core` and `make context` if the team wants the
   generated context bundle; `AI_CONTEXT.md` is curated manually for now.

## ▶️ How to resume

```bash
# from the repository root
/start-session
```

Then check the portal approval and, if continuing development, ask for Stage 1.

## 📎 Key files

- `AGENTS.md` — canonical agent rules.
- `docs/maintainer/FEATURE_PARITY.md` — upstream vs 2.0.0 matrix.
- `docs/maintainer/PLAN_FREEHAND_PARITY.md` — approved plan.
- `docs/maintainer/uv_modernization_guide.md` — uv/QA guide.
- `.agent-state/memory/AGENT_LESSONS.md` — QGIS/Qt/tooling traps.
