# Help and icons

> [!abstract] Offline guide and theme-aware actions
> Help opens a generated local HTML file; icons adapt to the palette.

## Help

- Source: `docs/user/USER_GUIDE.md`.
- Build: `scripts/build_help.py` → `help/index-en.html`.
- Action: local file first, GitHub fallback.
- Check: `make help-html-check`.

## Icons

- `icons/light` and `icons/dark` for seven actions.
- `gui/icons.py` selects by palette lightness.
- `QgsApplication.themeChanged` refreshes actions.
- Missing files fall back to native QGIS icons.
- Check: `make icons-check`.
