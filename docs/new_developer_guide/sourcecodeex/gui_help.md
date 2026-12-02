---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/help.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: a4205f691ce163ddddfb56b311b9bedf3ba93b69a785333d881c5ee2a2e9e1b7
note_lines: 35
---

# `gui/help.py`

> [!abstract] One-line summary
> Opens the bundled `help/index-en.html`, falling back to the GitHub user guide.

**Path**: `gui/help.py` (35 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 0 classes / 2 public functions

---

## 🎯 Why does this file exist?

Field users need help without network access; a local HTML file is generated from the Markdown guide.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/help.py"]
    THIS --> N0["freehand_plugin"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from pathlib import Path
from qgis.PyQt.QtCore import QUrl
from qgis.PyQt.QtGui import QDesktopServices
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
| `function` | `help_html_path` | `help_html_path()` | Return the packaged offline guide path. |
| `function` | `open_help` | `open_help()` | Open the local guide; fall back to GitHub when it is unavailable. |

---

## 📖 Walkthrough

### `help_html_path`

```python
help_html_path()
```

Return the packaged offline guide path.

### `open_help`

```python
open_help()
```

Open the local guide; fall back to GitHub when it is unavailable.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| resolve | plugin root/help/index-en.html |
| open | QDesktopServices |
| fallback | GitHub URL |

---

## 🧠 Contracts and edge cases

- Regenerate with `make help-html`; `make help-html-check` gates drift.

---

## 🧪 Associated tests

- `tests/test_help_html.py`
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
- [[gui_texts]]
