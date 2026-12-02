---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/cursor.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 70677cc24d9f3b194e29b9de7351d58c8a185c123ee9b01abc0bf5b3202b2400
note_lines: 53
---

# `gui/cursor.py`

> [!abstract] One-line summary
> Builds the XPM pencil cursor with a cross-cursor fallback.

**Path**: `gui/cursor.py` (53 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 0 classes / 1 public function

---

## 🎯 Why does this file exist?

The map tool needs a distinctive cursor without external assets.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/cursor.py"]
    THIS --> N0["gui_freehand_tool"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from qgis.PyQt.QtGui import QCursor, QPixmap
from .qt_compat import CROSS_CURSOR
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
| `function` | `build_pencil_cursor` | `build_pencil_cursor()` | Return the pencil cursor, falling back to a cross cursor. |

---

## 📖 Walkthrough

### `build_pencil_cursor`

```python
build_pencil_cursor()
```

Return the pencil cursor, falling back to a cross cursor.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| build | XPM |
| fallback | CrossCursor |

---

## 🧠 Contracts and edge cases

- No behavior; keep it side-effect free.

---

## 🧪 Associated tests

- `tests/integration/test_freehand_tool.py`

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
