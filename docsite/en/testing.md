# Testing

> [!abstract] 183 tests
> 70 unit tests run without QGIS; 113 integration tests need a real QGIS.

## Suites

| Layer | Path | Requires QGIS | What it proves |
| :--- | :--- | :---: | :--- |
| Unit | `tests/core`, `tests/test_*` | No | geometry rules, stroke, settings, formatting, help HTML |
| Integration | `tests/integration` | Yes | tool, creators, dialogs, plugin lifecycle, icons, i18n |

## Commands

```bash
make test          # unit only
make test-qgis     # host QGIS
make docker-test   # QGIS container
make pre-release   # all blocking gates
```

## Environments

- QGIS 4.2.2 / Qt6.
- QGIS 3.28 / Qt5 (Docker).
- `qgis/qgis:latest` / Qt5.

## Test map

| Area | Main tests |
| :--- | :--- |
| Drawing | `test_freehand_tool`, `test_geometry_factory`, `test_feature_creator` |
| Editing | `test_difference_creator`, `test_clip_creator`, `test_reshape_creator`, `test_split_creator` |
| UI | `test_difference_dialog`, `test_difference_pick_tool`, `test_sampling_dialog` |
| Lifecycle | `test_plugin`, `test_qgis_gate` |
| Docs | `test_help_html`, `test_i18n_catalogs`, `test_text_tooltips` |

Integration tests create memory layers and a fake `QgisInterface`; they never
touch the user profile.
