# I18N, icons and help

> [!abstract] English source, six catalogs, offline help
> UI strings use `QCoreApplication.translate`; icons follow the QGIS theme.

## Translation

- Source strings live in `gui/texts.py` and use the `FreehandDigitize` context.
- Catalogs: `es`, `pt_BR`, `fr`, `de`, `it`, `id`.
- `make transup` extracts/applies master data; `make transcompile` builds `.qm`.
- `make i18n-check` rejects unfinished or empty entries.

## Icons

`gui/icons.py` selects `icons/light` or `icons/dark` from the palette lightness.
`QgsApplication.themeChanged` refreshes actions. Missing files fall back to the
native QGIS icon. `make icons-check` compares both variants.

## Offline help

`help/index-en.html` is generated from `docs/user/USER_GUIDE.md` by
`scripts/build_help.py`. The Help action opens the local file and falls back to
GitHub. `make help-html-check` prevents stale HTML.

## Tooltips

Every action tooltip starts with its action name, for example `Add — …` or
`Difference/cut — …`. Translations keep the prefix.
