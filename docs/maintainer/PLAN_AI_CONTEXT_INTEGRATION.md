# Implementation Plan — ai-context-core 5.1.0 Integration

> **Status: IMPLEMENTED (2026-11-29), UNRELEASED** — dev dependency, Make targets,
> CI check and generated artifacts are in the working tree. Upgraded to 5.1.1
>
> Target: Freehand Digitize **2.2.0** | Date: 2026-11-29
> Procedure: [CHANGE_PROCEDURE.md](CHANGE_PROCEDURE.md)

---

## 1. Goal

Use `ai-context-core` 5.1.0 as the **context compiler** for AI-assisted work,
while `qgis-plugin-analyzer` 1.20.0 remains the quality gate.

```text
source code
    ↓ qgis-analyzer analyze --json
analysis_results/project_context.json
    ↓ ai-ctx context --source external
AI_CONTEXT.md + context_manifest.json
```

The result should be reproducible, token-budgeted and verifiable, without
duplicating analyzer rules.

---

## 2. What it adds

| Artifact | Purpose |
| :--- | :--- |
| `AI_CONTEXT.md` | Compact structure, metrics, dependencies and git context |
| `context_manifest.json` | Per-section token counts, budget and total |
| `project_context.json` | Machine-readable payload with provenance |
| `symbols.json` | Optional definitions/references index |
| `verify` / `context --check` | Fail when the tracked sources changed since render |
| `health` | Freshness, token usage, symbol coverage and provenance |

It does **not** replace `qgis-analyzer`, `qgis-manage`, tests, i18n, security or
docstring validation.

---

## 3. Existing setup

The repository already has:

- `.ai-context/config.toml` with `source = "external"`, `max_tokens = 8000`,
  sections `structure/metrics/dependencies/git`;
- `.ai-context/architecture_notes.md` and `docs/maintainer/FEATURE_PARITY.md`
  embedded as curated context;
- `analysis_results/project_context.json` from qgis-analyzer 1.20.0;
- a manually curated `AI_CONTEXT.md` (6.8 KB).

A test in a clean worktree produced:

```text
context: 650 / 8,000 tokens (8%)
```

and `ai-ctx verify` correctly failed after a source edit.

## 4. Migration of the manual context

`AI_CONTEXT.md` is currently hand-maintained and contains session state. Do not
lose it:

1. Move the manual content to `.ai-context/current_state.md`.
2. Add it to `context_docs`:

```toml
context_docs = [
  "docs/maintainer/FEATURE_PARITY.md",
  ".ai-context/current_state.md",
]
```

3. Let `AI_CONTEXT.md` become a generated artifact.
4. Keep `AGENTS.md` as the canonical behavioral rules; `AI_CONTEXT.md` is the
   compiled working context.

If the generated context exceeds the budget, tune `max_tokens`/section budgets
rather than dropping curated notes.

## 5. Tooling

Add as a **development** dependency:

```toml
"ai-context-core>=5.1.1,<6",
```

Add Make targets:

```make
analyzer-json:
	mkdir -p analysis_results
	$(UV_RUN) qgis-analyzer analyze . --max-cc 10 --json \
		> analysis_results/project_context.json

context: analyzer-json
	$(UV_RUN) ai-ctx context --source external --max-tokens 8000

context-check: analyzer-json
	$(UV_RUN) ai-ctx context --source external --max-tokens 8000 --check

context-verify:
	$(UV_RUN) ai-ctx verify

symbols:
	$(UV_RUN) ai-ctx symbols
```

Notes:

- `qgis-analyzer --json` writes clean JSON to stdout; progress goes to stderr.
- `ai-ctx` reads `analysis_results/project_context.json`.
- `context --check` regenerates and fails if the committed artifacts are stale.
- `symbols.json` is generated on demand; decide at implementation whether to
  commit it or ignore it (recommended: ignore, generate in context jobs).

## 6. Artifacts and ignore rules

Commit:

- `AI_CONTEXT.md` (generated, reviewed).
- `context_manifest.json` (token budget evidence).

Ignore/generate:

