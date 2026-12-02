# Session 2026-12-02 — Release 2.2.0

## Scope

- Confirmed v2.1.0 approved and public in the QGIS plugin repository.
- Prepared and published **v2.2.0** on GitHub.
- Built the portal ZIP and validated it.

## Release state

- **Tag:** `v2.2.0`
- **GitHub Release:** <https://github.com/geociencio/freehand-digitize/releases/tag/v2.2.0>
- **Assets:** ZIP + SHA256
- **SHA256:** `730e1240eb2701aa309f9168393bd0a3ea685246f85d8d020fe868d267880173`
- **Version:** metadata/pyproject = 2.2.0
- **Portal:** upload/validation pending; latest stable is still 2.1.0.

## Gates

- 183 tests (70 unit + 113 integration).
- QGIS 4.2/Qt6, QGIS 3.28/Qt5 and Docker/Qt5.
- `make pre-release`, security (0 blocking), Qt6, release-note, ZIP and
  portal-check passed.
- Analyzer 1.21.1: 7 LOW, 0 errors; 184 docstring items, 0 findings.

## Packaging decision

The 2.2.0 ZIP ships **only `.qm` catalogs**, not `.ts`. The workflow and the
approved release plan require this. `.qgisignore` now excludes `i18n/*.ts`; the
2.1.0 ZIP had shipped `.ts`, so this is a deliberate packaging change.

## Commits

- `3c7a02b` — `chore(release): prepare v2.2.0`
- `e54c1ce` — `chore: record the 2.2.0 GitHub release`

## Pending

1. Upload `dist/freehand_digitize.2.2.0.zip` to the QGIS portal.
2. Wait for validation; if `Blocked`, fix and use 2.2.1.
3. Native translation review.
4. Publish MkDocs to GitHub Pages.
5. Start 2.3.0.
