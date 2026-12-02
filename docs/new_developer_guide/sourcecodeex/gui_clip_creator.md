---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/clip_creator.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 9518e74c67adaa969f0a97dd1bbec246b1e71bca4b9f8496a3f71a5ac55b2543
note_lines: 160
---

# `gui/clip_creator.py`

> [!abstract] One-line summary
> Replaces the target with `target.intersection(cutter)` and validates the result type.

**Path**: `gui/clip_creator.py` (160 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Clip is the natural sibling of difference but needs an explicit layer-type check.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/clip_creator.py"]
    THIS --> N0["gui_difference_dialog"]
    THIS --> N1["gui_difference_pick_tool"]
    THIS --> N2["gui_layer_utils"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.core import QgsGeometry, QgsMessageLog, QgsWkbTypes
from ..core.constants import LOG_TAG, PLUGIN_NAME
from .layer_utils import is_layer_alive
from .texts import clip_applied_text, clip_edit_command_text, clip_empty_text, clip_rejected_text, clip_type_text, difference_invalid_text, difference_no_overlap_text, difference_same_feature_text, edit_mode_required_text, layer_gone_text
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
| `class` | `ClipCreator` | `ClipCreator` | Replace the target geometry with ``target ∩ cutter``. |
| `method` | `ClipCreator.apply` | `apply(self, layer: Any, target_id: int, cutter_id: int)` | Update *target_id* with its intersection with *cutter_id*. |

---

## 📖 Walkthrough

### `ClipCreator.apply`

```python
apply(self, layer: Any, target_id: int, cutter_id: int)
```

Update *target_id* with its intersection with *cutter_id*.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| validate | target/cutter |
| intersection | QgsGeometry |
| type check | layer geometry type |
| write | one undo |

---

## 🧠 Contracts and edge cases

- Polygon clipped by a line is rejected for a polygon layer.
- Empty/invalid result leaves the target unchanged.

---

## 🧪 Associated tests

- `tests/integration/test_clip_creator.py`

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
- [[gui_difference_creator]]
- [[gui_difference_dialog]]
