# Implementation Plan — v2.2.0 Geometry Editing

> **Status: IMPLEMENTED (2026-11-29), UNRELEASED** — clip, split and live
> measurements are in the working tree for 2.2.0; no version bump/release yet.
>
> Target: **2.2.0** | Date: 2026-11-29
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Scope

2.2.0 ships:

1. **Offline Help** (already implemented, unreleased).
2. **Clip feature**: target ∩ cutter, feature-level.
3. **Split feature with a stroke**.
4. **Live length/area** while drawing.

Moved to **2.3.0**: Backspace, vertex counter, smoothing, pause/resume,
shortcuts/always-snap, add ring, add part and overlap guard.

Release gate: **2.1.0 portal upload/approval** first. No 2.2.0 tag while 2.1.0
is still only on GitHub.

---

## 2. Clip feature

### Semantics

```text
target = target ∩ cutter
```

- Same layer only.
- Target updated; cutter untouched.
- Attributes preserved; one undo.
- Two selected features → dialog; otherwise click target, then cutter.

### Geometry validation

- Empty result → warning, no edit.
- Invalid result → warning, no edit.
- No intersection → info, no edit, no empty undo command.
- Result type must be compatible with the target layer:
  - polygon ∩ polygon → polygon/multipolygon;
  - line ∩ polygon → line/multiline;
  - polygon ∩ line → line → reject for a polygon layer.

### Implementation

Reuse the existing binary-operation flow instead of duplicating difference:

| File | Change |
| :--- | :--- |
| `gui/feature_operation_creator.py` | Shared target/cutter resolution, validation and atomic write for difference/clip. |
| `gui/difference_creator.py`, `gui/clip_creator.py` | Thin operation implementations. |
| `gui/difference_dialog.py` | Mode/title/help text for difference or clip. |
| `gui/difference_pick_tool.py` | Mode-aware instructions. |
| `freehand_plugin.py` | Clip action, wiring, mutual exclusion, enablement. |
| `core/texts` / catalogs | Clip strings. |

If the shared refactor becomes risky, fall back to a `ClipCreator` that reuses
the validation helpers without changing difference behavior; tests must prove
difference is unchanged.

---

## 3. Split feature with a stroke

### Semantics

- Requires exactly one selected line/polygon feature (avoid accidental mass
  splits).
- The user draws a stroke crossing the selected feature.
- Split at the stroke; preserve attributes on all resulting parts.
- One undo restores the original feature.
- Works in an active edit session.

### Implementation

Use the QGIS split API where it preserves attributes and undo:

```python
layer.splitFeatures(split_line, topological=True)
```

Validate the API behavior on QGIS 3.28 and 4.2 in a spike; if it does not create
one undo command or does not preserve attributes, use
`QgsGeometry.splitGeometry(...)` and insert the resulting parts inside a single
`beginEditCommand`/`endEditCommand`.

| File | Change |
| :--- | :--- |
| `gui/split_creator.py` | Validate selection, perform split, one undo. |
| `gui/freehand_tool.py` | New `MODE_SPLIT` (reuse stroke capture). |
| `freehand_plugin.py` | Split action, selection/edit gating, wiring. |
| `gui/texts.py` + catalogs | Split strings. |

Validation:

- no selection or more than one selected → warning;
- selected geometry does not intersect the stroke → warning;
- split returns fewer than two parts → warning, no edit;
- geometry type must match;
- original feature removed only inside the atomic command.

---

## 4. Live length/area

### UX

While drawing:

- show a small overlay near the cursor with the current length (line) or area
  (polygon);
- update on each recorded vertex;
- hide on finish/cancel/tool deactivation;
- no persistence and no change to the stored geometry.

### Implementation

| File | Change |
| :--- | :--- |
| `core/measure.py` | Pure formatting/measure rules; no QGIS/Qt. |
| `gui/measure_overlay.py` | `QgsMapCanvasItem` drawing a text label. |
| `gui/freehand_tool.py` | Update/hide overlay on move/finish/cancel. |
| `gui/texts.py` + catalogs | Unit labels (m, km, m², ha, degrees warning). |

Use `QgsDistanceArea` with the layer CRS/ellipsoid for geographic layers; for
projected layers, use layer units. Do not compute in the project CRS. The core
formatter is unit-tested without QGIS; the overlay is integration-tested.

To avoid clutter, show the overlay only while drawing; optionally add a
“mostrar medidas” setting later (out of scope).

---

## 5. Actions and UX

- Add **Clip feature**, **Split feature** and a measure overlay; Help already
  exists and must remain the last toolbar item.
