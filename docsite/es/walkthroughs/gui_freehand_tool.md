# `gui/freehand_tool.py`

> [!abstract] La herramienta de mapa
> Graba trazos, dibuja la banda, ajusta y muestra medidas.

## Eventos

- **Pulsar**: validar capa/edición; iniciar grabador y banda.
- **Mover**: muestrear puntos; actualizar la medida.
- **Soltar**: `add_final`; construir y emitir geometría.
- **Esc**: cancelar o desactivar.

Modos: crear, reformar y dividir. La geometría siempre sale en coordenadas de capa.

## Ajuste

Ctrl ajusta el primer/último vértice con el snapping de QGIS. La capa se captura al
pulsar; terminar no cambia a otra capa activa.
