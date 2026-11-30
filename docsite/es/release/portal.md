# Release al portal

> [!abstract] Subida manual
> Los plugins QGIS se distribuyen por plugins.qgis.org.

## Orden

1. 2.1.0 debe estar aprobada en el portal.
2. Subir versión y escribir la nota.
3. Construir/validar el ZIP con `make zip`.
4. Ejecutar security y Qt6.
5. Etiquetar y publicar el GitHub Release.
6. Subir el ZIP manualmente al portal.
7. Esperar aprobación antes de anunciar.

Portal: <https://plugins.qgis.org/plugins/freehand_digitize/>. Plugin ID: `7091`.
No reconstruyas un ZIP ya aprobado para una subida nueva.
