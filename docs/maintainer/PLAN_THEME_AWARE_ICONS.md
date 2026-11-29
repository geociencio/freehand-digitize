# Implementation Plan — Theme-Aware Icon Set (Option E)

> **Status: IMPLEMENTED (2026-11-29), UNRELEASED** — part of 2.2.0.
>
> Target: **2.2.0** | Date: 2026-11-29
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Goal

Replace the mixed native/custom action icons with **one cohesive icon set** in the
same style as the current Clip icon:

- 24×24, transparent background, 1.5 px stroke, rounded joins;
- one visual language for Add, Reshape, Difference/cut, Clip, Split, Sampling and
  Help;
- light and dark variants, selected from the active QGIS palette;
- automatic refresh when the QGIS theme changes;
- native QGIS icon fallback if a custom variant is missing.

The current Clip icon is monochrome; a fixed dark stroke would disappear in the
Night Mapping theme, hence the two variants.

---

## 2. Icon set

| Action | File stem | Concept |
| :--- | :--- | :--- |
| Add | `add` | Stroke line with a plus at the start |
| Reshape | `reshape` | Curve with two nodes |
| Difference/cut | `difference` | Two overlapping shapes, minus in the intersection |
| Clip | `clip` | Two shapes with the intersection highlighted |
| Split | `split` | Line with a break and two endpoints |
| Sampling | `sampling` | Three slider/dot rows |
| Help/user guide | `help` | Open book with a question mark |

All icons use the same canvas, stroke width, cap/join style and spacing. The Clip
icon is re-drawn to match, replacing the current one.

### Theme variants

```text
icons/
  light/
    add.svg
    reshape.svg
    difference.svg
    clip.svg
    split.svg
    sampling.svg
    help.svg
  dark/
    ... same seven files ...
```

- Light stroke: `#2b2b2b`.
- Dark stroke: `#e8e8e8`.
- No fills except optional small accent dots; no embedded text.

The two variants differ only in stroke color; a small build check can compare the
geometry to prevent drift.

---

## 3. Loader design

Add `gui/icons.py`:

```python
ACTION_ICONS = {
    "add": "mActionCaptureLine.svg",
    "reshape": "mActionReshape.svg",
    "difference": "mActionEditCut.svg",
    "clip": "mActionEditCut.svg",
    "split": "mActionSplitFeatures.svg",
    "sampling": "mActionOptions.svg",
    "help": "mActionHelpContents.svg",
}

def is_dark_theme() -> bool:
    color = QgsApplication.palette().color(QPalette.ColorRole.Window)
    return color.lightness() < 128

def action_icon(stem: str, fallback: str) -> QIcon:
    variant = "dark" if is_dark_theme() else "light"
    path = ICON_ROOT / variant / f"{stem}.svg"
    icon = QIcon(str(path))
    return icon if not icon.isNull() else QgsApplication.getThemeIcon(fallback)
```

- Use `QgsApplication.palette()` (the app palette) rather than the theme name, so
  custom themes work.
- Add `WINDOW_COLOR_ROLE` to `gui/qt_compat.py` if the scoped `QPalette` enum
  needs a Qt5 fallback; no flat enum access in new code.
- Keep `QIcon` construction in `gui/`, not `core/`.

### Theme refresh

In `FreehandDigitizePlugin`:

- keep a mapping `{action: (stem, fallback)}` for the seven actions;
- `_apply_action_icons()` updates every icon;
- connect `QgsApplication.themeChanged` to `_apply_action_icons`;
- disconnect the signal in `unload` (guard with `hasattr` for older QGIS);
- call `_apply_action_icons()` after creating the actions and after a theme
  change.

No new runtime dependency; QGIS already ships SVG icon support.

---

## 4. Packaging

- Ship both `icons/light/` and `icons/dark/` in the ZIP.
- Remove the single `icons/clip.svg`; the canonical files live in the two
  variant folders.
- `.qgisignore` must not exclude `icons/`.
- Add `scripts/check_icons.py`:
  - all 14 files exist;
  - the seven light/dark pairs have identical geometry apart from the stroke
    color;
  - no empty files.
- Add `make icons-check`; include it in `make pre-release` and CI.

---

## 5. Tests

Integration tests:

- every action has a non-null icon;
- all 14 icon files exist;
- light/dark selection follows a patched palette;
- missing variant falls back to the native icon;
- emitting `QgsApplication.themeChanged` refreshes icons;
- unload disconnects the theme signal.

Add `tests/integration/test_icons.py` and one icon test in the plugin suite.
Expected total: **~183 tests**.

---

## 6. Risks

| Risk | Mitigation |
| :--- | :--- |
| Icons invisible in dark theme | Two variants selected from palette lightness. |
| Theme switch leaves old icons | Connect `themeChanged`; test by emitting it. |
| Custom icons look foreign | Same grid/stroke as Clip; review light/dark screenshots. |
| Pair drift | `check_icons.py` compares geometry. |
| Flat Qt enum in Qt6 | Use scoped `QPalette.ColorRole.Window`; qt6-check. |
| Signal missing in older QGIS | `hasattr` guard; fallback icons. |
| Extra ZIP size | 14 tiny SVGs; negligible. |

---

## 7. Acceptance criteria

- [ ] Seven actions use the custom set in light and dark themes.
- [ ] Clip is re-drawn in the same language.
- [ ] Icons refresh on theme change and on unload.
- [ ] Native fallback remains for missing files.
- [ ] All 14 files ship in the ZIP.
- [ ] `make icons-check` and tests pass.
- [ ] `make pre-release` and Qt6 checker pass.
- [ ] No version bump/tag; ships with 2.2.0.

---

## 8. Procedure

1. Approve this plan.
2. Draw the seven light SVGs and generate/author the dark variants.
3. Add the loader, theme signal and plugin refresh.
4. Add `check_icons.py`, tests and Makefile/CI integration.
5. Run `make pre-release`, QGIS 3.28/4.2, Docker and Qt6.
6. Commit as `feat: add a theme-aware action icon set`.
7. Record the commit; no release.

---

## 9. Results

- Added seven light and seven dark SVG icons under `icons/light` and
  `icons/dark`; removed the single `icons/clip.svg`.
- Added `gui/icons.py` with palette-based selection and native fallback.
- Connected `QgsApplication.themeChanged` and disconnect it on unload.
- Added `scripts/check_icons.py`, `make icons-check` and CI coverage.
- Tests: **181** (68 unit + 113 integration); QGIS 3.28/4.2 and Docker pass.
- ZIP includes all 14 icons.
- Version remains 2.1.0; ships with 2.2.0.
- **Commit:** `726631f feat: add a theme-aware action icon set`.

---

## 10. Approval

The plan is **PROPOSED**. Implementation starts only after approval.

1. Option E: custom set for all seven actions.
2. Light/dark variants chosen from the palette, not the theme name.
3. Automatic refresh via `themeChanged`.
4. Native fallback for missing variants.
5. Ship with 2.2.0, still unreleased.

Do you approve this plan?
