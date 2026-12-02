---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/sampling_dialog.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 13d6051a37f316e264d444b788777cd8d2ecf4da811569df531e7d07d7b26684
note_lines: 207
---

# `gui/sampling_dialog.py`

> [!abstract] One-line summary
> Edits the pixel/layer-unit sampling settings and writes them through SamplingStore.

**Path**: `gui/sampling_dialog.py` (207 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Sampling is a global tool setting, not a per-feature property.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/sampling_dialog.py"]
    THIS --> N0["core_settings"]
    THIS --> N1["gui_texts"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.PyQt.QtWidgets import QComboBox, QDialog, QDialogButtonBox, QDoubleSpinBox, QFormLayout, QLabel, QVBoxLayout
from ..core.constants import DEFAULT_SAMPLE_PX, SAMPLE_LAYER_DECIMALS, SAMPLE_LAYER_MAX, SAMPLE_LAYER_MIN, SAMPLE_LAYER_STEP, SAMPLE_PX_DECIMALS, SAMPLE_PX_MAX, SAMPLE_PX_MIN, SAMPLE_PX_STEP, SAMPLE_UNIT_LAYER, SAMPLE_UNIT_PX
from ..core.settings import SamplingStore
from ..core.stroke import SamplingOptions
from .texts import sampling_cancel_text, sampling_dialog_title, sampling_distance_label, sampling_distance_tooltip, sampling_geographic_warning_text, sampling_help_text, sampling_layer_units_text, sampling_ok_text, sampling_pixels_text, sampling_reset_text, sampling_unit_label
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
| `class` | `SamplingDialog` | `SamplingDialog(QDialog)` | Choose pixels or layer units and the minimum vertex distance. |
| `method` | `SamplingDialog.accept` | `accept(self)` | Persist the selected options and close the dialog. |

---

## 📖 Walkthrough

### `SamplingDialog.accept`

```python
accept(self)
```

Persist the selected options and close the dialog.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| unit | pixels/layer units |
| distance | validate positive |
| save | SamplingStore |

---

## 🧠 Contracts and edge cases

- Geographic layers get a degree warning.
- Separate distances are kept per unit.

---

## 🧪 Associated tests

- `tests/integration/test_sampling_dialog.py`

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
- [[core_settings]]
- [[gui_freehand_tool]]
