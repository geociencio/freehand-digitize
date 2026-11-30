# Tests de integración

> [!abstract] QGIS real, capas en memoria
> `make test-qgis` crea `QgsApplication`, capas y una interfaz falsa.

## Qué se ejercita

- eventos, snapping, muestreo y medidas;
- creadores de entidad/reforma/diferencia/recorte/división;
- diálogos y selección con dos clics;
- init/unload, habilitación y capas borradas;
- iconos, tooltips y carga de traducciones.

No se toca el perfil del usuario. Una capa borrada se representa con un `QObject`
borrado; el código debe rechazarla antes de llamar a QGIS.

`tests/run_integration.py` procesa `DeferredDelete` para evitar cierres inestables.
