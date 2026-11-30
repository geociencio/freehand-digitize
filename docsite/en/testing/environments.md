# Test environments

> [!abstract] Three QGIS lines
> The same suite runs on QGIS 4.2/Qt6, QGIS 3.28/Qt5 and the latest container.

| Environment | Command | Notes |
| :--- | :--- | :--- |
| Host QGIS 4.2 | `make test-qgis` | Qt6; primary development |
| QGIS 3.28 | Docker `release-3_28` | Qt5; minimum supported |
| Latest container | `make docker-test` | Qt5; CI image |

`QGIS_PYTHON` selects the interpreter; `REQUIRE_QGIS=1` makes skipped tests fail.
`make pre-release` runs the full blocking set.
