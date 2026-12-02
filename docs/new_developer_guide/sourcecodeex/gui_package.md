---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/__init__.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 17a2f680d78e34e35b2bf5950f33872ad372602ef9b21a8e741332fff2dd63fd
note_lines: 3
---

# `gui/__init__.py`

> [!abstract] One-line summary
> Marks the PyQGIS/Qt layer; it deliberately has no re-exports.

**Path**: `gui/__init__.py` (3 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 0 classes / 0 public functions

---

## 🎯 Why does this file exist?

It separates the QGIS/Qt package from `core/`. Importing `gui` signals that the
caller is entering the boundary where `qgis.core`, `qgis.gui` and `qgis.PyQt`
are allowed; `core/` must never import it.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/__init__.py"]
    THIS --> N0["gui_freehand_tool"]
    THIS --> N1["gui_feature_creator"]
    THIS --> N2["gui_qt_compat"]
```

> [!tip] How to read
> The package is a boundary marker; concrete collaborators live in the modules.

---

## 📦 Imports — architectural reading

```python
# (no imports)
```

| # | Observation |
|---|-------------|
| ① | No QGIS imports at package import time. |
| ② | No side effects or hidden singletons. |
| ③ | Concrete GUI modules import their own dependencies explicitly. |

---

## 🏗️ Structure inventory

| Kind | Symbol | Signature / bases | Summary |
|---|---|---|---|
| — | — | — | Package marker; no public symbols. |

---

## 📖 Walkthrough

The module is declarative. Its job is to make the layer boundary obvious in
imports and in the test layout (`tests/integration` requires QGIS; `tests/core`
does not).

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| Import | caller enters the QGIS/Qt layer |
| Runtime | concrete `gui/*` modules do the work |

---

## 🧠 Contracts and edge cases

- Never put QGIS/Qt imports in `core/`.
- Keep package `__init__` files free of side effects.
- Import concrete GUI modules explicitly so dependencies stay visible.

---

## 🧪 Associated tests

- `tests/integration/` — all QGIS-dependent behavior
- `tests/core/` — the mock-free counterpart

---

## 👀 Observations

> [!success] Strengths
> - Makes the architectural boundary visible by path.
> - No import-time QGIS work.

> [!warning] Points of attention
> - Do not add convenience re-exports that hide heavy Qt imports.

---

## 🔗 Related notes

- [[Index]] — source-code index
- [[core_package]]
- [[gui_freehand_tool]]
- [[gui_feature_creator]]
- [[gui_qt_compat]]
