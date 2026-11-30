# Implementation Plan — Bilingual Code Walkthrough Vault

> **Status: PROPOSED** — no vault content or scripts until approval.
>
> Target: Freehand Digitize **2.2.0** | Date: 2026-11-29
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Goal

Create two parallel Obsidian-style code walkthrough vaults for Freehand Digitize:

```text
docs/code_walkthrough_en/
docs/code_walkthrough_es/
```

Each vault documents the implementation file-by-file, with method-level
walkthroughs, data flow, QGIS traps, tests and cross-cutting notes.

The vaults are **proportional to this plugin**: approximately **46 notes per
language**, not the 151+23 hubs used by SecInterp.

No `v1`/`v2` suffix: this is the first vault. A future full rewrite can introduce
`_v2`.

---

## 2. Scope and non-goals

### In scope

- Module notes for every substantive Python file.
- Layer hubs, cross-cutting notes, test maps and a project structure map.
- Index/MOC with reading paths.
- One canonical template.
- English and Spanish vaults with the same filenames and code blocks.
- Validation scripts and `make vault-check`.

### Out of scope

- Replacing the user guide, architecture doc or API docs.
- Copying entire source files.
- Auto-generated API reference.
- Publishing the vault in the plugin ZIP.
- Changing runtime code.

The vault is developer documentation; the QGIS plugin artifact is unchanged.

---

## 3. Inventory

### Module notes (25)

| Layer | Notes |
| :--- | :--- |
| Core (5) | `core_constants`, `core_geometry_rules`, `core_measure`, `core_settings`, `core_stroke` |
| GUI (18) | `gui_clip_creator`, `gui_cursor`, `gui_difference_creator`, `gui_difference_dialog`, `gui_difference_pick_tool`, `gui_feature_creator`, `gui_freehand_tool`, `gui_geometry_factory`, `gui_help`, `gui_i18n`, `gui_icons`, `gui_layer_utils`, `gui_measure_overlay`, `gui_qt_compat`, `gui_reshape_creator`, `gui_sampling_dialog`, `gui_split_creator`, `gui_texts` |
| Plugin (2) | `plugin_entrypoint` (`__init__.py`), `plugin_freehand_plugin` (`freehand_plugin.py`) |

### Hubs (4)

- `layer_core`
- `layer_gui`
- `layer_plugin`
- `layer_tests`

### Cross-cutting notes (7)

- `ARCHITECTURE`
- `DATA_FLOW`
- `LIFECYCLE`
- `I18N`
- `ICONS_AND_HELP`
- `TESTING`
- `RELEASE`

### Test notes (5)

- `tests_core`
- `tests_geometry`
- `tests_ui`
- `tests_lifecycle`
- `tests_help_release`

### Navigation and structure (5)

- `Index`
- `_template`
- `glossary`
- `project_structure`
- `project_structure_links`

**Total: 46 notes per language.**

---

## 4. Vault structure

```text
docs/code_walkthrough_en/
├── Index.md
├── _template.md
├── glossary.md
├── ARCHITECTURE.md
├── DATA_FLOW.md
├── LIFECYCLE.md
├── I18N.md
├── ICONS_AND_HELP.md
├── TESTING.md
├── RELEASE.md
├── project_structure.md
├── project_structure_links.md
├── layer_core.md
├── layer_gui.md
├── layer_plugin.md
├── layer_tests.md
├── core_*.md
├── gui_*.md
├── plugin_*.md
└── tests_*.md
```

The Spanish vault mirrors the filenames exactly.

---

## 5. Note template

Frontmatter:

```yaml
---
tags:
  - freehand-digitize
  - code-walkthrough
  - gui
  - creators
aliases:
  - gui/freehand_tool.py
  - FreehandTool
cssclass: freehand-note
lang: en
documented_version: 2.2.0
documented_commit: <sha>
source_sha256: <sha256>
translation_status: source
last_reviewed: 2026-11-29
---
```

Sections:

1. **Summary** — one-line purpose.
2. **Why it exists** — problem → solution table.
3. **Relationship diagram** — Mermaid.
4. **Imports** — architectural reading.
5. **Inventory** — classes, functions, constants.
6. **Method-by-method walkthrough** — short snippets, behavior, edge cases.
7. **Data flow** — input → transformation → output.
8. **Contracts and invariants**.
9. **QGIS/Qt traps** — CRS, edit buffer, deleted layers, enum compatibility.
10. **Error handling**.
11. **Tests associated** — file/method map.
12. **Patterns and observations** — strengths, risks, open questions.
13. **Related notes** — validated wikilinks.

### Snippet policy

- Maximum ~20 lines per snippet.
- Link to the source with `path#Lx` instead of pasting whole functions.
- Code blocks are identical in both languages.
- Each note records the module SHA so stale notes are detectable.

---

## 6. Index and reading paths

`Index.md`:
- `> [!abstract]` purpose and documented version.
- Layer table with note counts.
- Mermaid layer diagram.
- Reading paths:

