# Implementation Plan — Help / User Guide Action

> **Status: IMPLEMENTED (2026-11-29), UNRELEASED** — part of 2.2.0; no version
> bump yet.
>
> Target: **2.2.0** | Date: 2026-11-29
> Revision 2: **offline help** is bundled in the ZIP; GitHub is only a fallback.
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Problem

The plugin has no Help or User Guide action. Users can only find the guide by
navigating the GitHub repository manually.

Current actions: create, reshape, sampling settings and feature difference. The
toolbar and Vector menu expose no help entry.

---

## 2. Goal

Add one discoverable help action that opens a **bundled offline HTML version** of
the [user guide](../user/USER_GUIDE.md):

- `help/index-en.html` is generated from the Markdown guide and shipped in the
  plugin ZIP;
- toolbar button with a help icon;
- Help → Plugins entry (QGIS-native location);
- Vector menu entry as a fallback;
- no new runtime dependency; no network required to read the guide.

### Why offline

- Works without internet, including field use.
- The ZIP grows by one small HTML file (no images if the guide stays text-only).
- The Markdown guide remains the source of truth; a build/check step prevents
  drift.
- GitHub is used only as a fallback if the packaged file is missing.

---

## 3. Design

### Offline help artifact

Add `scripts/build_help.py`:

```bash
python scripts/build_help.py          # write help/index-en.html
python scripts/build_help.py --check  # fail if the committed file is stale
```

- Read `docs/user/USER_GUIDE.md`.
- Convert Markdown to standalone HTML with the `markdown` development
  dependency (add to `pyproject.toml`/`uv.lock`, never shipped at runtime).
- Inline a small CSS block, a title and a “generated from the user guide” note.
- Rewrite relative links to absolute GitHub URLs so the local file has no broken
  links.
- Write `help/index-en.html`; commit it for deterministic packaging.
- Add `make help-html` and `make help-html-check`; include the check in
  `make pre-release`.

`help/index-en.html` is included in the ZIP; `docs/` remains excluded.
`.qgisignore` must not exclude `help/`.

### Action

Create `help_action` with:

- text: “Freehand Digitize user guide”
- tooltip: “Open the Freehand Digitize user guide in your browser.”
- icon: QGIS theme `mActionHelpContents.svg`; verify the icon exists on Qt5/Qt6,
  otherwise use the plugin icon.
- object name: `freehandDigitizeHelpAction`.

Trigger:

```python
help_file = help_html_path()
QDesktopServices.openUrl(QUrl.fromLocalFile(str(help_file)))
```

`help_html_path()` in `gui/help.py` resolves
`Path(__file__).parent.parent / "help" / "index-en.html"`. If the file is
missing or cannot be opened, show a warning and fall back to the GitHub guide
URL. No network access at plugin load; only the fallback uses the browser.

### Placement

1. Toolbar: append **last**, after the tolerance spinbox, in the approved 2.2.0
   order: create, reshape, difference, clip, split, sampling, spinbox, help.
2. `iface.pluginHelpMenu()`: preferred QGIS help location. Wrap in
   `hasattr`/`try` so QGIS 3.28 without the method still works.
3. Vector menu: add as fallback/also, using `addPluginToVectorMenu`.

Avoid a duplicate Help menu if the same object is already added; track whether
the action was added to the plugin help menu.

### Unload

Remove the action from:

- the toolbar;
- `removePluginVectorMenu`;
- the plugin help menu if it was added;
- `deleteLater()`;
- set `help_action = None`.

The existing `unload` loop must include the new action.

### Packaging and docs

- Add `help/` to the ZIP (not to `.qgisignore`).
- `make zip` must include `freehand_digitize/help/index-en.html`.
- Update `make docs-check`/`make pre-release` with `help-html-check`.
- Do not translate the HTML in this plan; English help only. A localized help
  build is a later extension.

### i18n

Add two strings:

- `help_action_text()`
- `help_action_tooltip()`

Translate them into `es`, `pt_BR`, `fr`, `de`, `it`, `id`; regenerate and
compile catalogs. Catalog count becomes 52 messages.

### Optional F1 shortcut

QGIS actions can set a shortcut, but F1 often opens QGIS help. Do not claim F1
unless verified per platform; keep the toolbar/menu action for this plan.

