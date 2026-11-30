# `core/measure.py`

> [!abstract] Formato puro
> La herramienta calcula; este módulo formatea.

- `format_length(value, unit)` pasa a km a partir de 1000 m.
- `format_area(value, unit)` pasa a ha a partir de 10.000 m².
- Otras unidades se imprimen con dos decimales.

Sin QGIS, el formato se prueba unitariamente. `MeasureOverlay` gestiona el dibujo.
