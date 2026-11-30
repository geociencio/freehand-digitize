# Geometría y CRS

> [!abstract] Guardar en coordenadas de capa
> Las coordenadas del canvas son para mostrar; las de capa, para almacenar.

## Tipos

- Capas soportadas: línea y polígono.
- Los anillos de polígono se cierran automáticamente.
- Clip/split deben conservar el tipo de la capa.
- Los resultados inválidos se rechazan; el usuario decide si conserva una entidad
  creada inválida.

## CRS

`toLayerCoordinates(layer, event.pos())` gestiona la reproyección al vuelo. Las
medidas usan `QgsDistanceArea` con el CRS/elipsoide de la capa; las capas
geográficas usan metros y las proyectadas sus unidades.

## Tests

Las reglas se prueban sin QGIS; herramienta y creadores con capas en memoria.
