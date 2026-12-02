---
tags:
  - freehand-digitize
  - code-walkthrough
  - core
aliases:
  - core/geometry_rules.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 3027858c6526c3bbe6247c34c9b7749530939e2b3869da19711be276f3afef97
note_lines: 178
---

# `core/geometry_rules.py`

> [!abstract] One-line summary
> Pure predicates for supported layers, geometry kind, vertex minimums, tolerance and point conversion.

**Path**: `core/geometry_rules.py` (178 lines)
**Layer**: Core (QGIS-agnostic)
**Public surface**: 0 classes / 9 public functions

---

## 🎯 Why does this file exist?

Keeps geometry policy testable without QGIS and prevents scattered magic checks in the GUI.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["core/geometry_rules.py"]
    THIS --> N0["core_constants"]
    THIS --> N1["core_measure"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
import math
from collections.abc import Sequence
from typing import Any
from .constants import MIN_LINE_POINTS, MIN_POLYGON_POINTS, TOLERANCE_MAX, TOLERANCE_MIN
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
| `function` | `geometry_kind` | `geometry_kind(geometry_type: Any)` | Return ``"point"``, ``"line"``, ``"polygon"`` or ``"unknown"``. |
| `function` | `is_supported_geometry` | `is_supported_geometry(geometry_type: Any)` | Return whether freehand drawing supports *geometry_type*. |
| `function` | `is_supported_kind` | `is_supported_kind(kind: str)` | Return whether a kind produced by :func:`geometry_kind` is drawable. |
| `function` | `min_vertex_count` | `min_vertex_count(kind: str)` | Return the minimum number of stroke points required for *kind*. |
| `function` | `has_enough_points` | `has_enough_points(points: Sequence[Any], kind: str)` | Return whether *points* can produce a valid geometry of *kind*. |
| `function` | `clamp_tolerance` | `clamp_tolerance(value: Any)` | Clamp a tolerance to the supported range. |
| `function` | `effective_tolerance` | `effective_tolerance(tolerance: Any, is_geographic: bool)` | Return the tolerance actually applied to a layer. |
| `function` | `close_ring` | `close_ring(points: Sequence[Any])` | Return the points as ``(x, y)`` tuples with the first point repeated. |
| `function` | `to_xy` | `to_xy(points: Sequence[Any])` | Return every point as an ``(x, y)`` tuple without closing the ring. |

---

## 📖 Walkthrough

### `geometry_kind`

```python
geometry_kind(geometry_type: Any)
```

Return ``"point"``, ``"line"``, ``"polygon"`` or ``"unknown"``.

### `is_supported_geometry`

```python
is_supported_geometry(geometry_type: Any)
```

Return whether freehand drawing supports *geometry_type*.

### `is_supported_kind`

```python
is_supported_kind(kind: str)
```

Return whether a kind produced by :func:`geometry_kind` is drawable.

### `min_vertex_count`

```python
min_vertex_count(kind: str)
```

Return the minimum number of stroke points required for *kind*.

### `has_enough_points`

```python
has_enough_points(points: Sequence[Any], kind: str)
```

Return whether *points* can produce a valid geometry of *kind*.

### `clamp_tolerance`

```python
clamp_tolerance(value: Any)
```

Clamp a tolerance to the supported range.

### `effective_tolerance`

```python
effective_tolerance(tolerance: Any, is_geographic: bool)
```

Return the tolerance actually applied to a layer.

### `close_ring`

```python
close_ring(points: Sequence[Any])
```

Return the points as ``(x, y)`` tuples with the first point repeated.

### `to_xy`

```python
to_xy(points: Sequence[Any])
```

Return every point as an ``(x, y)`` tuple without closing the ring.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| layer type | geometry_kind/is_supported |
| points | has_enough_points/minimum |
| CRS | effective_tolerance |

---

## 🧠 Contracts and edge cases

- Geographic CRS forces effective tolerance 0.
- Polygon rings are closed in `to_xy`/`close_ring`.

---

## 🧪 Associated tests

- `tests/core/test_geometry_rules.py`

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
- [[core_constants]]
- [[core_measure]]
- [[gui_geometry_factory]]
