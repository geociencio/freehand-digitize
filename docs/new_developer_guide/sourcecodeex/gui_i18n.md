---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/i18n.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: 99f07dc9db035c3a0187768c0e485b6076667fe3ae3caca3d4f304be16fd55f0
note_lines: 90
---

# `gui/i18n.py`

> [!abstract] One-line summary
> Finds and installs the best `.qm` for the current locale, with full-locale then language fallback.

**Path**: `gui/i18n.py` (90 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 0 classes / 3 public functions

---

## 🎯 Why does this file exist?

QGIS stores locales like `pt_BR`; a naive two-letter slice loses regional catalogs.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/i18n.py"]
    THIS --> N0["gui_texts"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from pathlib import Path
from typing import Any
from qgis.PyQt.QtCore import QCoreApplication, QLocale, QTranslator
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
| `function` | `locale_candidates` | `locale_candidates(locale: str)` | Return the catalog codes to try for *locale*, most specific first. |
| `function` | `install_translations` | `install_translations(settings: Any=None, plugin_dir: Path | None=None)` | Install the catalog matching the QGIS user locale. |
| `function` | `remove_translations` | `remove_translations(translator: QTranslator | None)` | Remove *translator* from the application, if it is installed. |

---

## 📖 Walkthrough

### `locale_candidates`

```python
locale_candidates(locale: str)
```

Return the catalog codes to try for *locale*, most specific first.

### `install_translations`

```python
install_translations(settings: Any=None, plugin_dir: Path | None=None)
```

Install the catalog matching the QGIS user locale.

### `remove_translations`

```python
remove_translations(translator: QTranslator | None)
```

Remove *translator* from the application, if it is installed.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| locale | candidate list |
| catalog | load .qm |
| install | QTranslator |

---

## 🧠 Contracts and edge cases

- Try full locale first, then language.
- Remove the translator on unload.

---

## 🧪 Associated tests

- `tests/integration/test_i18n.py`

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
- [[gui_texts]]
