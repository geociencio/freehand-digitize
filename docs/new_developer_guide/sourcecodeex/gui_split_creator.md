---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/split_creator.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 50cf2c31cb9e025acd94c81c2026d70a139ff68e8885a4542cc5df0560b4a381
note_lines: 130
---

# `gui/split_creator.py`

> [!abstract] One-line summary
> Splits exactly one selected feature with a stroke, copies attributes and writes one undo command.

**Path**: `gui/split_creator.py` (130 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Splitting changes feature count, so it needs a strict selection and explicit edit-command ownership.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/split_creator.py"]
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
from qgis.core import Qgis, QgsFeature, QgsMessageLog, QgsVectorLayerUtils
from ..core.constants import LOG_TAG, PLUGIN_NAME
from .layer_utils import is_layer_alive
from .texts import edit_mode_required_text, layer_gone_text, split_applied_text, split_edit_command_text, split_no_result_text, split_select_one_text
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
| `class` | `SplitCreator` | `SplitCreator` | Split exactly one selected feature at a stroke. |
| `method` | `SplitCreator.split` | `split(self, layer: Any, stroke_geometry: Any)` | Split the selected feature and return whether it changed. |

---

## 📖 Walkthrough

### `SplitCreator.split`

```python
split(self, layer: Any, stroke_geometry: Any)
```

Split the selected feature and return whether it changed.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| selection | exactly one |
| splitGeometry | parts |
| change original | + add parts |
| end command | one undo |

---

## 🧠 Contracts and edge cases

- Requires exactly one selected feature.
- Original and new parts share the same attributes.

---

## 🧪 Associated tests

- `tests/integration/test_split_creator.py`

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
