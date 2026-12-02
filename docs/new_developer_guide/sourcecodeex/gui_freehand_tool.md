---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/freehand_tool.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 14270c2fe95c8a4b001f0576750961a47aac381ee3631572a9170998c24aa997
note_lines: 428
---

# `gui/freehand_tool.py`

> [!abstract] One-line summary
> The QgsMapTool that records strokes, draws the rubber band, snaps vertices, measures and emits layer-CRS geometry.

**Path**: `gui/freehand_tool.py` (428 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

It is the only place that translates canvas events into recorded stroke data; creators stay UI-independent.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/freehand_tool.py"]
    THIS --> N0["core_stroke"]
    THIS --> N1["core_measure"]
    THIS --> N2["gui_geometry_factory"]
    THIS --> N3["gui_measure_overlay"]
    THIS --> N4["gui_layer_utils"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.core import QgsDistanceArea, QgsMessageLog, QgsPointXY, QgsProject, QgsUnitTypes
from qgis.gui import QgsMapTool, QgsRubberBand
from qgis.PyQt.QtCore import QCoreApplication, pyqtSignal
from qgis.PyQt.QtGui import QColor
from ..core.constants import LOG_TAG, PLUGIN_NAME
from ..core.geometry_rules import KIND_LINE, KIND_POLYGON, KIND_UNKNOWN, geometry_kind, has_enough_points, is_supported_geometry
from ..core.measure import format_area, format_length
from ..core.stroke import SamplingOptions, StrokeRecorder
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
| `class` | `FreehandTool` | `FreehandTool(QgsMapTool)` | Drag-to-draw tool for line and polygon layers. |
| `method` | `FreehandTool.setIgnoreClick` | `setIgnoreClick(self, ignore: bool)` | Ignore canvas clicks while a modal dialog is open. |
| `method` | `FreehandTool.is_drawing` | `is_drawing(self)` | Return whether a stroke is currently in progress. |
| `method` | `FreehandTool.cancel_stroke` | `cancel_stroke(self)` | Discard the current stroke and hide the rubber band. |
| `method` | `FreehandTool.activate` | `activate(self)` | Apply the pencil cursor when QGIS activates the tool. |
| `method` | `FreehandTool.deactivate` | `deactivate(self)` | Cancel an unfinished stroke when QGIS switches tools. |
| `method` | `FreehandTool.canvasPressEvent` | `canvasPressEvent(self, event: Any)` | Start a stroke, or ignore repeat/secondary presses. |
| `method` | `FreehandTool.canvasMoveEvent` | `canvasMoveEvent(self, event: Any)` | Record a vertex when the pointer moved far enough. |
| `method` | `FreehandTool.canvasReleaseEvent` | `canvasReleaseEvent(self, event: Any)` | Finish the stroke on any button release (upstream behaviour). |
| `method` | `FreehandTool.keyPressEvent` | `keyPressEvent(self, event: Any)` | Track CTRL for snapping and handle Escape. |
| `method` | `FreehandTool.keyReleaseEvent` | `keyReleaseEvent(self, event: Any)` | Stop snapping when CTRL is released. |

---

## 📖 Walkthrough

### `FreehandTool.setIgnoreClick`

```python
setIgnoreClick(self, ignore: bool)
```

Ignore canvas clicks while a modal dialog is open.

### `FreehandTool.is_drawing`

```python
is_drawing(self)
```

Return whether a stroke is currently in progress.

### `FreehandTool.cancel_stroke`

```python
cancel_stroke(self)
```

Discard the current stroke and hide the rubber band.

### `FreehandTool.activate`

```python
activate(self)
```

Apply the pencil cursor when QGIS activates the tool.

### `FreehandTool.deactivate`

```python
deactivate(self)
```

Cancel an unfinished stroke when QGIS switches tools.

### `FreehandTool.canvasPressEvent`

```python
canvasPressEvent(self, event: Any)
```

Start a stroke, or ignore repeat/secondary presses.

### `FreehandTool.canvasMoveEvent`

```python
canvasMoveEvent(self, event: Any)
```

Record a vertex when the pointer moved far enough.

### `FreehandTool.canvasReleaseEvent`

```python
canvasReleaseEvent(self, event: Any)
```

Finish the stroke on any button release (upstream behaviour).

### `FreehandTool.keyPressEvent`

```python
keyPressEvent(self, event: Any)
```

Track CTRL for snapping and handle Escape.

### `FreehandTool.keyReleaseEvent`

```python
keyReleaseEvent(self, event: Any)
```

Stop snapping when CTRL is released.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| press | validate layer/edit mode; start recorder |
| move | sample + measure |
| release | add_final + geometryFinished |

---

## 🧠 Contracts and edge cases

- Use `toLayerCoordinates`, never `event.mapPoint()`.
- Ctrl snaps first and last vertex.
- Modes: create, reshape, split.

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
- [[core_stroke]]
- [[gui_geometry_factory]]
- [[gui_measure_overlay]]
