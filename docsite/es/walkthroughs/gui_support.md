# Módulos GUI de soporte

> [!abstract] Diálogos, selección, muestreo, cursor y overlay
> UI alrededor de las operaciones principales.

| Módulo | Rol |
| :--- | :--- |
| `difference_dialog.py` | Combos y etiquetas target/cutter |
| `difference_pick_tool.py` | Selección con dos clics |
| `sampling_dialog.py` | Ajustes de muestreo |
| `cursor.py` | Cursor lápiz con fallback |
| `measure_overlay.py` | Etiqueta de longitud/área |
| `layer_utils.py` | Guardia de capa borrada |

Los diálogos no mutan capas; devuelven IDs/valores a los creadores. El pick tool
emite señales y el plugin controla el flujo.
