# Tests walkthrough

> [!abstract] What each suite protects
> Unit tests cover pure rules; integration tests cover QGIS behavior.

| Suite | Protects |
| :--- | :--- |
| Core | Geometry rules, sampling, settings, formatting |
| Drawing | Tool events, snapping, creation |
| Editing | Difference, clip, split, reshape |
| UI | Dialogs, picking, sampling, tooltips |
| Lifecycle | Plugin init/unload, deleted layers |
| Docs | Help HTML, catalogs, metadata, release notes |

Tests use memory layers and a fake `QgisInterface`; integration tests require a
real QGIS and are skipped otherwise.
