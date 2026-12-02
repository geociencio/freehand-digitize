---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/difference_creator.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: fb6ed7e0b879622bb3137a7cd805110107cf262dfd6fba7fbb262265aa321a64
note_lines: 136
---

# `gui/difference_creator.py`

> [!abstract] One-line summary
> Replaces the target with `target.difference(cutter)`; attributes stay, cutter untouched.

**Path**: `gui/difference_creator.py` (136 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Binary geometry editing is reused by the difference and clip flows.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/difference_creator.py"]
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
from qgis.core import QgsGeometry, QgsMessageLog
from ..core.constants import LOG_TAG, PLUGIN_NAME
from .texts import difference_applied_text, difference_edit_command_text, difference_empty_text, difference_invalid_text, difference_no_overlap_text, difference_rejected_text, difference_same_feature_text, edit_mode_required_text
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
| `class` | `DifferenceCreator` | `DifferenceCreator` | Subtract a cutter feature from a target feature. |
| `method` | `DifferenceCreator.apply` | `apply(self, layer: Any, target_id: int, cutter_id: int)` | Update *target_id* with ``target.difference(cutter)``. |

---

## 📖 Walkthrough

### `DifferenceCreator.apply`

```python
apply(self, layer: Any, target_id: int, cutter_id: int)
```

Update *target_id* with ``target.difference(cutter)``.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| validate | target/cutter |
| difference | QgsGeometry |
| write | changeGeometry in one undo |

---

## 🧠 Contracts and edge cases

- No overlap is informational, not an empty undo.
- Invalid/empty results leave the target unchanged.

---

## 🧪 Associated tests

- `tests/integration/test_difference_creator.py`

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
- [[gui_clip_creator]]
- [[gui_difference_dialog]]
