# `core/settings.py`

> [!abstract] Persist tolerance and sampling
> `ToleranceStore` and `SamplingStore` wrap `QgsSettings` keys.

## Keys

| Store | Key | Meaning |
| :--- | :--- | :--- |
| Tolerance | `freehand_digitize/tolerance` | Layer-unit simplification |
| Sampling unit | `freehand_digitize/sampling/unit` | `pixels` or `layer` |
| Pixel distance | `freehand_digitize/sampling/pixels` | Device-pixel spacing |
| Layer distance | `freehand_digitize/sampling/layer` | Layer-unit spacing |

Legacy migration imports `freehandEdit/tolerance` once. Invalid or out-of-range
values fall back to defaults.