| Profile | Path |
| :--- | :--- |
| Newcomer | `layer_core` → `layer_gui` → `gui_freehand_tool` → `gui_feature_creator` → `plugin_freehand_plugin` |
| Drawing flow | `gui_freehand_tool` → `core_stroke` → `gui_geometry_factory` → `gui_feature_creator` → `plugin_freehand_plugin` |
| Editing | `gui_difference_pick_tool` → `gui_difference_dialog` → `gui_difference_creator` / `gui_clip_creator` / `gui_split_creator` |
| i18n/help/icons | `gui_texts` → `gui_i18n` → `gui_icons` → `gui_help` → `scripts/build_help.py` |
| Release | `metadata` → `Makefile` → `docs/releases` |

- Language switch link to the counterpart vault.
- Tags used and note-status legend.

---

## 7. English/Spanish strategy

- English is canonical; Spanish is a reviewed translation.
- Same filenames, heading order, code blocks and wikilink targets.
- Spanish prose; code, symbols, QGIS classes, commands and paths remain English.
- Glossary per vault with agreed terms:
  - feature → entidad
  - layer → capa
  - stroke → trazo
  - tolerance → tolerancia
  - reshape → reformar
  - clip → recortar
  - split → dividir
  - sampling → muestreo
  - undo → deshacer
  - rubber band → banda elástica
  - edit buffer → búfer de edición
  - snap → ajuste
- `translation_status`: `source`, `complete`, `pending`.
- Do not mark Spanish `complete` until reviewed.
- Do not leave English titles or `ARCHITECTURE_EN` filenames in the Spanish vault.

---

## 8. Validation

### `scripts/check_vault.py`

- required frontmatter keys;
- wikilinks resolve to existing notes;
- Mermaid fences balanced;
- code fences balanced;
- `source_sha256` matches the current module;
- no empty sections/placeholders.

### `scripts/check_vault_parity.py`

- identical note filename sets;
- same heading structure;
- identical code blocks;
- same frontmatter keys;
- both indexes link to each other;
- no missing Spanish translation.

### Make/CI

- `make vault-check` runs both scripts.
- Add `make vault-check` to `make pre-release` and the CI quality job.
- The vault is excluded from the plugin ZIP (docs are already excluded).

---

## 9. Phases

| Phase | Deliverable | Acceptance |
| :--- | :--- | :--- |
| 0 | Template, Index, glossary, structure notes | `Index` renders; template covers all sections |
| 1 | Four layer hubs | Members, roles and reading paths |
| 2 | Core notes (5) | Method-level; tests mapped |
| 3 | GUI geometry notes (9) | Drawing/editing flow explained; QGIS traps |
| 4 | GUI support + plugin (11) | i18n/help/icons/lifecycle covered |
| 5 | Test notes (5) + cross-cutting (7) | Test map complete; release path |
| 6 | Spanish translation | Parity script passes; status complete |
| 7 | QA | All links resolve; no placeholders; hashes current |

Estimated effort: **8–11 days** for both languages and QA.

---

## 10. Risks

| Risk | Mitigation |
| :--- | :--- |
| Vault larger than the code | Cap at 46 notes; no note-per-test |
| Notes drift from code | `source_sha256` + CI check |
| Translation drift | Parity script + code block equality |
| Duplicate wikilinks | Separate vaults; unique filenames |
| Mermaid syntax errors | Fence check; manual render |
| Overlong notes | Template length guidance: 120–250 lines |
| Publishing docs in ZIP | Keep `docs/` excluded; inspect ZIP |
| Scope creep into user guide | Vault is developer-only; link to user guide |

---

## 11. Acceptance criteria

- [ ] 46 notes in each vault, no placeholders.
- [ ] All wikilinks resolve.
- [ ] EN/ES filenames, headings and code blocks match.
- [ ] Spanish prose fully translated; code/symbols untouched.
- [ ] `source_sha256` current.
- [ ] `make vault-check` passes.
- [ ] `make pre-release` passes.
- [ ] ZIP does not include the vault.
- [ ] No runtime code changes.
- [ ] README links to both vault indexes.

---

## 12. Procedure

1. Approve this plan.
2. Create the template, indexes, glossary and structure notes.
3. Write the four layer hubs.
4. Write the core notes and review.
5. Write the GUI geometry notes.
6. Write the GUI support/plugin notes.
7. Add test and cross-cutting notes.
8. Add validation scripts and `make vault-check`.
9. Translate to Spanish in the same order.
10. Run parity, links, Mermaid, hashes and pre-release.
11. Commit as `docs: add the bilingual code walkthrough vaults`.
12. No release.

---

## 13. Approval

The plan is **PROPOSED**.

1. Two vaults, 46 notes each.
2. English canonical; Spanish reviewed translation.
3. Same filenames/headings/code blocks; translated prose.
4. Validation scripts and CI gate.
5. No runtime changes; not in the ZIP.

Do you approve this plan?
