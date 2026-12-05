# Session 2026-12-05 — 2.2.0 approved, lockfile and source-note design

## Scope

- Confirmed **2.2.0 approved** in the QGIS portal; it is latest stable.
- Fixed the `uv.lock` project version drift (2.1.0 → 2.2.0).
- Aligned the `sourcecodeex` HTML/CSS visual design with the primary
  `docs/new_developer_guide/index.html` guide.

## Release state

- **2.2.0**: approved, latest stable, 10 downloads at verification time.
- **GitHub Release:** <https://github.com/geociencio/freehand-digitize/releases/tag/v2.2.0>
- **ZIP SHA256:** `730e1240eb2701aa309f9168393bd0a3ea685246f85d8d020fe868d267880173`
- **2.1.0**: previous approved release.

## Changes

- `uv.lock`: project version now 2.2.0; `uv lock --check` green.
- `sourcecodeex/styles.css`: paper/wash palette, 280 px sidebar, guide type scale,
  aligned cards, badges, spacing and responsive/print rules.
- No content or link changes in the source notes.

## Verification

- 183 tests (70 unit + 113 integration).
- QGIS 4.2/Qt6, QGIS 3.28/Qt5 and Docker/Qt5 green.
- `forge project lint` and `forge metrics validate` green.
- `make docs-check`: 85 documents, links OK.
- No release blocker remains.

## Next

1. Write and approve the 2.3.0 plan before code.
2. Native translation review.
3. Publish MkDocs to GitHub Pages.
4. Optional `--check-types` baseline.
