# Entornos de test

> [!abstract] Tres líneas QGIS
> La misma suite corre en QGIS 4.2/Qt6, QGIS 3.28/Qt5 y el contenedor latest.

| Entorno | Comando | Notas |
| :--- | :--- | :--- |
| QGIS 4.2 host | `make test-qgis` | Qt6; desarrollo principal |
| QGIS 3.28 | Docker `release-3_28` | Qt5; mínimo soportado |
| Contenedor latest | `make docker-test` | Qt5; imagen CI |

`QGIS_PYTHON` selecciona el intérprete; `REQUIRE_QGIS=1` hace fallar los tests
omitidos. `make pre-release` ejecuta el conjunto bloqueante.
