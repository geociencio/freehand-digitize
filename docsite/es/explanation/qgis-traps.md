# Trampas de QGIS/Qt

> [!warning] Los errores más caros
> La mayoría de regresiones vienen del CRS, los FIDs del búfer de edición, capas
> borradas y diferencias de enums Qt.

## Coordenadas

`QgsMapMouseEvent.mapPoint()` está en el **CRS del proyecto**. Convierte siempre:

```python
point = tool.toLayerCoordinates(layer, event.pos())
```

## FIDs del búfer

Las entidades nuevas pueden tener FIDs negativos. `layer.getFeature(id_negativo)`
es válido. No rechaces un ID por ser `< 0`.

## Capas borradas

Usa `is_layer_alive(layer)` (comprueba `sip.isdeleted`) antes de llamar a QGIS.
Limpia referencias tras `destroyed`; no uses un wrapper borrado.

## Operaciones geométricas

- `reshapeGeometry` puede devolver `Success` sin cambiar el WKT; compara WKT.
- `splitGeometry` devuelve `(resultado, geometrías_nuevas, puntos_topológicos)`.
- El tipo del recorte debe coincidir con el de la capa.
- Diferencia/recorte sin solapamiento no deben crear un deshacer vacío.

## Qt5/Qt6

Usa `gui/qt_compat.py`: ubicación de `QAction`, botones, teclas, cursores, enums
de banda elástica y `QPalette.ColorRole.Window`. No uses enums planos en código
nuevo; ejecuta `make qt6-check`.
