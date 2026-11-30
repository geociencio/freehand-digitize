# Freehand Digitize — Developer Docs

> [!abstract] Code walkthrough
> This site explains how Freehand Digitize works internally: the Core/GUI boundary,
> the drawing pipeline, geometry editing, lifecycle, i18n, icons, tests and release.

**Documented version:** 2.2.0 (unreleased) · **QGIS:** 3.28–4.x

## Reading paths

| Profile | Path |
| :--- | :--- |
| Newcomer | [Architecture](explanation/architecture.md) → [Drawing](explanation/drawing.md) → [Walkthroughs](walkthroughs/modules.md) |
| Editing | [Editing operations](explanation/editing.md) → [QGIS traps](explanation/qgis-traps.md) |
| Release | [Testing](testing.md) → [Release](release.md) |

## Map

- **Core**: constants, geometry rules, measurement, settings, stroke recording.
- **GUI**: freehand tool, creators, dialogs, i18n, icons and offline help.
- **Plugin**: actions, toolbar, enablement and lifecycle.
- **Quality**: 183 tests across QGIS 3.28, QGIS 4.2 and Docker.

The site is built with MkDocs Material; the Spanish translation lives under `es/`.
