# Session 2026-11-30 — Tooling updates

## Scope

- Upgraded `qgis-manage` 0.17.0 → **0.18.1**.
- Upgraded `qgis-plugin-analyzer` 1.20.0 → **1.21.1**.
- Switched the docstring gate to `qgis-manage docs validate`.
- Removed a temporary package that had been accidentally committed.

## Results

- `qgis-manage 0.18.1` validates and packages correctly.
  - 0.18.0 added `docs validate` and requires analyzer ≥1.20.
  - 0.18.1 is a documentation-only patch.
- `qgis-plugin-analyzer 1.21.1`:
  - 1.21.0 added type checks, baselines, `# noqa: DOCSTRING_*`, yields/asserts.
  - 1.21.1 fixed null normalization in baselines.
  - Default gate remains clean: 184 public items, 0 findings.
  - `--check-types` is opt-in and deferred: 15 errors / 191 warnings, mostly
    `gui/texts.py` type docs.
- Full analyzer remains at **7 LOW, 0 errors**.
- `make pre-release` and `package --repo-check` green.
- `.tmp-package` removed from Git; temp patterns ignored.

## State

- 2.1.0 GitHub release published; portal awaiting approval.
- 2.2.0 implemented, unreleased; 183 tests.
- MkDocs 32 pages/locale; ai-context local-only.

## Pending

1. 2.1.0 portal approval.
2. 2.2.0 release.
3. Native translation review.
4. Publish MkDocs to GitHub Pages.
5. Optional: adopt `--check-types` with a baseline after a dedicated pass.
