# Implementation Plan — Help / User Guide Action

> **Status: PROPOSED** — no code changes until the user approves.
>
> Target: **2.2.0** | Date: 2026-11-29
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Problem

The plugin has no Help or User Guide action. Users can only find the guide by
navigating the GitHub repository manually.

Current actions: create, reshape, sampling settings and feature difference. The
toolbar and Vector menu expose no help entry.

---

## 2. Goal

Add one discoverable help action that opens the existing
[user guide](../user/USER_GUIDE.md) in the system browser:

- toolbar button with a help icon;
- Help → Plugins entry (QGIS-native location);
- Vector menu entry as a fallback;
- no embedded HTML/Markdown viewer and no new runtime dependency.

### Why online, not bundled

- The user guide is Markdown and is excluded from the plugin ZIP.
- Bundling HTML would require a Markdown→HTML build step, images, locale
  variants and a larger ZIP; not justified for the first version.
- GitHub `main` is the canonical, current guide.
- If offline help becomes a requirement, bundle `help/index-en.html` in a later
  release.

---

## 3. Design

### URL

```python
USER_GUIDE_URL = (
    "https://github.com/geociencio/freehand-digitize/"
    "blob/main/docs/user/USER_GUIDE.md"
)
```

Put it in `gui/help.py` (or a small constant module) so tests and docs share it.
Do not hard-code it in `freehand_plugin.py`.

### Action

Create `help_action` with:

- text: “Freehand Digitize user guide”
- tooltip: “Open the Freehand Digitize user guide in your browser.”
- icon: QGIS theme `mActionHelpContents.svg`; verify the icon exists on Qt5/Qt6,
  otherwise use the plugin icon.
- object name: `freehandDigitizeHelpAction`.

Trigger:

```python
QDesktopServices.openUrl(QUrl(USER_GUIDE_URL))
```

No network access at plugin load; only on click. If the browser cannot open,
show a warning with the URL in the message bar.

### Placement

1. Toolbar: append after the difference action.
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
| `test_help_action_opens_url` | patched `QDesktopServices.openUrl` receives `USER_GUIDE_URL` |
| `test_help_action_in_toolbar` | toolbar contains the action |
| `test_help_action_in_help_menu` | fake interface records `pluginHelpMenu` action |
| `test_help_action_fallback_without_help_menu` | fake without `pluginHelpMenu` still exposes Vector menu action |
| `test_unload_removes_help_action` | toolbar/menu references are gone |

Expected count: **~163 tests** (plus i18n catalog tests). No QGIS 3.28 changes
needed; the action uses the shared Qt compat layer.

The fake interface may need a small `pluginHelpMenu()` stub; add it only if the
real `QgisInterface` API is mirrored correctly.

---

## 5. Documentation

- README: “Help” line and link.
- `docs/user/USER_GUIDE.md`: note the toolbar/Help menu entry.
- `docs/releases/notes/v2.2.0.md`: new Help action.
- `docs/maintainer/PLAN_HELP_ACTION.md` results after implementation.
- No metadata change; no new ZIP help files.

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
| Online-only guide unavailable offline | Document the limitation; bundle HTML later if required. |
| URL changes | Single constant in `gui/help.py`; tests catch drift. |

---

## 8. Acceptance criteria

- [ ] Toolbar has a Help button.
- [ ] Help → Plugins contains the guide action (or fallback Vector menu).
- [ ] Clicking opens the GitHub user guide URL.
- [ ] Unload removes the action from every location without errors.
- [ ] Six catalogs contain the two new strings.
- [ ] 2.1.0 lifecycle and 2.2.0 tests pass; QGIS 3.28 verified.
- [ ] No ZIP help bundle or new dependency.
- [ ] No tag/portal upload in this plan.

---

## 9. Approval

The plan is **PROPOSED**. Implementation starts only after approval.

1. Online GitHub user guide (recommended) rather than bundled HTML.
2. Toolbar + Help menu + Vector menu fallback.
3. Two translated strings.
4. Target 2.2.0, after 2.1.0 portal approval.

Do you approve this plan?
