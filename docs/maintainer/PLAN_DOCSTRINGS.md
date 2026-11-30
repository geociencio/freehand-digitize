# Implementation Plan — Google-Style Docstring Coverage

> **Status: IMPLEMENTED (2026-11-29), UNRELEASED** — Google-style docstrings
> and the official qgis-analyzer 1.21 validator are in the working tree for 2.2.0.
>
> Target: Freehand Digitize **2.2.0** | Date: 2026-11-29
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Problem

The generated API shows signatures but not parameter/return semantics. Current
audit of public-ish callables:

| Metric | Count |
| :--- | ---: |
| Public functions/methods/classes audited | 141 |
| With `Args:` | 22 |
| With `Returns:` | 21 |
| Missing docstring | 12 |

### Why the existing gates do not catch this

| Gate | What it checks | What it misses |
| :--- | :--- | :--- |
| `qgis-analyzer` | Presence; reports `Docstring Coverage: 100.0%` | No `Args`/`Returns`/`Raises` quality |
| `qgis-manage validate` | Metadata, structure, package | Docstrings |
| `ruff D` | Docstring presence and basic shape | Parameter/return sections |

The current analyzer score is misleading: 100% coverage means "has a docstring",
not "documents the API". That is why this plan adds `D417` and the custom checker.

Examples from the reference plugin use:

```python
"""Build geological segments from a detached context.

Args:
    context: Fully detached geology data (Extract output).
    feedback: Optional feedback object for progress/cancellation.

Returns:
    GeologyData: List of GeologySegment objects.
"""
```

## 2. Goal

Adopt Google-style docstrings for the public API so `mkdocstrings` renders
parameter and return sections, without changing runtime behavior.

### Required sections

- One-line imperative summary.
- Longer explanation only when it adds context.
- `Args:` for every parameter except `self`/`cls`.
- `Returns:` when the callable returns a value.
- `Raises:` for exceptions intentionally propagated.
- `Yields:` for generators, if any.
- Cross-references to related modules where useful.

Type annotations remain the source of truth; `Args` describes meaning, accepted
values and side effects, not just the type.

## 3. Scope

### Tier A — Core and main flow

`core/constants.py`, `core/geometry_rules.py`, `core/measure.py`,
`core/settings.py`, `core/stroke.py`, `gui/freehand_tool.py`,
`gui/feature_creator.py`, `gui/geometry_factory.py`.

### Tier B — Editing operations and support

`gui/reshape_creator.py`, `gui/difference_creator.py`, `gui/clip_creator.py`,
`gui/split_creator.py`, `gui/difference_pick_tool.py`,
`gui/difference_dialog.py`, `gui/sampling_dialog.py`, `gui/layer_utils.py`.

### Tier C — Plugin, i18n, help and icons

`gui/texts.py`, `gui/i18n.py`, `gui/icons.py`, `gui/help.py`,
`gui/measure_overlay.py`, `gui/cursor.py`, `gui/qt_compat.py`,
`freehand_plugin.py`, `__init__.py`.

Private helpers (`_name`) are documented only when their behavior is non-obvious.

## 4. Style examples

```python
def apply(self, layer: QgsVectorLayer, target_id: int, cutter_id: int) -> bool:
    """Replace the target geometry with its intersection with the cutter.

    The target keeps its attributes; the cutter is not modified.

    Args:
        layer: Editable line or polygon layer.
        target_id: Feature that will be updated.
        cutter_id: Feature used as the clipping mask.

    Returns:
        ``True`` when the feature changed, ``False`` when validation failed.

    Raises:
        Nothing is raised; provider errors are surfaced as warnings.
    """
```

```python
class StrokeRecorder:
    """Accumulate the vertices of one freehand stroke.

    Args:
        options: Sampling thresholds and maximum point count.
    """
```

## 5. Tooling

### Ruff

Enable Google convention and missing-argument checks:

```toml
[tool.ruff.lint.pydocstyle]
convention = "google"
```

Select `D417` (missing argument descriptions) and keep the existing `D` rules.
Run `make lint`/`make format` after each batch.

### Official validator

qgis-analyzer 1.21.0 adds native `docs validate`:

```bash
qgis-analyzer docs validate . --style=google --strict
```

It checks `Args`, `Returns`/`Yields` and `Raises` structurally. Use it instead of
a custom AST checker. Add it as `make docstring-check` and include it in
`make pre-release` and CI.

### MkDocs

Keep `mkdocstrings` static mode. The API page will render the new sections
automatically; no site restructuring is needed.

## 6. Phases

| Phase | Scope | Acceptance |
| :--- | :--- | :--- |
| 1 | Core (5 modules) | `make docstring-check` for core; docs build |
| 2 | Main drawing flow | Tool/creator/factory documented |
| 3 | Editing/support | Creators, dialog, pick, sampling |
| 4 | Plugin/i18n/help/icons | Public lifecycle and support |
| 5 | Full gate | `make pre-release`, docs build, CI |

Estimated effort: **1–2 days** for 141 callables, including review.

## 7. Risks

| Risk | Mitigation |
| :--- | :--- |
| Noisy or redundant docs | Describe meaning/side effects, not types |
| Style drift | Ruff Google convention + custom checker |
| Breaking runtime | Docstrings only; no logic edits |
| Over-documenting private helpers | Tier scope; private only when non-obvious |
| Missing `Raises` | Document only intentional propagation |
| MkDocs build regressions | `make docs-site-check` |

## 8. Acceptance criteria

- [ ] Public callables have a docstring.
- [ ] Public parameters have `Args:` entries.
- [ ] Non-`None` returns have `Returns:`.
- [ ] Intentional exceptions have `Raises:`.
- [ ] `make docstring-check` passes.
- [ ] `mkdocs build --strict` renders the sections.
- [ ] `make pre-release` passes.
- [ ] No runtime changes.
- [ ] No release/tag from this plan.

## 9. Procedure

1. Approve this plan.
2. Add Ruff Google convention, `D417`, checker and Make target.
3. Document core; run checks.
4. Document drawing flow.
5. Document editing/support.
6. Document plugin/i18n/help/icons.
7. Build API; verify Args/Returns render.
8. Commit as `docs: add Google-style docstrings for the public API`.
9. Record the commit; no release.

## 10. Results

- 184 public items validated; **0 docstring findings** with
  `qgis-analyzer 1.21.0 docs validate --style=google --strict`.
- `Args`/`Returns`/`Raises` sections added across core, GUI and plugin.
- Ruff `D417` with Google convention enabled.
- `make docstring-check` uses the official validator and runs in
  `pre-release`/CI.
- `mkdocstrings` renders `Parameters` and `Returns` in the API.
- Full analyzer 1.21: 7 LOW findings (4 GOD_OBJECT, 3 MAGIC_NUMBER), 0 errors.
- `--check-types` is opt-in and not enabled: it currently reports 15 type-docstring
  errors and 191 warnings, mostly in `gui/texts.py`; deferred.
- Tests: **183** (70 unit + 113 integration); `make pre-release` green.
- No behavior changes; version remains 2.1.0.
- **Commit:** `17d20ca docs: add Google-style docstrings for the public API`.

---

## 11. Approval

The plan is **PROPOSED**.

1. Google-style `Args`/`Returns`/`Raises`.
2. All public callables, in three tiers.
3. Ruff Google convention + custom checker in CI.
4. Docs only; no behavior changes.

Do you approve this plan?
