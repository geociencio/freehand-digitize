# Flujo de datos

> [!abstract] Del puntero a la entidad
> La herramienta captura coordenadas de capa; los creadores las convierten en ediciones QGIS.

```mermaid
flowchart LR
    P[Puntero] --> T[FreehandTool]
    T --> R[StrokeRecorder]
    R --> G[Geometría]
    G --> C[Creador]
    C --> E[QgsEditCommand]
```

| Paso | Entrada | Salida |
| :--- | :--- | :--- |
| Pulsar | Evento + capa | Primer punto de capa |
| Mover | Punto de dispositivo | Puntos muestreados |
| Soltar | Punto final | `geometryFinished` |
| Crear | Geometría + capa | Entidad + formulario |
| Editar | Target/cutter/trazo | Entidad(s) actualizada(s) |

Un cambio de capa no redirige un trazo en curso: se usa la capa capturada al pulsar.
