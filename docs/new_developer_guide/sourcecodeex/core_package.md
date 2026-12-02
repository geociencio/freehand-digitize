---
tags:
  - freehand-digitize
  - code-walkthrough
  - core
aliases:
  - core/__init__.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 3e410a1ffa37fb01a455b9921cf89a88d320943149158dc935a30cbffebea860
note_lines: 7
---

# `core/__init__.py`

> [!abstract] One-line summary
> Marks the QGIS/Qt-free business layer; intentionally has no re-exports.

**Path**: `core/__init__.py` (7 lines)
**Layer**: Core (QGIS-agnostic)
**Public surface**: 0 classes / 0 public functions

---

## 🎯 Why does this file exist?

The empty package documents the architectural boundary and keeps imports explicit.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["core/__init__.py"]
    THIS --> N0["core_geometry_rules"]
    THIS --> N1["core_stroke"]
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
| — | — | — | — |

---

## 📖 Walkthrough

The module is primarily declarative; inspect the inventory and imports above.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| Import | pure modules only |
| Test | runs without QGIS |

---

## 🧠 Contracts and edge cases

- Never add a QGIS or Qt import to this package.

---

## 🧪 Associated tests

- `tests/core`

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
- [[core_geometry_rules]]
- [[core_stroke]]