- `analysis_results/` (already ignored).
- root `project_context.json` (generated copy).
- `symbols.json` (on demand, unless it proves small and useful).

`docsite/`, `site/` and `analysis_results/` remain outside the plugin ZIP.

## 7. CI

Add to the quality job after `make analyzer`:

```bash
make context-check
```

This ensures a code change updates `AI_CONTEXT.md`/manifest in the same PR.
The check is deterministic after commit in a clean worktree (verified locally).
If CI proves noisy because of git/hotspot content, fall back to:

```bash
make context
git diff --exit-code AI_CONTEXT.md context_manifest.json
```

and document the limitation.

## 8. Phases

| Phase | Deliverable | Acceptance |
| :--- | :--- | :--- |
| 1 | Dependency + `context_docs`/manual migration | `make context` succeeds |
| 2 | Make targets | `make context-check` passes |
| 3 | CI integration | Quality job runs after analyzer |
| 4 | Artifact review | Generated context contains current 2.2.0 state |
| 5 | Documentation | README/AGENTS/Makefile document the workflow |

Estimated effort: **2–3 hours**.

## 9. Risks

| Risk | Mitigation |
| :--- | :--- |
| Generated context loses manual state | Move manual notes to `current_state.md` and include it |
| Stale context in CI | `context --check`; regenerate in the same PR |
| Git section changes with each commit | Verified fresh after commit; fallback to diff check |
| Token budget truncation | Tune section budgets; keep curated docs short |
| GPLv3 dev dependency | Dev-only; not vendored or shipped in the ZIP |
| `.analyzerignore` replaces defaults | Keep existing patterns; review after adding files |
| Two context files confuse agents | `AGENTS.md` = rules, `AI_CONTEXT.md` = generated state |

## 10. Acceptance criteria

- [ ] `ai-context-core` pinned as a dev dependency.
- [x] Manual notes preserved in `.ai-context/current_state.md` (companion to generated context).
- [x] `make context` generates `AI_CONTEXT.md` + manifest under 8k tokens.
- [ ] `make context-check` passes; source edits make it fail.
- [ ] CI runs context check after analyzer JSON.
- [x] Curated 2.2.0 state lives in `.ai-context/current_state.md`; generated context is token-budgeted structure/metrics/dependencies/git.
- [ ] `AI_CONTEXT.md` and manifest committed; analysis outputs ignored.
- [ ] No runtime dependency/ZIP change.
- [ ] `make pre-release` passes.

## 11. Procedure

1. Approve this plan.
2. Add the dev dependency and migrate manual notes.
3. Add Make targets.
4. Generate/review the artifacts.
5. Add CI step and documentation.
6. Run pre-release.
7. Commit as `chore: integrate ai-context-core 5.1`.
8. No release.

## 12. Results

- Added `ai-context-core>=5.1.0,<6` as a dev dependency.
- Moved the manual session state to `.ai-context/current_state.md`; linked from
  `AGENTS.md` and README.
- Added `make context`, `context-check`, `context-verify` and `symbols`.
- Generated `AI_CONTEXT.md` and `context_manifest.json` (1,421 / 8,000 tokens).
- `context-check` passes; `ai-ctx verify` detects source changes.
- `context-check` works locally; the CI gate is disabled until analyzer JSON is deterministic (see review).
- `analysis_results/`, root `project_context.json`, `symbols.json` and the cache
  are ignored; context artifacts are excluded from the ZIP.
- `.ai-context/config.toml` documents that `--source external` does not embed
  `context_docs`; curated state is a companion file.
- **Commit:** `c2beaf0 chore: integrate ai-context-core 5.1`.
- **Review:** see [AI_CONTEXT_CORE_REVIEW.md](AI_CONTEXT_CORE_REVIEW.md) for the
  `context-check` false-green finding and the proposed deterministic gate.

---

## 13. Approval

The plan is **PROPOSED**.

1. Analyzer owns quality; ai-context-core compiles context.
2. Manual state preserved as curated context.
3. Generated AI_CONTEXT + manifest committed; analysis outputs ignored.
4. `context-check` in CI.
5. Dev-only, not in the plugin ZIP.

Do you approve this plan?
