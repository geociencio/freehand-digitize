# Arquitectura

> [!abstract] Separación Core/GUI
> `core/` es Python puro; `gui/` contiene PyQGIS y Qt; `freehand_plugin.py`
> conecta acciones, ciclo de vida y habilitación.

## Capas

| Capa | Responsabilidad | No debe |
| :--- | :--- | :--- |
| `core/` | constantes, reglas geométricas, muestreo, ajustes, formato | importar QGIS o Qt |
| `gui/` | herramientas, creadores, diálogos, i18n, iconos, ayuda | contener reglas puras |
| `freehand_plugin.py` | acciones, toolbar, señales, edición | implementar algoritmos |

## Ciclo de vida

```mermaid
sequenceDiagram
    participant QGIS
    participant Plugin
    participant Tool
    participant Creator
    QGIS->>Plugin: initGui()
    Plugin->>Tool: crear acciones y herramientas
    Tool->>Creator: geometryFinished(geometry, layer)
    Creator->>QGIS: beginEditCommand / addFeature / endEditCommand
    QGIS-->>Plugin: currentLayerChanged / mapToolSet
```

## Invariantes

- La geometría se captura en el **CRS de la capa**, nunca en el del proyecto.
- Una acción del usuario = un comando de deshacer.
- Crear, reformar, recortar y dividir requieren una capa editable de línea/polígono.
- Las capas borradas se rechazan con `is_layer_alive`/`sip.isdeleted`.
- La capa capturada al pulsar termina el trazo aunque cambie la capa activa.

Ver [flujo de dibujo](drawing.md), [operaciones de edición](editing.md) y
[trampas QGIS](qgis-traps.md).
