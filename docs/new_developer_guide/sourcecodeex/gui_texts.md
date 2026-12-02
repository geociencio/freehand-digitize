---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
aliases:
  - gui/texts.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: de5fc4ff5c83c6ee8cd1edc8d9b502b561fcb893fb9942afe1b564e1597349ff
note_lines: 661
---

# `gui/texts.py`

> [!abstract] One-line summary
> All user-facing strings: actions, tooltips, dialogs, errors and warnings, with the `FreehandDigitize` translation context.

**Path**: `gui/texts.py` (661 lines)
**Layer**: GUI (QGIS/Qt boundary)
**Public surface**: 61 translation getters (6 representative signatures below)

---

## 🎯 Why does this file exist?

Centralizing strings makes extraction, tooltip conventions and six catalogs manageable.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["gui/texts.py"]
    THIS --> N0["gui_i18n"]
    THIS --> N1["gui_icons"]
    THIS --> N2["gui_help"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from qgis.PyQt.QtCore import QCoreApplication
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
| `function` | `action_text` | `action_text()` | Return the toolbar/menu action text. |
| `function` | `edit_mode_required_text` | `edit_mode_required_text(name: str)` | Return the warning shown when the layer is not in edit mode. |
| `function` | `difference_no_overlap_text` | `difference_no_overlap_text()` | Return the warning for a cutter that does not intersect the target. |
| `function` | `clip_action_text` | `clip_action_text()` | Return the clip action text. |
| `function` | `split_action_text` | `split_action_text()` | Return the split action text. |
| `function` | `help_action_text` | `help_action_text()` | Return the help action text. |

---

## 📖 Walkthrough

### `action_text`

```python
action_text()
```

Return the toolbar/menu action text.

### `edit_mode_required_text`

```python
edit_mode_required_text(name: str)
```

Return the warning shown when the layer is not in edit mode.

### `difference_no_overlap_text`

```python
difference_no_overlap_text()
```

Return the warning for a cutter that does not intersect the target.

### `clip_action_text`

```python
clip_action_text()
```

Return the clip action text.

### `split_action_text`

```python
split_action_text()
```

Return the split action text.

### `help_action_text`

```python
help_action_text()
```

Return the help action text.

### Translation families

The module is intentionally repetitive. Group changes by feature rather than
editing one getter in isolation:

| Family | Examples | Convention |
|---|---|---|
| Actions | `action_text`, `clip_action_text`, `split_action_text` | Short label, sentence case |
| Tooltips | `action_tooltip`, `help_action_tooltip` | Start with the action name: `Add — …` |
| Dialogs | `difference_*`, `sampling_*` | Labels, help text, OK/Cancel |
| Outcomes | `*_applied_text`, `*_empty_text`, `*_rejected_text` | State what happened, not internals |
| Safety | `layer_gone_text`, `edit_mode_required_text` | Explain the recovery action |

All source strings are English and use the `FreehandDigitize` context. After
editing, run `make transup` and `make transcompile`; never hand-edit `.qm`.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| source | English getters |
| extract | master JSON/.ts |
| compile | .qm at runtime |

---

## 🧠 Contracts and edge cases

- Tooltips start with the action name.
- Dynamic strings call `.format(...)` after translation.
- Keep source English.

---

## 🧪 Associated tests

- `tests/integration/test_text_tooltips.py`
- `tests/test_i18n_catalogs.py`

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
- [[gui_i18n]]
- [[gui_help]]
- [[gui_icons]]
