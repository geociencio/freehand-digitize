---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/qt_compat.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 225ca5b90819f897b4a04ab80a0490e0eedc52f2130590f6484aaa2895542660
note_lines: 68
---

# `gui/qt_compat.py`

> [!abstract] One-line summary
> Scoped Qt constants and dialog execution shared by Qt5/Qt6.

**Path**: `gui/qt_compat.py` (68 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 0 classes / 1 public function

---

## 🎯 Why does this file exist?

PyQt5 and PyQt6 differ in enum shape and QAction location; new code must not use flat enums.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/qt_compat.py"]
    THIS --> N0["freehand_plugin"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.core import Qgis, QgsPointLocator, QgsWkbTypes
from qgis.PyQt.QtCore import Qt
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
| `function` | `exec_dialog` | `exec_dialog(dialog: Any)` | Execute a QGIS dialog and return whether it was accepted. |

---

## 📖 Walkthrough

### `exec_dialog`

```python
exec_dialog(dialog: Any)
```

Execute a QGIS dialog and return whether it was accepted.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| import | compat constants |
| use | actions/events/dialogs |

---

## 🧠 Contracts and edge cases

- Keep all Qt-version branches here.
- Qt6 checker must stay green.

---

## 🧪 Associated tests

- `tests/integration/test_plugin.py`
- `tests/integration/test_icons.py`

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
- [[freehand_plugin]]
