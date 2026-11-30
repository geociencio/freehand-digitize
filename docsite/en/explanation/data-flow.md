# Data flow

> [!abstract] From pointer to feature
> The tool captures layer coordinates; creators transform them into QGIS edits.

```mermaid
flowchart LR
    P[Pointer] --> T[FreehandTool]
    T --> R[StrokeRecorder]
    R --> G[Geometry]
    G --> C[Creator]
    C --> E[QgsEditCommand]
```

| Step | Input | Output |
| :--- | :--- | :--- |
| Press | Canvas event + layer | First layer point |
| Move | Device point | Sampled layer points |
| Release | Final point | `geometryFinished` |
| Create | Geometry + layer | Feature + form |
| Edit | Target/cutter/stroke | Updated feature(s) |

Layer changes do not reroute an in-progress stroke: the layer captured at press is
used for completion.
