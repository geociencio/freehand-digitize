# Session 2026-12-06 — Help corrected, 2.2.1 on hold

## Scope

- Started the session after 2.2.0 approval.
- Corrected the user guide and offline Help version metadata.
- Prepared the 2.2.1 release plan; the user requested manual testing first, so
  no version bump or release was executed.
- Reviewed the current Ctrl snapping flow and the tracing options.

## Changes

- `docs/user/USER_GUIDE.md`: `Version 2.2.0 | Last Updated: 2026-12-02`.
- `docs/maintainer/DOCS_STYLE_GUIDE.md`: 2.2.0.
- Developer guide and source notes no longer say “unreleased”.
- `help/index-en.html` regenerated; `make help-html-check` green.
- Roadmap rows for 2.2.0 marked as released.
- Added `docs/maintainer/PLAN_RELEASE_2_2_1.md` with status **ON HOLD**.

## State

- **2.2.0**: approved, latest stable, GitHub Release published.
- **2.2.1**: not started; plan on hold pending manual tests.
- **Version**: metadata/pyproject still 2.2.0.
- **Help**: corrected in the repository; the public 2.2.0 ZIP is immutable and
  still contains the old Help.
- **Snapping**: Ctrl-only, first and last vertex, using QGIS snapping.
- **Tracing**: not implemented; native QGIS tracing is available.

## Verification

- 183 tests; 113 integration.
- `make docs-check`: 87 documents.
- `make help-html-check`: current.
- Metrics consistent.

## Pending

1. Manual tests of the corrected Help and the five editing actions.
2. Decide whether to approve 2.2.1.
3. Write and approve the 2.3.0 plan.
4. Native translation review and GitHub Pages.
