# Ayuda e iconos

> [!abstract] Guía offline e iconos theme-aware
> Help abre un HTML local; los iconos se adaptan a la paleta.

## Ayuda

- Fuente: `docs/user/USER_GUIDE.md`.
- Build: `scripts/build_help.py` → `help/index-en.html`.
- Acción: archivo local primero, fallback GitHub.
- Check: `make help-html-check`.

## Iconos

- `icons/light` e `icons/dark` para siete acciones.
- `gui/icons.py` elige por luminosidad.
- `QgsApplication.themeChanged` refresca.
- Si falta un archivo, icono nativo.
- Check: `make icons-check`.
