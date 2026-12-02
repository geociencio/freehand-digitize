# Next Steps — 2.2.0 release

**Updated:** 2026-12-02
**Session:** release_2_2_0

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
- **Current version**: `metadata.txt`/`pyproject.toml` 2.2.0.
- **Release artifact**: `dist/freehand_digitize.2.2.0.zip`; SHA256
  `730e1240eb2701aa309f9168393bd0a3ea685246f85d8d020fe868d267880173`.

## 🚧 Remaining

**Portal upload of 2.2.0 and validation.** The release gate from 2.1.0 is closed.

## 📌 Next actions

1. Upload the 2.2.0 ZIP to <https://plugins.qgis.org/plugins/freehand_digitize/>.
2. Wait for portal validation; if `Blocked`, fix and use 2.2.1.
3. Native translation review; keep the initial-catalogs disclaimer.
4. Publish MkDocs to GitHub Pages.
5. Optional: adopt `docs validate --check-types` with a baseline after a
   dedicated docstring-type pass.
6. Start 2.3.0: Backspace, vertex counter, smoothing, pause/resume, shortcuts,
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
