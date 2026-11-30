# Flujo de dibujo

> [!abstract] Pulsar → grabar → soltar
> `FreehandTool` graba coordenadas de dispositivo y de capa, dibuja la banda
> elástica y emite una geometría en el CRS de la capa al soltar.

## Flujo

1. `canvasPressEvent` valida la capa activa y la sesión de edición.
2. El primer punto se graba con `toLayerCoordinates(layer, event.pos())`.
3. `StrokeRecorder.add` muestrea por píxeles o unidades de capa.
4. `canvasMoveEvent` añade puntos y actualiza la medida en vivo.
5. `canvasReleaseEvent` llama a `add_final`, conservando el último punto con Ctrl.
6. `geometryFinished` emite la geometría y la capa capturada.

## Creación

`FeatureCreator` simplifica, valida, abre el formulario de atributos (si está
activo), aplica valores por defecto con `QgsVectorLayerUtils.createFeature` e
inserta la entidad dentro de un único comando de edición.

## Medidas en vivo

`MeasureOverlay` muestra longitud o área mientras se dibuja. Usa `QgsDistanceArea`
con el CRS/elipsoide de la capa y se oculta al terminar o cancelar.

## Ajuste

Ctrl ajusta el primer y último vértice con el motor de snapping de QGIS. La
selección se captura antes del trazo; desactivar la herramienta cancela el trazo.
