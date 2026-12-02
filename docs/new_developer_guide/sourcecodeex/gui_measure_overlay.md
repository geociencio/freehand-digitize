---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/measure_overlay.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 2e1be5d291884c383b0694296d59676c42ffb9ef13389df066bcc54c8d46c12b
note_lines: 81
---

# `gui/measure_overlay.py`

> [!abstract] One-line summary
> A QgsMapCanvasItem that draws the live length/area text near the cursor.

**Path**: `gui/measure_overlay.py` (81 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Keeps display-only measurement UI separate from the map tool and core formatting.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/measure_overlay.py"]
    THIS --> N0["core_measure"]
    THIS --> N1["gui_freehand_tool"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.gui import QgsMapCanvasItem
from qgis.PyQt.QtCore import QPointF, QRectF
from qgis.PyQt.QtGui import QColor, QFont
from .qt_compat import ALIGN_LEFT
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
| `class` | `MeasureOverlay` | `MeasureOverlay(QgsMapCanvasItem)` | Draw a measurement label near the cursor. |
| `method` | `MeasureOverlay.text` | `text(self)` | Return the current label text. |
| `method` | `MeasureOverlay.set_measure` | `set_measure(self, text: str, position: Any)` | Update the label and its device position. |
| `method` | `MeasureOverlay.clear` | `clear(self)` | Hide the label. |
| `method` | `MeasureOverlay.paint` | `paint(self, painter: Any, option: Any, widget: Any=None)` | Paint the label with a light background. |
| `method` | `MeasureOverlay.boundingRect` | `boundingRect(self)` | Return a conservative bounding rectangle. |

---

## 📖 Walkthrough

### `MeasureOverlay.text`

```python
text(self)
```

Return the current label text.

### `MeasureOverlay.set_measure`

```python
set_measure(self, text: str, position: Any)
```

Update the label and its device position.

### `MeasureOverlay.clear`

```python
clear(self)
```

Hide the label.

### `MeasureOverlay.paint`

```python
paint(self, painter: Any, option: Any, widget: Any=None)
```

Paint the label with a light background.

### `MeasureOverlay.boundingRect`

```python
boundingRect(self)
```

Return a conservative bounding rectangle.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| tool | computes value |
| overlay | sets text/position |
| paint | draws label |

---

## 🧠 Contracts and edge cases

- Hide on finish/cancel.
- Never persist or mutate geometry.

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
- [[core_measure]]
- [[gui_freehand_tool]]
