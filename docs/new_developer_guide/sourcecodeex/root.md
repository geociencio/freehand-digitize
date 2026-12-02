---
tags:
  - freehand-digitize
  - code-walkthrough
  - plugin
aliases:
  - __init__.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: b12c2fe44de9c50270f0925701346fc31452014989067bec8508072fba6eaf2b
note_lines: 19
---

# `__init__.py`

> [!abstract] One-line summary
> Exposes `classFactory(iface)`, the only symbol QGIS needs to instantiate the plugin.

**Path**: `__init__.py` (19 lines)
**Layer**: Plugin (QGIS entry/wiring)
**Public surface**: 0 classes / 1 public function

---

## 🎯 Why does this file exist?

QGIS imports the plugin package and calls `classFactory`; keeping this file tiny prevents import-time QGIS work and makes the boundary explicit.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["__init__.py"]
    THIS --> N0["freehand_plugin"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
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
| `function` | `classFactory` | `classFactory(iface: Any)` | Return the plugin instance for QGIS. |

---

## 📖 Walkthrough

### `classFactory`

```python
classFactory(iface: Any)
```

Return the plugin instance for QGIS.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| QGIS | loads package |
| classFactory | receives `iface` |
| FreehandDigitizePlugin | returned |

---

## 🧠 Contracts and edge cases

- Keep this module logic-free; a broken import here prevents the plugin from loading.

---

## 🧪 Associated tests

- `tests/integration/test_plugin.py`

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
- [[freehand_plugin]]
