---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/geometry_factory.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: c013719339d26101e8852336576a671982fd2ae64b3e3a6e94f70bd962c0d1d9
note_lines: 37
---

# `gui/geometry_factory.py`

> [!abstract] One-line summary
> Converts recorded points into a QgsGeometry line or closed polygon.

**Path**: `gui/geometry_factory.py` (37 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 0 classes / 1 public function

---

## 🎯 Why does this file exist?

Geometry construction is isolated from layer mutation and event handling.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/geometry_factory.py"]
    THIS --> N0["core_geometry_rules"]
    THIS --> N1["core_stroke"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from collections.abc import Sequence
from qgis.core import QgsGeometry, QgsPointXY
from ..core.constants import MIN_POLYGON_RING_POINTS
from ..core.geometry_rules import KIND_POLYGON, close_ring, to_xy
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
| `function` | `build_geometry` | `build_geometry(points: Sequence[object], kind: str)` | Build a line or polygon geometry from stroke points. |

---

## 📖 Walkthrough

### `build_geometry`

```python
build_geometry(points: Sequence[object], kind: str)
```

Build a line or polygon geometry from stroke points.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| points | list of (x,y) |
| kind | line/polygon |
| QgsGeometry | returned |

---

## 🧠 Contracts and edge cases

- A line needs two points; a polygon needs three distinct points.

---

## 🧪 Associated tests

- `tests/integration/test_geometry_factory.py`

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
- [[gui_feature_creator]]
