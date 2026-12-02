---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/reshape_creator.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 3d4bdd5c4b1b315eaebdad54dd0aa6254ecb63e707fbfce275b95e915688391e
note_lines: 216
---

# `gui/reshape_creator.py`

> [!abstract] One-line summary
> Reshapes line/polygon geometries crossed by a stroke, optionally filtered by selection, in one undo.

**Path**: `gui/reshape_creator.py` (216 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Reshape is an editing operation with QGIS-specific geometry semantics; it should not live in the map tool.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/reshape_creator.py"]
    THIS --> N0["gui_freehand_tool"]
    THIS --> N1["gui_layer_utils"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.core import Qgis, QgsFeatureRequest, QgsGeometry, QgsLineString, QgsMessageLog, QgsPoint
from ..core.constants import LOG_TAG, PLUGIN_NAME
from .layer_utils import is_layer_alive
from .texts import edit_mode_required_text, invalid_reshaped_geometry_text, layer_gone_text, no_feature_under_stroke_text, no_reshape_happened_text, reshape_edit_command_text, reshape_rejected_text, reshaped_count_text
```

| # | Observation |
|---|-------------|
| ① | Imports are kept at the layer boundary; `core/` must not import QGIS or Qt. |
| ② | GUI modules may import `qgis.core`, `qgis.gui` and `qgis.PyQt` only. |
| ③ | Module functions receive collaborators; they do not construct hidden global state. |

---

## 🏗️ Structure inventory

| Kind | Symbol | Signature / bases | Summary |
|---|---|---|---|
| `class` | `ReshapeCreator` | `ReshapeCreator` | Apply ``QgsGeometry.reshapeGeometry`` to the features under a stroke. |
| `method` | `ReshapeCreator.reshape` | `reshape(self, layer: Any, stroke_geometry: QgsGeometry)` | Reshape the features intersected by *stroke_geometry*. |

---

## 📖 Walkthrough

### `ReshapeCreator.reshape`

```python
reshape(self, layer: Any, stroke_geometry: QgsGeometry)
```

Reshape the features intersected by *stroke_geometry*.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| candidates | selection or bbox/stroke intersection |
| reshapeGeometry | per candidate |
| write | one edit command |

---

## 🧠 Contracts and edge cases

- A one-crossing stroke is ignored.
- Compare WKT to skip no-op Success results.

---

## 🧪 Associated tests

- `tests/integration/test_reshape_creator.py`

---

## 👀 Observations

> [!success] Strengths
> - Clear responsibility inside the Core/GUI split.
> - Public behavior is covered by the referenced tests.
> - Docstrings describe parameters and return values.

> [!warning] Points of attention
> - Keep the module free of unrelated responsibilities; the plugin coordinator should stay thin.
> - QGIS/Qt changes belong in `gui/qt_compat.py`, not in this module.

---

## 🔗 Related notes

- [[Index]] — source-code index
- [[gui_freehand_tool]]
- [[gui_layer_utils]]
