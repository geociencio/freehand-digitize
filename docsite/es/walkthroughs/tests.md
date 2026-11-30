# Recorrido de tests

> [!abstract] Qué protege cada suite
> Unitarios cubren reglas puras; integración cubre QGIS.

| Suite | Protege |
| :--- | :--- |
| Core | Reglas, muestreo, ajustes, formato |
| Dibujo | Eventos, snapping, creación |
| Edición | Diferencia, recorte, división, reforma |
| UI | Diálogos, selección, muestreo, tooltips |
| Ciclo de vida | Init/unload, capas borradas |
| Docs | Ayuda HTML, catálogos, metadata, notas |

Se usan capas en memoria y un `QgisInterface` falso; la integración requiere QGIS.
