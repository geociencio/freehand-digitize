# GUI editing operations

> [!abstract] Difference, clip, split and reshape
> All update existing geometry with one undo command.

| Operation | Module | Rule |
| :--- | :--- | :--- |
| Difference | `difference_creator.py` | `target − cutter` |
| Clip | `clip_creator.py` | `target ∩ cutter`; type check |
| Split | `split_creator.py` | One selected feature + stroke |
| Reshape | `reshape_creator.py` | Stroke crosses boundary twice |

## Pick/dialog

`difference_pick_tool.py` handles target/cutter clicks and negative FIDs.
`difference_dialog.py` resolves labels and returns the chosen IDs.

## Safety

No overlap/empty/invalid result means no edit. Deleted layers are rejected before
any QGIS call.
