---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/layer_utils.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: d87b7dafd5a178a093cddefb3bb2c89da8d2c46bd9457a26d8b194bba253abb1
note_lines: 24
---

# `gui/layer_utils.py`

> [!abstract] One-line summary
> `is_layer_alive` checks `sip.isdeleted` before QGIS calls.

**Path**: `gui/layer_utils.py` (24 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 0 classes / 1 public function

---

## 🎯 Why does this file exist?

A deleted QgsVectorLayer wrapper raises RuntimeError; guards belong in one reusable helper.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/layer_utils.py"]
    THIS --> N0["freehand_plugin"]
    THIS --> N1["gui_feature_creator"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.PyQt import sip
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
| `function` | `is_layer_alive` | `is_layer_alive(layer: Any)` | Return whether *layer* still has a live C++ object. |

---

## 📖 Walkthrough

### `is_layer_alive`

```python
is_layer_alive(layer: Any)
```

Return whether *layer* still has a live C++ object.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| check | None/sip.isdeleted |
| use | before QGIS operation |

---

## 🧠 Contracts and edge cases

- Use in every Qt callback that receives a layer.

---

## 🧪 Associated tests

- `tests/integration/test_plugin.py`
- `tests/integration/test_qgis_gate.py`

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
- [[gui_feature_creator]]
