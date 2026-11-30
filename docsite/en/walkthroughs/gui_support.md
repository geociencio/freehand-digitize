# GUI support modules

> [!abstract] Dialogs, picking, sampling, cursor and overlay
> Supporting UI around the core operations.

| Module | Role |
| :--- | :--- |
| `difference_dialog.py` | Target/cutter combos and labels |
| `difference_pick_tool.py` | Two-click map picking |
| `sampling_dialog.py` | Pixel/layer-unit settings |
| `cursor.py` | Pencil cursor with fallback |
| `measure_overlay.py` | Live length/area label |
| `layer_utils.py` | Deleted-layer guard |

Dialogs never mutate layers; they return IDs/values to the creators. The pick tool
emits signals; the plugin owns the dialog/creator flow.
