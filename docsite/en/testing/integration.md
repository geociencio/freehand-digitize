# Integration tests

> [!abstract] Real QGIS, memory layers
> `make test-qgis` creates a `QgsApplication`, memory layers and a fake interface.

## What is exercised

- map tool events, snapping, sampling and measurement;
- feature/reshape/difference/clip/split creators;
- dialogs and the two-click pick tool;
- plugin init/unload, layer enablement and deleted layers;
- icons, tooltips and translation loading.

Integration tests do not touch the user profile. A deleted layer is represented by
a deleted `QObject`; the code must reject it before any QGIS call.

`tests/run_integration.py` processes `DeferredDelete` events to avoid Qt teardown
crashes.
