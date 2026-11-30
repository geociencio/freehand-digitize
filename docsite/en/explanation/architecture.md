# Architecture

> [!abstract] Core/GUI separation
> `core/` is pure Python; `gui/` owns PyQGIS and Qt; `freehand_plugin.py` wires
> actions, lifecycle and enablement.

## Layers

| Layer | Responsibility | Must not |
| :--- | :--- | :--- |
| `core/` | constants, geometry rules, stroke sampling, settings, formatting | import QGIS or Qt |
| `gui/` | map tools, creators, dialogs, i18n, icons, help | contain pure geometry rules |
| `freehand_plugin.py` | actions, toolbar, signals, edit-session gating | own feature algorithms |

## Lifecycle

```mermaid
sequenceDiagram
    participant QGIS
    participant Plugin
    participant Tool
    participant Creator
    QGIS->>Plugin: initGui()
    Plugin->>Tool: create actions and tools
    Tool->>Creator: geometryFinished(geometry, layer)
    Creator->>QGIS: beginEditCommand / addFeature / endEditCommand
    QGIS-->>Plugin: currentLayerChanged / mapToolSet
```

## Invariants

- Geometry is captured in **layer CRS**, never project CRS.
- One user action = one undo command.
- Create/reshape/clip/split require an editable line/polygon layer.
- Deleted layers are rejected with `is_layer_alive`/`sip.isdeleted`.
- A layer captured at press time finishes the stroke even if the active layer changes.

See the [drawing pipeline](drawing.md), [editing operations](editing.md) and
[QGIS traps](qgis-traps.md).
