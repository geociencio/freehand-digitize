# Editing operations

> [!abstract] Four binary/selection operations
> Reshape, difference, clip and split update existing geometries with one undo.

| Operation | Input | Result |
| :--- | :--- | :--- |
| Reshape | Stroke across features | Boundary/line replaced by the stroke |
| Difference/cut | Target + cutter | `target − cutter` |
| Clip | Target + cutter | `target ∩ cutter` |
| Split | One selected feature + stroke | Multiple features, attributes copied |

## Common rules

- Same layer; cross-layer operations are out of scope.
- Target attributes are preserved.
- Cutter is never modified.
- Empty, invalid or incompatible results leave the layer unchanged.
- A no-overlap result is informational, not an empty undo command.

## Clip type check

`QgsWkbTypes.geometryType(result.wkbType())` must match `layer.geometryType()`.
A polygon clipped by a line is rejected for a polygon layer.

## Split

`QgsGeometry.splitGeometry` produces the parts; `SplitCreator` updates the
original and inserts the new features inside one edit command. Exactly one feature
must be selected.

## Pick/dialog

`DifferencePickTool` handles target/cutter clicks, including negative edit-buffer
FIDs. `DifferenceDialog` resolves labels via display expression, display field or
the first text field.
