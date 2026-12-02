---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/difference_pick_tool.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: ffbe79171de684277e02094459d883b9c9b17c5518ca6a49062c8e4367c96d83
note_lines: 92
---

# `gui/difference_pick_tool.py`

> [!abstract] One-line summary
> A two-click QgsMapTool that emits target, cutter, duplicate and cancel signals.

**Path**: `gui/difference_pick_tool.py` (92 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Clip and difference share the same selection interaction; the tool owns only picking, not editing.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/difference_pick_tool.py"]
    THIS --> N0["gui_difference_dialog"]
    THIS --> N1["freehand_plugin"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.core import QgsFeature
from qgis.gui import QgsMapToolIdentifyFeature
from qgis.PyQt.QtCore import pyqtSignal
from .qt_compat import KEY_ESCAPE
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
| `class` | `DifferencePickTool` | `DifferencePickTool(QgsMapToolIdentifyFeature)` | Pick a target and a cutter on one layer. |
| `method` | `DifferencePickTool.keyPressEvent` | `keyPressEvent(self, event: Any)` | Cancel the pick on Esc. |
| `method` | `DifferencePickTool.reset` | `reset(self)` | Forget the picked target. |

---

## 📖 Walkthrough

### `DifferencePickTool.keyPressEvent`

```python
keyPressEvent(self, event: Any)
```

Cancel the pick on Esc.

### `DifferencePickTool.reset`

```python
reset(self)
```

Forget the picked target.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| click 1 | targetPicked |
| click 2 | featuresPicked |
| Esc | pickCancelled |

---

## 🧠 Contracts and edge cases

- Accept valid negative/zero edit-buffer FIDs.
- Do not create a feature or mutate a layer here.

---

## 🧪 Associated tests

- `tests/integration/test_difference_pick_tool.py`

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
- [[gui_difference_dialog]]
- [[gui_difference_creator]]
- [[freehand_plugin]]
