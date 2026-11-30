# Freehand Digitize — Documentación para desarrolladores

> [!abstract] Recorrido por el código
> Este sitio explica cómo funciona Freehand Digitize por dentro: el límite
> Core/GUI, el flujo de dibujo, la edición de geometrías, el ciclo de vida,
> i18n, iconos, tests y release.

**Versión documentada:** 2.2.0 (unreleased) · **QGIS:** 3.28–4.x

## Rutas de lectura

| Perfil | Ruta |
| :--- | :--- |
| Nuevo colaborador | [Arquitectura](explanation/architecture.md) → [Dibujo](explanation/drawing.md) → [Recorridos](walkthroughs/modules.md) |
| Edición | [Operaciones de edición](explanation/editing.md) → [Trampas QGIS](explanation/qgis-traps.md) |
| Release | [Testing](testing.md) → [Release](release.md) |

## Mapa

- **Core**: constantes, reglas geométricas, medidas, ajustes y grabación del trazo.
- **GUI**: herramienta de dibujo, creadores, diálogos, i18n, iconos y ayuda offline.
- **Plugin**: acciones, toolbar, habilitación y ciclo de vida.
- **Calidad**: 183 tests en QGIS 3.28, QGIS 4.2 y Docker.

El sitio se construye con MkDocs Material; la traducción inglesa está en `en/`.
