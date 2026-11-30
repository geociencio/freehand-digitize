# I18n de la GUI

> [!abstract] `texts.py` → catálogos
> Todo texto pasa por `QCoreApplication.translate`.

## Fuente

- Contexto: `FreehandDigitize`.
- Idioma fuente: inglés.
- Los tooltips empiezan con el nombre de la acción.
- Los mensajes dinámicos usan `.format(...)` tras traducir.

## Catálogos

`scripts/i18n/master_data/*.json` guarda traducciones; `make transup` extrae y
aplica; `make transcompile` compila `.qm`. `gui/i18n.py` instala el catálogo del
locale y lo retira en unload.
