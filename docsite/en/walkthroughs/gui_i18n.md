# GUI i18n

> [!abstract] `texts.py` → catalogs
> All user-facing strings go through `QCoreApplication.translate`.

## Source

- Context: `FreehandDigitize`.
- Source language: English.
- Tooltips start with the action name.
- Dynamic messages use `.format(...)` after translation.

## Catalogs

`scripts/i18n/master_data/*.json` stores translations; `make transup` extracts and
applies them; `make transcompile` builds `.qm`. `gui/i18n.py` installs the catalog
for the current locale and removes it on unload.
