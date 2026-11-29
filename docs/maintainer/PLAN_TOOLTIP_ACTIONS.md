# Implementation Plan — Action-Prefixed Tooltips

> **Status: IMPLEMENTED (2026-11-29), UNRELEASED** — part of 2.2.0.
>
> Target: **2.2.0** | Date: 2026-11-29
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Goal

Make every action tooltip start with the action name, followed by the existing
explanation:

```text
<Action> — <explanation>
```

Examples:

```text
Add — Drag with the left mouse button to draw a line or polygon...
Difference/cut — Subtract one feature from another...
Clip — Keep only the part of the target that intersects the cutter...
```

The action text in the toolbar/menu does not change; only the tooltip.

---

## 2. Scope

| Action | Tooltip prefix |
| :--- | :--- |
| Create | `Add` |
| Reshape | `Reshape` |
| Difference | `Difference/cut` |
| Clip | `Clip` |
| Split | `Split` |
| Sampling settings | `Sampling` |
| Help / user guide | `Help/user guide` |
| Tolerance spinbox | `Tolerance` |
| Geographic tolerance tooltip | `Tolerance` |

The sampling dialog's internal distance tooltip is not an icon tooltip; it stays
unchanged.

---

## 3. Changes

### Source strings

Edit only the tooltip functions in `gui/texts.py`:

- `action_tooltip`
- `reshape_action_tooltip`
- `difference_action_tooltip`
- `clip_action_tooltip`
- `split_action_tooltip`
- `sampling_action_tooltip`
- `help_action_tooltip`
- `tolerance_tooltip`
- `tolerance_tooltip_geographic`

Keep the explanation text intact after the prefix; preserve the existing line
break in the Add tooltip.

### Translations

The nine English tooltips change, so their catalog entries change too. Update
the six master files in `scripts/i18n/master_data/`, run `make transup` and
`make transcompile`, and keep the action prefixes recognizable in each locale:

- `Add` → `Añadir` / `Adicionar` / `Ajouter` / `Hinzufügen` / `Aggiungi` /
  `Tambah`
- `Reshape` → `Reformar` / `Remodelar` / `Remodeler` / `Umformen` / `Rimodella` /
  `Bentuk ulang`
- `Difference/cut` → `Diferencia/recortar` / `Diferença/cortar` /
  `Différence/découper` / `Differenz/schneiden` / `Differenza/taglia` /
  `Perbedaan/potong`
- `Clip` → `Recortar` / `Recortar` / `Découper` / `Zuschneiden` / `Ritaglia` /
  `Pangkas`
- `Split` → `Dividir` / `Dividir` / `Diviser` / `Teilen` / `Dividi` / `Pisahkan`
- `Sampling` → `Muestreo` / `Amostragem` / `Échantillonnage` / `Abtastung` /
  `Campionamento` / `Sampling`
- `Help/user guide` → `Ayuda/guía de usuario` / `Ajuda/guia do usuário` /
  `Aide/guide d'utilisation` / `Hilfe/Benutzerhandbuch` / `Aiuto/guida utente` /
  `Bantuan/panduan pengguna`
- `Tolerance` → `Tolerancia` / `Tolerância` / `Tolérance` / `Toleranz` /
  `Tolleranza` / `Toleransi`

The catalogs remain initial translations; native review is still pending.

### Tests

Add unit tests in `tests/core/test_texts.py` (or the existing text test module)
that assert each tooltip starts with the expected prefix and still contains its
explanation. No QGIS is needed for these string tests.

Expected total: **~184 tests**.

---

## 4. Clip icon fix

QGIS 4.2.2 has no `mActionClip.svg`; the current Clip action therefore has a
null icon. Add a plugin-local `icons/clip.svg`:

- simple clipped-shape/scissors glyph matching the toolbar;
- `icons/clip.svg` ships in the ZIP;
- load it with `QIcon(plugin_root / "icons" / "clip.svg")`;
- if the local icon is missing, fall back to `mActionEditCut.svg`;
- keep `mActionEditCut.svg` for difference;
- add a test that `clip_action.icon().isNull()` is false.

### Acceptance

- [ ] Clip has a visible icon in Qt5 and Qt6.
- [ ] The icon is in the packaged ZIP.
- [ ] Difference still uses `mActionEditCut.svg`.
- [ ] No new dependency.

## 5. Acceptance criteria

- [ ] Add, Reshape, Difference/cut, Clip, Split, Sampling, Help and Tolerance
      tooltips start with the action label.
- [ ] Explanations are unchanged after the prefix.
- [ ] Six catalogs updated/compiled; `make i18n-check` passes.
- [ ] Tooltip prefix tests pass.
- [ ] `make pre-release` passes.
- [ ] No version bump/tag/portal upload; this ships with 2.2.0.

---

## 6. Procedure

1. Approve this plan.
2. Update the nine English tooltip strings.
3. Update the six master catalogs; run `transup`/`transcompile`.
4. Add prefix tests.
5. Run `make pre-release`.
6. Commit as `feat: prefix action tooltips with their action`.
7. Record the commit; no release.

---

## 7. Results

- All nine action tooltips use `<Action> — <explanation>`.
- Custom `icons/clip.svg` added; fallback is `mActionEditCut.svg`.
- Six catalogs updated and compiled (66 messages each).
- Tests: **177** (68 unit + 109 integration); QGIS 4.2.2, QGIS 3.28 and
  Docker/Qt5 pass.
- ZIP includes `icons/clip.svg` and `help/index-en.html`.
- Version remains 2.1.0; ships with 2.2.0.
- **Commit:** `2f6f63e feat: prefix action tooltips and add the clip icon`.

---

## 8. Approval

The plan is **PROPOSED**. Implementation starts only after approval.

1. Prefix format `<Action> — <explanation>`.
2. Add a custom `icons/clip.svg` with `mActionEditCut.svg` fallback.
3. Include the tolerance spinbox despite it not being an icon.
4. Leave the sampling dialog's internal distance tooltip unchanged.
5. Ship with 2.2.0, still unreleased.

Do you approve this plan?
