---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/icons.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: ce7932904db4ac01b7455655e4c3de60bbe895db567b4619a4d7858e23d1eaae
note_lines: 71
---

# `gui/icons.py`

> [!abstract] One-line summary
> Loads light/dark action SVGs based on palette lightness, with native QGIS fallback.

**Path**: `gui/icons.py` (71 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 0 classes / 4 public functions

---

## 🎯 Why does this file exist?

Fixed dark SVGs disappear on dark themes; a small loader keeps the action set coherent.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/icons.py"]
    THIS --> N0["freehand_plugin"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from pathlib import Path
from qgis.core import QgsApplication
from qgis.PyQt.QtGui import QIcon, QPalette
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
| `function` | `is_dark_theme` | `is_dark_theme()` | Return whether the active QGIS palette is dark. |
| `function` | `icon_variant` | `icon_variant()` | Return the icon folder for the active theme. |
| `function` | `icon_path` | `icon_path(stem: str, variant: str | None=None)` | Return the path of a themed icon. |
| `function` | `action_icon` | `action_icon(stem: str, fallback: str | None=None)` | Load a themed icon and fall back to the native QGIS icon. |

---

## 📖 Walkthrough

### `is_dark_theme`

```python
is_dark_theme()
```

Return whether the active QGIS palette is dark.

### `icon_variant`

```python
icon_variant()
```

Return the icon folder for the active theme.

### `icon_path`

```python
icon_path(stem: str, variant: str | None=None)
```

Return the path of a themed icon.

### `action_icon`

```python
action_icon(stem: str, fallback: str | None=None)
```

Load a themed icon and fall back to the native QGIS icon.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| palette | light/dark |
| path | icons/<variant>/<stem>.svg |
| fallback | QgsApplication.getThemeIcon |

---

## 🧠 Contracts and edge cases

- Refresh on `QgsApplication.themeChanged`.
- Ship both variants in the ZIP.

---

## 🧪 Associated tests

- `tests/integration/test_icons.py`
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
- [[gui_help]]
