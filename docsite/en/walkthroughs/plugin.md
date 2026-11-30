# `freehand_plugin.py`

> [!abstract] Wiring and lifecycle
> Owns actions, toolbar, tools, enablement and unload.

## Toolbar order

```text
Add → Reshape → Difference/cut → Clip → Split → Sampling → Tolerance → Help
```

## Responsibilities

- Create actions/tools/creators.
- Install translations and theme icons.
- Enable actions only for editable line/polygon layers.
- Keep action check states in sync with the active map tool.
- Deactivate tools when editing stops or layers are deleted.
- Remove every action/signal/widget on unload.

The class is intentionally a coordinator; geometry rules stay in creators/core.
