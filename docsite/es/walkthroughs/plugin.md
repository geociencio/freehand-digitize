# `freehand_plugin.py`

> [!abstract] Cableado y ciclo de vida
> Posee acciones, toolbar, herramientas, habilitación y unload.

## Orden de toolbar

```text
Add → Reshape → Difference/cut → Clip → Split → Sampling → Tolerance → Help
```

## Responsabilidades

- Crear acciones/herramientas/creadores.
- Instalar traducciones e iconos del tema.
- Habilitar solo capas editables de línea/polígono.
- Sincronizar checks con la herramienta activa.
- Desactivar herramientas al parar edición o borrar capas.
- Quitar acciones/señales/widgets en unload.

La clase coordina; las reglas geométricas viven en core/creadores.
