---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/difference_dialog.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: d6f3ac8f4ae89f16eda3eaeeddf528daa8540b8277a47b88b9391f44f157f0ed
note_lines: 182
---

# `gui/difference_dialog.py`

> [!abstract] One-line summary
> Lets the user confirm target and cutter IDs; `operation="clip"` changes the title only.

**Path**: `gui/difference_dialog.py` (182 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Difference and clip share the same two-feature selection model.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/difference_dialog.py"]
    THIS --> N0["gui_difference_pick_tool"]
    THIS --> N1["gui_texts"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.core import QgsExpression, QgsExpressionContext
from qgis.PyQt.QtWidgets import QComboBox, QDialog, QDialogButtonBox, QFormLayout, QLabel, QVBoxLayout
from .texts import clip_dialog_title, difference_apply_text, difference_cutter_label, difference_dialog_title, difference_help_text, difference_target_label, sampling_cancel_text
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
| `class` | `DifferenceDialog` | `DifferenceDialog(QDialog)` | Select the target and cutter from two feature ids. |
| `method` | `DifferenceDialog.accept` | `accept(self)` | Validate the pair and close the dialog. |

---

## 📖 Walkthrough

### `DifferenceDialog.accept`

```python
accept(self)
```

Validate the pair and close the dialog.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| build | combos from candidates |
| accept | validate distinct IDs |
| return | target_id/cutter_id |

---

## 🧠 Contracts and edge cases

- Labels prefer display expression, then display field, then first text field.
- Do not mutate the layer in the dialog.

---

## 🧪 Associated tests

- `tests/integration/test_difference_dialog.py`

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
- [[gui_difference_pick_tool]]
- [[gui_difference_creator]]
- [[gui_clip_creator]]