---

## 4. Tests

| Test | Assertion |
| :--- | :--- |
| `test_help_action_exists` | action is created, has text/tooltip/objectName |
| `test_help_action_opens_local_html` | patched `QDesktopServices.openUrl` receives the local `help/index-en.html` URL |
| `test_help_action_in_toolbar` | toolbar contains the action |
| `test_help_action_in_help_menu` | fake interface records `pluginHelpMenu` action |
| `test_help_action_fallback_without_help_menu` | fake without `pluginHelpMenu` still exposes Vector menu action |
| `test_help_action_missing_html_falls_back` | missing file warns and opens the GitHub URL |
| `test_unload_removes_help_action` | toolbar/menu references are gone |
| `test_help_html_is_fresh` | `scripts/build_help.py --check` passes in CI |

Expected count: **~163 tests** (plus i18n catalog tests). No QGIS 3.28 changes
needed; the action uses the shared Qt compat layer.

The fake interface may need a small `pluginHelpMenu()` stub; add it only if the
real `QgisInterface` API is mirrored correctly.

---

## 5. Documentation

- README: “Help” line and link.
- `docs/user/USER_GUIDE.md`: note the toolbar/Help menu entry.
- `docs/releases/notes/v2.2.0.md`: new offline Help action.
- `docs/maintainer/PLAN_HELP_ACTION.md` results after implementation.
- `help/index-en.html` is generated and committed.
- No metadata change; the ZIP gains one HTML file.

---

## 6. Version and release

- Part of **2.2.0**, after 2.1.0 portal approval.
- No version bump inside this plan; 2.2.0 release prep happens separately.
- No tag or portal upload until 2.1.0 is public and 2.2.0 is ready.

---

## 7. Risks

| Risk | Mitigation |
| :--- | :--- |
| Browser unavailable | Catch `openUrl` failure and show URL in message bar. |
| QGIS 3.28 lacks `pluginHelpMenu` | Fallback to Vector menu; test both paths. |
| Icon missing | Verify theme icon; fallback to `icon.png`. |
| Duplicate menu entry | Track whether the help menu was added; test unload. |
| HTML drifts from Markdown | `make help-html-check` in pre-release/CI; regenerate in the same change. |
| Broken relative links in offline HTML | Build step rewrites links to absolute GitHub URLs. |
| `markdown` becomes a runtime dependency | Add it only to the development dependency group. |
| Help file missing from ZIP | Inspect `freehand_digitize/help/index-en.html`; package check. |
| Offline file cannot open | Warn and open the GitHub fallback URL. |

---

## 8. Acceptance criteria

- [ ] Toolbar has a Help button.
- [ ] Help → Plugins contains the guide action (or fallback Vector menu).
- [ ] Clicking opens the bundled `help/index-en.html`.
- [ ] Unload removes the action from every location without errors.
- [ ] Six catalogs contain the two new strings.
- [ ] 2.1.0 lifecycle and 2.2.0 tests pass; QGIS 3.28 verified.
- [ ] `help/index-en.html` is in the ZIP and `--check` passes; no runtime dependency.
- [ ] No tag/portal upload in this plan.

---

## 9. Results

- Added `scripts/build_help.py` and `help/index-en.html` generated from the
  user guide.
- Added the Help action to the toolbar, plugin Help menu and Vector menu.
- Offline HTML opens locally; GitHub is the fallback.
- Added `help_action_text`, `help_action_tooltip` and fallback warning to the
  six catalogs (53 messages each).
- Tests: **161** (64 unit + 97 integration); QGIS 3.28/Qt5 and QGIS 4.2/Qt6
  pass.
- `make help-html-check` is part of `make pre-release`; the ZIP includes
  `help/index-en.html`.
- Version remains 2.1.0; help is in `[Unreleased]` for 2.2.0.
- **Commit:** `cb64b11 feat: add offline help action`.

---

## 10. Approval

The plan is **PROPOSED**. Implementation starts only after approval.

1. Offline `help/index-en.html` generated from the Markdown guide (revision 2).
2. GitHub only as fallback.
3. Toolbar + Help menu + Vector menu fallback.
4. Two translated strings.
5. Target 2.2.0, after 2.1.0 portal approval.

Do you approve this plan?
