# Next Steps — 2.2.0 release

**Updated:** 2026-11-29
**Session:** tooling_updates

## ✅ Current state

- **2.1.0**: approved and public in the QGIS plugin repository.
- **2.2.0**: GitHub Release/tag published (https://github.com/geociencio/freehand-digitize/releases/tag/v2.2.0); portal upload pending.
- **Tests**: 183 total (70 unit + 113 integration), green on QGIS 4.2/Qt6,
  QGIS 3.28/Qt5 and Docker/Qt5.
- **Docs**: MkDocs Material, 32 pages per locale + generated API; build strict green.
- **Quality**: qgis-analyzer 1.21.1 / qgis-manage 0.18.1; 184 public items,
  0 docstring findings; 7 LOW (4 GOD_OBJECT, 3 MAGIC_NUMBER).
- **Types**: `--check-types` is opt-in and deferred (15 errors / 191 warnings).
- **AI context**: local-only; generated artifacts ignored; no CI gate.
- **Current version**: `metadata.txt`/`pyproject.toml` still 2.1.0.

## 🚧 Remaining

**Portal upload of 2.2.0 and validation.** The release gate from 2.1.0 is closed.

## 📌 Next actions

1. Upload the 2.2.0 ZIP to <https://plugins.qgis.org/plugins/freehand_digitize/>.
2. 2.2.0 preparation (done):
   - bump `metadata.txt`, `pyproject.toml`, metadata tests;
   - move `[Unreleased]` to `[2.2.0] - 2026-11-29`;
   - create `docs/releases/notes/v2.2.0.md`.
3. Run `make pre-release`, `make zip`, `make security-scan`, `make qt6-check`.
4. Tag `v2.2.0` and GitHub Release: done.
5. Upload the ZIP to the portal; wait for validation and record the result.
5. Native translation review; keep the initial-catalogs disclaimer.
6. Publish MkDocs to GitHub Pages.
7. Optional: adopt `docs validate --check-types` with a baseline after a
   dedicated docstring-type pass.
8. Start 2.3.0: Backspace, vertex counter, smoothing, pause/resume, shortcuts,
   ring, part and overlap guard.

## 🧪 Resume commands

```bash
UV_CACHE_DIR=$PWD/.uvcache uv sync --frozen
make test
make test-qgis
make pre-release
make docs-site-check
make context
```

## 📎 Key files

- `AGENTS.md` — rules.
- `.ai-context/current_state.md` — curated state.
- `docs/maintainer/PLAN_V2_2_0_GEOMETRY_EDITING.md` — 2.2.0 implementation.
- `docs/maintainer/PLAN_CODE_WALKTHROUGH_VAULT.md` — docs site.
- `docs/maintainer/AI_CONTEXT_CORE_REVIEW.md` — local-only decision.
- `docs/releases/notes/v2.1.0.md` — released note.
