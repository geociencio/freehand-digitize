# `core/stroke.py`

> [!abstract] Muestreo y punto final
> `StrokeRecorder` decide qué posiciones se convierten en vértices.

## `add(layer_point, device_point)`

- Rechaza duplicados.
- Aplica el umbral en píxeles o unidades de capa.
- Añade puntos aceptados.
- Devuelve si se añadió.

## `add_final(layer_point, device_point)`

Omite el umbral para no perder el último vértice ajustado con Ctrl. Sigue
rechazando duplicados exactos y respeta el máximo de puntos.

## Tests

`test_stroke.py` cubre umbrales, duplicados, límite y punto final.
