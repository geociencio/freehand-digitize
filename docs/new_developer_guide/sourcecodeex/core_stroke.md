---
tags:
  - freehand-digitize
  - code-walkthrough
  - core
aliases:
  - core/stroke.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: a4bb891570cf67cd9be3e9a264d7e3d7fd01ba8005e464b6e32b17f2e0973826
note_lines: 160
---

# `core/stroke.py`

> [!abstract] One-line summary
> `SamplingOptions` and `StrokeRecorder` decide which pointer positions become vertices.

**Path**: `core/stroke.py` (160 lines)
**Layer**: Core (QGIS-agnostic)
**Public surface**: 2 classes / 0 public functions

---

## 🎯 Why does this file exist?

Sampling and the final-point exception are pure rules shared by create/reshape/split.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["core/stroke.py"]
    THIS --> N0["gui_freehand_tool"]
    THIS --> N1["gui_geometry_factory"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from dataclasses import dataclass, field
from .constants import DEFAULT_SAMPLE_LAYER, MAX_STROKE_POINTS, MIN_SAMPLE_PIXELS, SAMPLE_UNIT_LAYER, SAMPLE_UNIT_PX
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
| `class` | `SamplingOptions` | `SamplingOptions` | Vertex thinning options. |
| `class` | `StrokeRecorder` | `StrokeRecorder` | Accumulate the vertices of one freehand stroke. |
| `method` | `StrokeRecorder.reset` | `reset(self)` | Forget the current stroke. |
| `method` | `StrokeRecorder.start` | `start(self, layer_point: tuple[float, float], device_point: tuple[float, float])` | Begin a new stroke with its first vertex. |
| `method` | `StrokeRecorder.add` | `add(self, layer_point: tuple[float, float], device_point: tuple[float, float])` | Append a vertex when it is far enough from the previous one. |
| `method` | `StrokeRecorder.add_final` | `add_final(self, layer_point: tuple[float, float], device_point: tuple[float, float])` | Append the final vertex even inside the sampling threshold. |
| `method` | `StrokeRecorder.points` | `points(self)` | Return a copy of the recorded layer-space vertices. |
| `method` | `StrokeRecorder.is_empty` | `is_empty(self)` | Return whether no vertex has been recorded. |

---

## 📖 Walkthrough

### `StrokeRecorder.reset`

```python
reset(self)
```

Forget the current stroke.

### `StrokeRecorder.start`

```python
start(self, layer_point: tuple[float, float], device_point: tuple[float, float])
```

Begin a new stroke with its first vertex.

### `StrokeRecorder.add`

```python
add(self, layer_point: tuple[float, float], device_point: tuple[float, float])
```

Append a vertex when it is far enough from the previous one.

### `StrokeRecorder.add_final`

```python
add_final(self, layer_point: tuple[float, float], device_point: tuple[float, float])
```

Append the final vertex even inside the sampling threshold.

### `StrokeRecorder.points`

```python
points(self)
```

Return a copy of the recorded layer-space vertices.

### `StrokeRecorder.is_empty`

```python
is_empty(self)
```

Return whether no vertex has been recorded.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| add | threshold + duplicate check |
| add_final | bypass threshold for Ctrl snap |
| points | geometry factory |

---

## 🧠 Contracts and edge cases

- `add_final` still rejects exact duplicates and respects the cap.
- No QGIS/Qt import.

---

## 🧪 Associated tests

- `tests/core/test_stroke.py`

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
- [[gui_geometry_factory]]