- Toolbar order (approved): **create, reshape, difference, clip, split, sampling,
  tolerance spinbox, help**. Build the first six actions, then the spinbox, then
  add Help last so the order is deterministic.
- Vector menu entries for clip/split.
- Clip/split require an editable line/polygon layer and edit session.
- One active map tool at a time; actions uncheck correctly.
- Split requires exactly one selected feature; clip supports selected pair or
  pick tool.

No new toolbar; reuse the existing digitize toolbar.

---

## 6. i18n

New strings approximately:

- Clip action/tooltip; target/cutter labels; empty/invalid/type/no-overlap.
- Split action/tooltip; selection required; no crossing; split failed.
- Measure length/area labels and unit formatting.

Translate into `es`, `pt_BR`, `fr`, `de`, `it`, `id`; compile and check. The
initial-catalog disclaimer still applies.

---

## 7. Tests

Expected additions:

| Area | Tests |
| :--- | :--- |
| Clip | polygon/polygon, line/polygon, no overlap, empty, invalid, type mismatch, attributes, undo, selection pair, pick, deleted layer |
| Split | selected line, selected polygon, no selection, multi-selection, stroke miss, attributes, one undo, deleted layer |
| Measure | pure formatter (m/km/m²/ha/degrees), overlay show/update/hide, finish/cancel |
| Regression | difference/reshape/create unchanged; QGIS 3.28 and 4.2; Docker |

Expected total: **~185 tests** (recalculate after implementation).

---

## 8. Documentation and release

- README/user guide: clip, split, measurements.
- Architecture: binary operation, split, overlay.
- `docs/releases/notes/v2.2.0.md` at the release gate.
- Version 2.2.0 only when 2.1.0 is approved in the portal.
- No tag/portal upload during implementation.

---

## 9. Risks

| Risk | Mitigation |
| :--- | :--- |
| Clip returns a lower-dimension geometry | Validate result type against the layer; reject polygon∩line. |
| Shared difference refactor regresses difference | Difference regression tests first; fallback to a thin ClipCreator. |
| `splitFeatures` undo/attributes differ by QGIS version | Spike on 3.28/4.2; fallback to explicit splitGeometry + one edit command. |
| Measurements use the wrong CRS | Always use layer CRS + QgsDistanceArea; test OTF layers. |
| Overlay flicker/clutter | Show only while drawing; hide on finish/cancel. |
| 2.2.0 scope too large | Keep to help/clip/split/measure; ring/part/overlap stay in 2.3.0. |
| Portal version pile-up | 2.1.0 portal first; 2.2.0 after approval. |

---

## 10. Acceptance criteria

- [ ] Clip updates only the target, preserves attributes, one undo, validates type.
- [ ] Split requires one selected feature, preserves attributes, one undo.
- [ ] Live length/area updates and hides correctly; layer-CRS safe.
- [ ] Help remains available offline.
- [ ] Difference/reshape/create regressions pass.
- [ ] QGIS 3.28/4.2 and Docker suites pass; catalogs complete.
- [ ] 2.2.0 docs/note/version prepared only at the release gate.
- [ ] No tag/portal upload before 2.1.0 approval.

---

## 11. Procedure

1. Approve this plan.
2. Implement clip + shared binary refactor; regression-test difference.
3. Implement split after a QGIS 3.28/4.2 API spike.
4. Implement live measurements.
5. Add translations, docs and tests.
6. Run all gates.
7. At release gate: bump 2.2.0, create the note, tag, GitHub Release, portal.

---

## 12. Results

- Clip feature implemented in `gui/clip_creator.py`, reusing the target/cutter
  dialog and pick tool.
- Split implemented in `gui/split_creator.py` with one undo and attribute
  preservation.
- Live length/area overlay implemented in `core/measure.py` and
  `gui/measure_overlay.py`.
- Toolbar order verified: create, reshape, difference, clip, split, sampling,
  tolerance spinbox, help.
- Six catalogs contain 66 messages each.
- Tests: **175** (68 unit + 107 integration); QGIS 4.2.2, QGIS 3.28 and
  Docker/Qt5 pass.
- ZIP temp includes help and new code; version remains 2.1.0.
- **Commit:** `8a449f3 feat: add clip, split and live measurements`; Qt6 fix
  `2728b80 fix: use the scoped Qt alignment enum`.

---

## 13. Approval

The plan is **PROPOSED**. Implementation starts only after approval.

1. 2.2.0 scope: help + clip + split + live length/area.
2. Clip is feature-level (target ∩ cutter), not layer-level Processing.
3. Split requires one selected feature.
4. Live measures use layer CRS and are display-only.
5. 2.1.0 portal approval is the release gate.

Do you approve this plan?
