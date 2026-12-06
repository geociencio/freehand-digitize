# Plan — Release v2.2.1

> **Status: ON HOLD — manual testing in progress; release not approved.**
> **Workflow:** `/release-plugin`
> **Date:** 2026-12-06
> **Base:** `main` after `b6ed0e7`

---

## 1. Objective

Publish **Freehand Digitize 2.2.1**, a patch release that corrects the bundled
offline Help and the public documentation version metadata.

2.2.0 is already approved and public; its ZIP cannot be replaced. This release
ships the corrected `help/index-en.html` and keeps the runtime unchanged.

---

## 2. Scope

### User-visible

- Offline Help now reports **Version 2.2.0**, not “2.2.0 (unreleased)”.
- Help “Last Updated” is **2026-12-02**, the 2.2.0 release date.
- Public developer guide and source notes no longer say “unreleased”.

### Packaging

- Rebuild the ZIP so it contains the refreshed `help/index-en.html`.
- Keep the 2.2.0 runtime code unchanged.
- Keep the `.qm`-only catalogs and no `.ts` in the ZIP.
- No migrations, no settings changes, no new plugin features.

---

## 3. Version and documentation changes

| File | Change |
| :--- | :--- |
| `metadata.txt` | `version=2.2.1`; prepend 2.2.1 changelog entry |
| `pyproject.toml` | `version = "2.2.1"` |
| `tests/test_metadata.py` | expect 2.2.1 and the 2.2.1 changelog marker |
| `uv.lock` | regenerate to project version 2.2.1; `uv lock --check` |
| `CHANGELOG.md` | `## [2.2.1] - 2026-12-06` with the Help fix |
| `docs/releases/notes/v2.2.1.md` | new release note and SHA placeholder |
| `docs/releases/README.md` | add the 2.2.1 note |
| `.ai-context/current_state.md` | current version and release state |
| `.agent-state/task.md` / `next_steps.md` | release handoff |

The existing 2.2.0 note and changelog section stay untouched.

---

## 4. Quality gates

```bash
uv lock --check
make pre-release
make security-scan
make qt6-check
make release-notes-check
make zip
make portal-check
```

Then inspect:

```bash
unzip -l dist/freehand_digitize.2.2.1.zip
unzip -l dist/freehand_digitize.2.2.1.zip | grep -E "\.agent|tests|docs|freehandEditing|uv.lock|\.ts$"
```

The second command must print nothing. Confirm the ZIP contains the refreshed
`help/index-en.html` and the six `.qm` catalogs.

---

## 5. Commit, tag and publish

```bash
git add .
git commit -m "chore(release): prepare v2.2.1"
git tag -a v2.2.1 -m "Release v2.2.1"
git push origin main
git push origin v2.2.1
```

Then create the GitHub Release with the note and both artifacts. Portal upload
remains a manual step after the GitHub release.

---

## 6. Acceptance criteria

- [ ] metadata, pyproject, tests and uv.lock all report 2.2.1.
- [ ] CHANGELOG and `v2.2.1.md` describe only the Help/docs fix.
- [ ] Help check passes and the ZIP contains the refreshed Help.
- [ ] All release gates pass; ZIP has no development files/`.ts`.
- [ ] Tag `v2.2.1`, GitHub Release and portal upload are complete.
- [ ] Portal validation status is recorded.

---

## 7. Risks

| Risk | Mitigation |
| :--- | :--- |
| A docs-only patch feels unnecessary | 2.2.0 is immutable; the bundled Help is user-facing and currently wrong |
| Version drift | bump metadata/pyproject/tests/uv.lock together; metadata test catches drift |
| ZIP reintroduces `.ts` | `.qgisignore` already excludes `i18n/*.ts`; audit the ZIP |
| Portal rejects patch | fix and use 2.2.2; never reuse 2.2.1 |

---

## 8. Manual testing hold

Before approving this release:

- [ ] Open Help in QGIS 4.2/Qt6 and verify `Version 2.2.0`, date `2026-12-02`.
- [ ] Open Help in QGIS 3.28/Qt5 and verify the same content.
- [ ] Reload the plugin and confirm the Help action still works.
- [ ] Verify Add, Reshape, Difference/cut, Clip and Split.
- [ ] Verify sampling/tolerance persistence and live measurements.
- [ ] Confirm the Help fallback to GitHub when the local HTML is absent.
- [ ] Decide whether the fixed Help justifies a 2.2.1 patch.

## 9. Approval

**Do you approve this 2.2.1 release plan after manual testing?**

