---
tags:
  - freehand-digitize
  - code-walkthrough
  - plugin
aliases:
  - freehand_plugin.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: faf4ac04232d99b7f0c34fe8cf6589b4fbe191efb2fbc6203225360bbf172e67
note_lines: 920
---

# `freehand_plugin.py`

> [!abstract] One-line summary
> `FreehandDigitizePlugin` owns actions, toolbar order, enablement, pick/dialog flow and unload.

**Path**: `freehand_plugin.py` (920 lines)
**Layer**: Plugin (QGIS entry/wiring)
**Public surface**: 1 coordinator class / 2 lifecycle methods

---

## 🎯 Why does this file exist?

This is the composition root: it wires tools, creators, translators, icons and settings, but delegates geometry to `gui/` and rules to `core/`.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["freehand_plugin.py"]
    THIS --> N1["root"]
    THIS --> N2["gui_freehand_tool"]
    THIS --> N3["gui_feature_creator"]
    THIS --> N4["gui_icons"]
    THIS --> N5["gui_help"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any
from qgis.core import QgsApplication, QgsMessageLog, QgsSettings, QgsVectorLayer
from qgis.PyQt.QtCore import QCoreApplication
from qgis.PyQt.QtWidgets import QDoubleSpinBox
from .core.constants import DEFAULT_TOLERANCE, LOG_TAG, PLUGIN_NAME, TOLERANCE_DECIMALS, TOLERANCE_MAX, TOLERANCE_MIN, TOLERANCE_STEP
from .core.geometry_rules import effective_tolerance, is_supported_geometry
from .core.settings import SamplingStore, ToleranceStore
from .gui.clip_creator import ClipCreator
from .gui.difference_creator import DifferenceCreator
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
| `class` | `FreehandDigitizePlugin` | `FreehandDigitizePlugin` | QGIS plugin entry point. |
| `method` | `FreehandDigitizePlugin.initGui` | `initGui(self)` | Build translations, stores, creators, tools, actions and signals. |
| `method` | `FreehandDigitizePlugin.unload` | `unload(self)` | Disconnect signals, release tools/translator and remove UI actions. |

---

## 📖 Walkthrough

### `FreehandDigitizePlugin.initGui`

```python
initGui(self)
```

Builds the complete UI in a fixed order: translations → settings stores →
creators → tools → actions → toolbar → signal connections. It must be
idempotent enough for QGIS plugin reloads and must not perform geometry work.

### `FreehandDigitizePlugin.unload`

```python
unload(self)
```

Releases the boundary: cancel active strokes, deactivate pick tools, disconnect
layer/tool/theme signals, remove actions from the digitize toolbar, Vector menu
and Help menu, remove the translator and drop references. A failure here usually
shows up as a duplicate action after reload.

### Lifecycle invariants

- `initGui` creates exactly one action per operation and one tolerance spin box.
- `_on_map_tool_set` synchronises action check states; do not let two tools look
  active.
- `_on_geometry_finished` and `_on_reshape_finished` are the only bridges from
  tool signals to creators.
- `unload` is tested: no leaked QObject, translator or toolbar action.

### Where to make changes

| Change | Edit |
|---|---|
| Add a toolbar action | `initGui`, `unload`, action list and `test_plugin.py` |
| Change enablement | `_update_ui_state` / layer callbacks |
| Add an editor | creator + pick/dialog wiring, not geometry here |
| Change tooltips/icons | `texts.py`, `icons.py`, `_apply_action_icons` |

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| initGui | translations, stores, creators, tools, actions |
| Runtime | layer/tool/theme signals |
| unload | disconnect, remove actions, release translators/tools |

---

## 🧠 Contracts and edge cases

- Keep the toolbar order: Add, Reshape, Difference/cut, Clip, Split, Sampling, Tolerance, Help.
- Do not put geometry rules here.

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
- [[root]]
- [[gui_freehand_tool]]
- [[gui_feature_creator]]
- [[gui_icons]]
- [[gui_help]]
