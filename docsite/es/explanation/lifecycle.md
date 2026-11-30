# Ciclo de vida

> [!abstract] initGui → unload
> El plugin posee acciones, herramientas, spinbox, traductores e iconos.

## Inicio

1. Instalar traducciones y stores de ajustes.
2. Crear herramientas y creadores.
3. Crear acciones y aplicar iconos del tema.
4. Montar la toolbar en el orden aprobado.
5. Conectar señales de capa, herramienta y tema.

## Runtime

- `currentLayerChanged` actualiza la habilitación.
- `mapToolSet` sincroniza los estados de las acciones.
- Detener la edición cancela trazos y deshabilita acciones.
- `themeChanged` refresca los iconos.

## Unload

Desconectar señales, desactivar herramientas, quitar acciones de toolbar/menús,
eliminar el traductor y liberar referencias. Las guardias `sip.isdeleted` evitan
llamar a capas borradas.
