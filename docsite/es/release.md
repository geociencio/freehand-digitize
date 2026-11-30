# Release

> [!abstract] Puerta antes de versionar
> 2.2.0 está implementado pero sin release; 2.1.0 espera aprobación del portal.

## Checklist

1. 2.1.0 aprobada en plugins.qgis.org.
2. Subir versión en `metadata.txt`, `pyproject.toml` y tests de metadata.
3. Mover `[Unreleased]` a `[2.2.0]`; crear `docs/releases/notes/v2.2.0.md`.
4. `make pre-release`.
5. `make zip`; validar el artefacto.
6. `make security-scan` y `make qt6-check`.
7. Etiquetar `v2.2.0`; publicar GitHub Release con `--notes-file`.
8. Subir el ZIP al portal.

## Reglas del artefacto

- Los catálogos `.ts` y `.qm` se incluyen; `examples/` no.
- `help/index-en.html` e `icons/` se incluyen.
- El sitio de documentación (`docsite/`, `site/`) no se incluye.
- La subida al portal es manual.

## Versionado

El plugin sigue semver. 2.2.0 añade Clip, Split, medidas en vivo, ayuda offline,
tooltips con prefijo e iconos theme-aware.
