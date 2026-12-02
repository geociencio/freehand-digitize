---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/feature_creator.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 30d5a96c0a39acb459249240ea3a3d39e2d06079f372ad36f5197b8b39abf364
note_lines: 275
---

# `gui/feature_creator.py`

> [!abstract] One-line summary
> Simplifies, validates, applies provider defaults and inserts a created feature inside one undo command.

**Path**: `gui/feature_creator.py` (275 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 1 class / 0 public functions

---

## 🎯 Why does this file exist?

Separates feature persistence and form handling from stroke capture.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/feature_creator.py"]
    THIS --> N0["core_geometry_rules"]
    THIS --> N1["core_settings"]
    THIS --> N2["gui_layer_utils"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any, Callable, Optional
from qgis.core import QgsMessageLog, QgsSettings, QgsVectorLayerUtils
from qgis.PyQt.QtCore import QCoreApplication
from qgis.PyQt.QtWidgets import QMessageBox
from ..core.constants import LOG_TAG, PLUGIN_NAME
from ..core.settings import SettingsBackend, show_attribute_form
from .layer_utils import is_layer_alive
from .qt_compat import exec_dialog
from .texts import edit_command_text, edit_mode_required_text, layer_gone_text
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
| `class` | `FeatureCreator` | `FeatureCreator` | Insert a digitized geometry into a vector layer. |
| `method` | `FeatureCreator.create` | `create(self, layer: Any, geometry: Any, tolerance: float, ignore_clicks: IgnoreClicks=None)` | Add *geometry* to *layer* as a new feature. |

---

## 📖 Walkthrough

### `FeatureCreator.create`

```python
create(self, layer: Any, geometry: Any, tolerance: float, ignore_clicks: IgnoreClicks=None)
```

Add *geometry* to *layer* as a new feature.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| simplify | effective tolerance |
| validate | invalid-geometry prompt |
| form | optional attribute dialog |
| insert | one edit command |

---

## 🧠 Contracts and edge cases

- Cancel must destroy the edit command cleanly.
- Provider rejection is surfaced, not swallowed.

---

## 🧪 Associated tests

- `tests/integration/test_feature_creator.py`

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
- [[gui_layer_utils]]
