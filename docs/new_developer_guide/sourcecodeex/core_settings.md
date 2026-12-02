---
tags:
  - freehand-digitize
  - code-walkthrough
  - core
aliases:
  - core/settings.py
cssclass: freehand-note
lang: en
documented_version: 2.2.0
source_sha256: d1b7b89b2772a595ef8b7eba00c8c173369fc0618bc44f1e7b5f777a86010291
note_lines: 276
---

# `core/settings.py`

> [!abstract] One-line summary
> `ToleranceStore`, `SamplingStore` and `SettingsBackend` isolate QgsSettings keys, defaults and legacy migration.

**Path**: `core/settings.py` (276 lines)
**Layer**: Core (QGIS-agnostic)
**Public surface**: 3 classes / 1 public function

---

## 🎯 Why does this file exist?

QGIS settings access is adapter code; stores give the GUI a small, testable API.

---

## 🧬 Relationship diagram

```mermaid
graph TD
    THIS["core/settings.py"]
    THIS --> N0["core_geometry_rules"]
```

> [!tip] How to read
> Solid arrows show the main collaborators. See the related notes for the full neighbourhood.

---

## 📦 Imports — architectural reading

```python
from __future__ import annotations
from typing import Any, Protocol, runtime_checkable
from .constants import DEFAULT_SAMPLE_LAYER, DEFAULT_SAMPLE_PX, DEFAULT_SAMPLING_UNIT, DEFAULT_TOLERANCE, DISABLE_FORM_KEY, GEOGRAPHIC_SAMPLE_LAYER, LEGACY_TOLERANCE_KEY, SAMPLE_LAYER_MAX, SAMPLE_LAYER_MIN, SAMPLE_PX_MAX, SAMPLE_PX_MIN, SAMPLE_UNIT_LAYER, SAMPLE_UNIT_PX, SAMPLING_LAYER_KEY, SAMPLING_PX_KEY, SAMPLING_UNIT_KEY, TOLERANCE_KEY
from .geometry_rules import clamp_tolerance
from .stroke import SamplingOptions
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
| `class` | `SettingsBackend` | `SettingsBackend(Protocol)` | Minimal settings interface shared by ``QgsSettings`` and test fakes. |
| `method` | `SettingsBackend.contains` | `contains(self, key: str)` | Return whether *key* exists. |
| `method` | `SettingsBackend.value` | `value(self, key: str, default: Any=None, type: Any=None)` | Return the value stored at *key*. |
| `method` | `SettingsBackend.setValue` | `setValue(self, key: str, value: Any)` | Store *value* at *key*. |
| `class` | `ToleranceStore` | `ToleranceStore` | Read and write the simplification tolerance. |
| `method` | `ToleranceStore.load` | `load(self)` | Return the stored tolerance, migrating the legacy key if needed. |
| `method` | `ToleranceStore.save` | `save(self, value: Any)` | Clamp and persist *value*. |
| `class` | `SamplingStore` | `SamplingStore` | Read and write the vertex-sampling options. |
| `method` | `SamplingStore.load` | `load(self)` | Return the persisted sampling options with safe defaults. |
| `method` | `SamplingStore.save` | `save(self, unit: str, distance: Any)` | Persist the selected unit and its distance, keeping the other one. |
| `method` | `SamplingStore.save_options` | `save_options(self, options: SamplingOptions)` | Persist both distances and the selected unit. |
| `method` | `SamplingStore.layer_default` | `layer_default(is_geographic: bool)` | Return the first-use layer distance for the CRS type. |
| `function` | `show_attribute_form` | `show_attribute_form(backend: SettingsBackend)` | Return whether QGIS is configured to show the feature form. |

---

## 📖 Walkthrough

### `SettingsBackend.contains`

```python
contains(self, key: str)
```

Return whether *key* exists.

### `SettingsBackend.value`

```python
value(self, key: str, default: Any=None, type: Any=None)
```

Return the value stored at *key*.

### `SettingsBackend.setValue`

```python
setValue(self, key: str, value: Any)
```

Store *value* at *key*.

### `ToleranceStore.load`

```python
load(self)
```

Return the stored tolerance, migrating the legacy key if needed.

### `ToleranceStore.save`

```python
save(self, value: Any)
```

Clamp and persist *value*.

### `SamplingStore.load`

```python
load(self)
```

Return the persisted sampling options with safe defaults.

### `SamplingStore.save`

```python
save(self, unit: str, distance: Any)
```

Persist the selected unit and its distance, keeping the other one.

### `SamplingStore.save_options`

```python
save_options(self, options: SamplingOptions)
```

Persist both distances and the selected unit.

### `SamplingStore.layer_default`

```python
layer_default(is_geographic: bool)
```

Return the first-use layer distance for the CRS type.

### `show_attribute_form`

```python
show_attribute_form(backend: SettingsBackend)
```

Return whether QGIS is configured to show the feature form.

---

## 🔄 Data flow

| Phase | Detail |
|---|---|
| load | read/clamp/default |
| use | tolerance or sampling |
| save | write stable keys |

---

## 🧠 Contracts and edge cases

- Legacy key: `freehandEdit/tolerance`.
- Sampling keeps separate pixel and layer-unit distances.

---

## 🧪 Associated tests

- `tests/core/test_settings.py`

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
- [[core_constants]]
- [[gui_sampling_dialog]]
