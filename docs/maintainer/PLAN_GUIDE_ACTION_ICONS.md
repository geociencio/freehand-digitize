# Implementation Plan — Action Icons in the User Guide

> **Status: IMPLEMENTED (2026-11-29), UNRELEASED** — part of 2.2.0.
>
> Target: **2.2.0** | Date: 2026-11-29
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Goal

Show the real icon of each action next to its name in the user guide and in the
bundled offline help, without duplicating PNGs or inlining SVG markup.

---

## 2. Format decision

Use standard Markdown/HTML image references to the packaged SVGs:

```markdown
| Icon | Action | Behaviour |
| :---: | :--- | :--- |
| <img src="../../icons/light/add.svg" width="24" alt="Add"> | **Add** | ... |
```

Why:

- GitHub renders relative SVG images.
- The offline help can load the packaged files.
- The guide stays in sync with the icon set; no PNG snapshots.
- Inline `<svg>` is not reliable: GitHub sanitizes it, and the offline HTML would
  duplicate markup.

Use the **light** variants in the guide; the help page and GitHub both use a light
background. Dark variants remain for the QGIS toolbar.

---

## 3. Changes

### User guide

- Add an **Icon** column to the action table in section 5.1.
- Use `width="24"` and a meaningful `alt`.
- Keep the existing action names and order.

### Build script

`scripts/build_help.py` currently writes links relative to `docs/user/`. Add a
rewrite for the generated HTML:

```text
../../icons/  ->  ../icons/
```

The generated `help/index-en.html` lives one level below the plugin root, so
`../icons/light/add.svg` resolves correctly.

### Packaging

- `icons/light/*.svg` already ship in the ZIP.
- No new files or dependencies.
- The guide only references the seven light SVGs.

### Checks

- Extend `help-html-check` or add a small assertion that the generated HTML
  contains `../icons/light/*.svg` and no `../../icons/` paths.
- `docs-check` continues to verify the Markdown relative paths.

---

## 4. Tests

- Generated help contains all seven icon references.
- Generated help does not contain `../../icons/`.
- Each referenced SVG exists in `icons/light/`.
- `make help-html-check` and `make docs-check` pass.
- Optional visual check: GitHub and QGIS offline help.

Expected total: unchanged plus one helper test.

---

## 5. Risks

| Risk | Mitigation |
| :--- | :--- |
| GitHub does not render a relative SVG | Use `<img>` with a repository-relative path; verify on GitHub. |
| Offline help path breaks | Rewrite `../../icons/` to `../icons/` in the build step. |
| Icons invisible in dark browser theme | Help page uses a light background; light SVGs are intentional. |
| Duplicate/stale PNGs | No PNGs; reference the canonical SVGs. |
| Inline SVG sanitized | Do not inline `<svg>`. |

---

## 6. Acceptance criteria

- [ ] Section 5.1 shows the seven action icons.
- [ ] GitHub renders the SVGs.
- [ ] Offline `help/index-en.html` renders the SVGs.
- [ ] No duplicated image files.
- [ ] `help-html-check`/`docs-check` pass.
- [ ] No version bump; ships with 2.2.0.

---

## 7. Procedure

1. Approve this plan.
2. Add the Icon column to the user guide.
3. Rewrite icon paths in `build_help.py`.
4. Rebuild help; add the path assertion.
5. Run checks; commit as `docs: show action icons in the user guide`.
6. No release.

---

## 8. Results

- Section 5.1 now has an Icon column with the seven light SVGs.
- `build_help.py` rewrites `../../icons/` to `../icons/` for the offline page.
- Added `tests/test_help_html.py` for icon presence and path rewriting.
- Tests: **183** (70 unit + 113 integration).
- `help-html-check` and `docs-check` pass.
- Version remains 2.1.0; ships with 2.2.0.
- **Commit:** `3734353 docs: show action SVG icons in the user guide`.

---

## 9. Approval

The plan is **PROPOSED**. Implementation starts only after approval.

1. Use `<img>` references to `icons/light/*.svg`.
2. Light variants only in the guide.
3. Rewrite paths in the offline HTML build.
4. No PNG duplicates or inline SVG.

Do you approve this plan?
