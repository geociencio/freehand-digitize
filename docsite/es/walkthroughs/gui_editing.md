# Operaciones GUI de edición

> [!abstract] Diferencia, recorte, división y reforma
> Todas actualizan geometrías existentes con un solo deshacer.

| Operación | Módulo | Regla |
| :--- | :--- | :--- |
| Diferencia | `difference_creator.py` | `target − cutter` |
| Recorte | `clip_creator.py` | `target ∩ cutter`; tipo |
| División | `split_creator.py` | Una entidad + trazo |
| Reforma | `reshape_creator.py` | El trazo cruza dos veces |

## Selección/diálogo

`difference_pick_tool.py` gestiona clics y FIDs negativos.
`difference_dialog.py` resuelve etiquetas y devuelve IDs.

## Seguridad

Sin solapamiento/vacío/inválido no hay edición. Las capas borradas se rechazan
antes de llamar a QGIS.
