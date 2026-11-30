# Lifecycle

> [!abstract] initGui → unload
> The plugin owns actions, tools, the spinbox, translators and theme icons.

## Init

1. Install translations and settings stores.
2. Create tools and creators.
3. Create actions; apply themed icons.
4. Build toolbar in the approved order.
5. Connect layer/tool/theme signals.

## Runtime

- `currentLayerChanged` updates enablement.
- `mapToolSet` keeps action check states in sync.
- Stopping editing cancels strokes and disables actions.
- `themeChanged` refreshes icons.

## Unload

Disconnect signals, deactivate tools, remove actions from toolbar/menus, remove
the translator and release references. `sip.isdeleted` guards prevent calls on
deleted layers.
