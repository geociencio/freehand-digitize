# Plan — Release v2.2.0

> **Status: IMPLEMENTED (GitHub Release); portal upload pending.**
> **Date:** 2026-12-02
> **Base:** `main` after `9089272`
> **Portal precondition:** v2.1.0 is approved and is the current *latest stable*
> on <https://plugins.qgis.org/plugins/freehand_digitize/> (verified).

---

## 1. Objective

Publish **Freehand Digitize 2.2.0** with the geometry-editing release scope:
Clip, Split, live length/area, offline Help, action-prefixed tooltips,
theme-aware icons and the guide icon table.

2.1.0 is already public in the portal, so the former release gate is closed.

---

## 2. Preconditions

- [x] v2.1.0 approved in the QGIS plugin repository.
- [x] 2.2.0 implementation merged and unreleased.
- [x] 183 tests green: 70 unit + 113 integration.
- [x] QGIS 4.2/Qt6, QGIS 3.28/Qt5 and Docker/Qt5 verified.
- [x] qgis-analyzer 1.21.1: 7 LOW, 0 errors; docstrings 184 items, 0 findings.
- [ ] `main` clean and synced.

---

## 3. Version and documentation changes

| File | Change |
| :--- | :--- |
| `metadata.txt` | `version=2.2.0`; prepend a 2.2.0 changelog entry |
| `pyproject.toml` | `version = "2.2.0"` |
| `tests/test_metadata.py` | expect 2.2.0 and the 2.2.0 changelog marker |
| `CHANGELOG.md` | move `[Unreleased]` to `## [2.2.0] - 2026-12-02`; add the compare link |
| `docs/releases/notes/v2.2.0.md` | new GitHub Release body and portal note |
| `docs/releases/README.md` | add `notes/v2.2.0.md` |
| `.ai-context/current_state.md` | current version 2.2.0; 2.1.0 portal-approved |
| `.agent-state/task.md` | mark the release preparation |
| `.agent-state/next_steps.md` | handoff: portal upload/validation and 2.3.0 |

### Release note content

Use the existing template and the `[Unreleased]` entries. Include:

- **Highlights:** Clip, Split, live length/area, offline Help, prefixed
  tooltips, theme-aware icons.
- **Added:** Clip, Split, live measurements, Help, theme-aware SVGs, guide icon
  table, MkDocs docs, Google docstrings.
- **Changed:** action tooltips start with the action name; docs and icons.
- **Verification:** 183 tests; QGIS 4.2/Qt6; QGIS 3.28/Qt5; Docker/Qt5;
  analyzer 7 LOW / 0 errors; security and Qt6 checks.
- **Upgrade notes:** no project/data migration; translation review remains
  pending for the initial community catalogs.
- **SHA256:** fill with the actual ZIP checksum after `make zip`; never invent it.

---

## 4. Quality gates

Run in this order and block on any failure:

```bash
make pre-release
make security-scan
make qt6-check
make release-notes-check
make zip
make portal-check
```

`make zip` must produce:

```text
dist/freehand_digitize.2.2.0.zip
dist/freehand_digitize.2.2.0.zip.sha256
```

Audit the artifact:

```bash
unzip -l dist/freehand_digitize.2.2.0.zip
unzip -l dist/freehand_digitize.2.2.0.zip | grep -E "\.agent|tests|docs|freehandEditing|uv.lock"
```

The second command must print nothing. Confirm the ZIP root is
`freehand_digitize/`, contains the six `.qm` catalogs and `help/index-en.html`,
and contains no `.ts`, `.agent-state`, `.ai-context`, `docsite` or `site`.

---

## 5. Commit, tag and publish

```bash
git add .
git commit -m "chore(release): prepare v2.2.0"
git tag -a v2.2.0 -m "Release v2.2.0"
git push origin main
git push origin v2.2.0
```

Then:

1. Create the GitHub Release with the note file and both artifacts:

   ```bash
   gh release create v2.2.0 \
     --title "Freehand Digitize 2.2.0" \
     --notes-file docs/releases/notes/v2.2.0.md \
     dist/freehand_digitize.2.2.0.zip \
     dist/freehand_digitize.2.2.0.zip.sha256
   ```

2. Upload `freehand_digitize.2.2.0.zip` to
   <https://plugins.qgis.org/plugins/freehand_digitize/> (manual login).
3. Wait for the portal validation email; record the status in
   `.ai-context/current_state.md` and `.agent-state/next_steps.md`.
4. If the portal returns `Blocked`, do **not** reuse 2.2.0: fix, bump to 2.2.1
   and restart the release. If it is still `Validating`, keep the GitHub release
   as a draft until approval.

---

## 6. Acceptance criteria

- [ ] `metadata.txt` and `pyproject.toml` both report 2.2.0.
- [ ] `CHANGELOG.md`, metadata changelog and `v2.2.0.md` are consistent.
- [ ] `make pre-release`, security, Qt6, release-notes, ZIP and portal-check pass.
- [ ] ZIP contains no development files and has a valid SHA256.
- [ ] Commit, tag `v2.2.0`, GitHub Release and portal upload are complete.
- [ ] `current_state.md` and `next_steps.md` reflect the portal status.

---

## 7. Risks and mitigations

| Risk | Mitigation |
| :--- | :--- |
| Version drift between metadata/pyproject/tests | Update all three in the same commit; metadata test catches drift |
| Portal rejects the ZIP | Run security/portal checks before upload; fix and use 2.2.1, never reuse 2.2.0 |
| Docs/translations claims overstate review | Keep the initial-translation disclaimer |
| Release note SHA is wrong | Generate the note placeholder first; fill it from the actual `.sha256` |
| Tag pushed before verification | Run gates and inspect the ZIP before tagging |

---

## 8. Out of scope

- 2.3.0 features (Backspace, smoothing, pause/resume, shortcuts, ring, part,
  overlap guard).
- Native translation review.
- MkDocs GitHub Pages deployment.
- Zensical migration.

---

## 9. Approval

**Do you approve this release plan?** Once approved I will execute phases 3–5,
stopping before the manual portal login if no credentials are available.
