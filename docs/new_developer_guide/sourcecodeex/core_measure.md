---
tags:
  - freehand-digitize
  - code-walkthrough
  - core
aliases:
  - core/measure.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: cf383b1951e68c80d7f3c7831d2208b59c334a7b2ff328556f90be9a3b8d9fb1
note_lines: 35
---

# `core/measure.py`

> [!abstract] One-line summary
> Formats length and area values for the live overlay.

**Path**: `core/measure.py` (35 lines)
**Layer**: Core (QGIS-agnostic)
**Public surface**: 0 classes / 2 public functions

---

## 🎯 Why does this file exist?

Pure formatting is easy to test and keeps unit policy out of the map tool.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["core/measure.py"]
    THIS --> N0["gui_measure_overlay"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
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
| `function` | `format_length` | `format_length(value: float, unit: str='m')` | Return a compact length string. |
| `function` | `format_area` | `format_area(value: float, unit: str='m²')` | Return a compact area string. |

---

## 📖 Walkthrough

### `format_length`

```python
format_length(value: float, unit: str='m')
```

Return a compact length string.

### `format_area`

```python
format_area(value: float, unit: str='m²')
```

Return a compact area string.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| tool | computes metres/m² |
| format | chooses m/km or m²/ha |
| overlay | draws text |

---

## 🧠 Contracts and edge cases

- Switches to km at 1,000 m and ha at 10,000 m².

---

## 🧪 Associated tests

- `tests/core/test_measure.py`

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
- [[gui_measure_overlay]]
- [[core_geometry_rules]]
