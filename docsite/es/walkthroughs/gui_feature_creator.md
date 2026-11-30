# `gui/feature_creator.py`

> [!abstract] Geometría → entidad persistida
> Simplifica, valida, abre el formulario e inserta en un solo deshacer.

## Flujo

1. Simplificar con la tolerancia efectiva.
2. Validar o corregir solo con consentimiento.
3. Crear entidad con defaults del proveedor.
4. Abrir formulario si está activo; cancelar limpiamente.
5. `beginEditCommand` → `addFeature` → `endEditCommand`.
6. Repintar y registrar errores.

Gestiona capas borradas y rechazos sin dejar comandos de edición abiertos.
