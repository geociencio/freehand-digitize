# I18N, iconos y ayuda

> [!abstract] Fuente inglesa, seis catálogos, ayuda offline
> Los textos usan `QCoreApplication.translate`; los iconos siguen el tema QGIS.

## Traducción

- Las cadenas fuente viven en `gui/texts.py` con el contexto `FreehandDigitize`.
- Catálogos: `es`, `pt_BR`, `fr`, `de`, `it`, `id`.
- `make transup` extrae/aplica los datos maestros; `make transcompile` compila `.qm`.
- `make i18n-check` rechaza entradas vacías o incompletas.

## Iconos

`gui/icons.py` elige `icons/light` o `icons/dark` según la luminosidad de la paleta.
`QgsApplication.themeChanged` refresca las acciones. Si falta un archivo, se usa el
icono nativo de QGIS. `make icons-check` compara ambas variantes.

## Ayuda offline

`help/index-en.html` se genera desde `docs/user/USER_GUIDE.md` con
`scripts/build_help.py`. La acción Help abre el archivo local y cae a GitHub.
`make help-html-check` evita HTML desactualizado.

## Tooltips

Cada tooltip empieza por el nombre de la acción, por ejemplo `Add — …` o
`Difference/cut — …`. Las traducciones conservan el prefijo.
