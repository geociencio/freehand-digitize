# `core/settings.py`

> [!abstract] Persistir tolerancia y muestreo
> `ToleranceStore` y `SamplingStore` envuelven claves de `QgsSettings`.

## Claves

| Store | Clave | Significado |
| :--- | :--- | :--- |
| Tolerancia | `freehand_digitize/tolerance` | Simplificación en unidades de capa |
| Unidad | `freehand_digitize/sampling/unit` | `pixels` o `layer` |
| Distancia px | `freehand_digitize/sampling/pixels` | Separación en píxeles |
| Distancia capa | `freehand_digitize/sampling/layer` | Separación en unidades |

La migración importa `freehandEdit/tolerance` una vez. Valores inválidos vuelven a
los defaults.
