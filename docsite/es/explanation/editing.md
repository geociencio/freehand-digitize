# Operaciones de edición

> [!abstract] Cuatro operaciones
> Reformar, diferencia, recorte y división actualizan geometrías existentes con
> un solo deshacer.

| Operación | Entrada | Resultado |
| :--- | :--- | :--- |
| Reformar | Trazo sobre entidades | Línea/borde reemplazado por el trazo |
| Diferencia/cut | Target + cutter | `target − cutter` |
| Recorte | Target + cutter | `target ∩ cutter` |
| División | Una entidad seleccionada + trazo | Varias entidades, atributos copiados |

## Reglas comunes

- Misma capa; no hay operaciones entre capas.
- Se conservan los atributos del target.
- El cutter no se modifica.
- Resultados vacíos, inválidos o incompatibles no cambian la capa.
- Un resultado sin solapamiento es informativo, no un deshacer vacío.

## Tipo en recorte

`QgsWkbTypes.geometryType(result.wkbType())` debe coincidir con
`layer.geometryType()`. Un polígono recortado por una línea se rechaza en una capa
poligonal.

## División

`QgsGeometry.splitGeometry` genera las partes; `SplitCreator` actualiza la
original e inserta las nuevas dentro de un único comando. Debe haber exactamente
una entidad seleccionada.

## Selección y diálogo

`DifferencePickTool` gestiona clics target/cutter, incluidos FIDs negativos del
búfer de edición. `DifferenceDialog` resuelve etiquetas con expresión de visualización,
campo de visualización o primer campo de texto.
