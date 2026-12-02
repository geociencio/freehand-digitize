---
tags:
  - freehand-digitize
  - code-walkthrough
  - core
aliases:
  - core/constants.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 72f3b9edf2f673c32de2c1f44c8891f7adbd84819c9b9ee23e36210aae66d826
note_lines: 54
---

# `core/constants.py`

> [!abstract] One-line summary
> Plugin identity, logging tag and tolerance bounds shared by the GUI and tests.

**Path**: `core/constants.py` (54 lines)
**Layer**: Core (QGIS-agnostic)
**Public surface**: 0 classes / 0 public functions

---

## 🎯 Why does this file exist?

Centralizes values that must stay stable across actions, settings, validation and diagnostics.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["core/constants.py"]
    THIS --> N0["core_geometry_rules"]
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
| `constant` | `PLUGIN_NAME` / `PLUGIN_ID` | string | Identity used by logs and actions. |
| `constant` | `TOLERANCE_KEY` / `LEGACY_TOLERANCE_KEY` | string | Current and migrated QSettings keys. |
| `constant` | `TOLERANCE_MIN/MAX/STEP` | float | Spin-box contract. |
| `constant` | `MIN_SAMPLE_PIXELS` / `MAX_STROKE_POINTS` | int/float | Sampling safety limits. |
| `constant` | `SAMPLE_UNIT_*` / `SAMPLE_*_KEY` | string | Sampling units and persistence keys. |
| `constant` | `MIN_LINE_POINTS` / `MIN_POLYGON_POINTS` | int | Geometry minimums. |

---

## 📖 Walkthrough

The module is primarily declarative; inspect the inventory and imports above.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| Import | plain values |
| Use | GUI/actions/settings |

---

## 🧠 Contracts and edge cases

- No QGIS/Qt imports.
- Tolerance limits are part of the public contract.

---

## 🧪 Associated tests

- `tests/core/test_constants.py`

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
- [[core_package]]
- [[core_geometry_rules]]
