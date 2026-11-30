# Review — ai-context-core 5.1.0 for AI-Assisted Development

> **Status:** review / decision record
> **Date:** 2026-11-29
> **Versions:** `ai-context-core` 5.1.1, `qgis-plugin-analyzer` 1.20.0
> **Scope:** Freehand Digitize developer context pipeline
> **Related:** [PLAN_AI_CONTEXT_INTEGRATION.md](PLAN_AI_CONTEXT_INTEGRATION.md)

---

## 1. Executive summary

`ai-context-core` is a useful **context compiler**, not a quality gate. It turns
source structure and the qgis-analyzer JSON into a token-budgeted `AI_CONTEXT.md`
with a manifest and provenance.

It is safe as a developer aid. 5.1.1 fixed the false-green `context --check`;
the remaining important gap is that `--source external` still does not embed
`context_docs`, so curated prose must live in a companion file.

The quality source of truth remains `qgis-analyzer` plus the test suite.

---

## 2. Verified findings

### 2.0 5.1.1 update (2026-11-29)

`ai-context-core` 5.1.1 changes the verification contract:

- `context --check` is now **non-writing** and fails when the rendered artifact
  was edited or is stale.
- `verify` now includes artifact hashes, so a manually edited `AI_CONTEXT.md`
  fails.
- Both were re-tested in a clean worktree: tampering produced exit `1`, and
  `--check` did not modify the file.

The P0 false-green finding below is therefore **fixed in 5.1.1**. The remaining
findings still apply, especially the `context_docs` limitation with
`--source external`.

### 2.1 `context --check` was not a real freshness gate (fixed in 5.1.1)

5.1.1 also requires the root `project_context.json` artifact to exist for
`--check`; it is committed rather than generated in the same CI step, otherwise
the check would always inspect freshly generated artifacts.

Reproduction:

```bash
cp AI_CONTEXT.md /tmp/ai_context.md
printf '\n<!-- tampered -->\n' >> AI_CONTEXT.md
make context-check
echo $?          # 0
grep -c tampered AI_CONTEXT.md   # 0
```

Result: the command regenerated the file, printed `Context check: fresh`, and
exited `0`. It did not compare against the tracked artifact.

**Status:** fixed in 5.1.1. The retained text documents the pre-5.1.1 behavior.

5.1.1 `--check` is non-writing and detects artifact edits; use it as the CI gate.
The provenance volatility in 2.5 still needs a decision: a committed artifact may
carry the previous generation SHA, so regenerate after the final commit when
provenance matters.

### 2.2 `context_docs` is ignored with `--source external` (P1, still open in 5.1.1)

`.ai-context/config.toml` lists curated docs, but with `source = "external"` the
generated `AI_CONTEXT.md` does not include `.ai-context/current_state.md` or
`FEATURE_PARITY.md`.

**Impact:** session state and curation disappear from the agent context.

**Current mitigation:** `.ai-context/current_state.md` is kept as a companion and
linked from `AGENTS.md` and README.

**Fix:** use a custom wrapper/merge step, or wait for upstream support for
`context_docs` with external sources. Do not switch to `builtin` for QGIS metrics.

### 2.3 `builtin` source is unsafe for this repo (P1)

With `--source builtin`, the analyzer traversed `.pre-commit/.../site-packages`
and produced meaningless metrics:

- 1,476 modules
- 345,719 SLOC
- complexity driven by third-party packages

**Impact:** false context, wrong priorities.

**Fix:** use `external` only; keep `.analyzerignore` strict; never use builtin
metrics for QGIS plugin decisions.

### 2.4 Generated context loses curated state (P1)

`AI_CONTEXT.md` is generic structure/metrics/dependencies/git. The manual
“current state” and 2.2.0 decisions are not embedded by the external source.

**Impact:** the agent may see architecture but miss the release gate, current
feature set and known caveats.

**Fix:** keep `.ai-context/current_state.md` as the canonical curated companion
and reference it from agent instructions. Do not hand-edit generated
`AI_CONTEXT.md`.

### 2.5 Provenance and git evolution are volatile (P1)

- `context_manifest._meta.git_sha` reflects the revision at generation time, not
  the commit that contains the generated file.
- GitHub Actions checks out with the default `fetch-depth: 1`, so hotspots/churn
  can differ from a full local clone.
- The `git` section changes with each commit/rebase/merge.

**Impact:** “freshness” depends on the environment; a committed context cannot
be byte-identical across commits.

**Fixes:**

- Do not commit generated context; publish it as a CI artifact, or
- remove `git` from the committed context and normalize `_meta.git_sha`, or
- compare only deterministic sections with a custom script.

For CI history, use `fetch-depth: 0` when the `git` section is enabled; the
quality job now does this because `--check` includes git evolution in its source
hash.

### 2.6 Overlap with qgis-analyzer (P2)

Both tools expose metrics, complexity and dependency data. They may disagree;
`ai-context-core` metrics are context heuristics, not gates.

**Decision:** qgis-analyzer owns quality, security, i18n, docstrings and CC;
`ai-context-core` only compiles context. Do not add a second quality gate.

### 2.7 Token budget can hide content (P2)

The manifest exposes `truncated`, but truncation is deterministic and not
semantic. A budget cut can remove a section without a content-level warning.

**Fix:** review `context_manifest.json`; tune section budgets; keep curated prose
short.

### 2.8 Generated artifacts and ignores (P2)

Observed extra files:

- `.ai_context_cache.json` at the project root
- root `project_context.json`
- `analysis_results/`
- optional `symbols.json` (not generated by `context`)

All must be ignored or excluded from the plugin ZIP. `symbols.json` needs a
separate `ai-ctx symbols` run and can go stale.

### 2.9 Licensing (P2)

`ai-context-core` is GPLv3; the plugin is GPL-2.0. It is a development tool and
must not be vendored into the plugin or the ZIP.

---

## 3. What the tool does well

- Produces a compact context (1,421 / 8,000 tokens in this repo).
- Records token counts and provenance.
- `verify` correctly detects a changed source file.
- Consumes qgis-analyzer JSON instead of re-running QGIS quality rules.
- Keeps the context output reproducible with a fixed source set.

---

## 4. Recommended fixes

### P0 — make the CI gate honest

Choose one:

1. **Preferred:** stop committing generated `AI_CONTEXT.md`/`context_manifest.json`;
   generate them in CI as artifacts. Keep `.ai-context/current_state.md` tracked.
2. Commit them but gate with a custom comparison that excludes `_meta.git_sha`
   and the `git` section.
3. If `context-check` remains in CI, add a separate check that detects writes:

```bash
make context
git diff --exit-code -- AI_CONTEXT.md context_manifest.json
```

…but only after normalizing/removing volatile git fields; otherwise every commit
changes the artifact.

### P1 — preserve curated context

- Keep `.ai-context/current_state.md` as the curated source.
- Reference it from `AGENTS.md` and README.
- Document that `context_docs` is ignored by `--source external`.

### P1 — avoid noisy analysis

- Use `--source external` only.
- Add `.pre-commit/`, `.ai_context_cache.json`, `analysis_results/`, `symbols.json`
  and generated caches to `.analyzerignore`.
- Do not use builtin metrics for quality decisions.

### P1 — history and provenance

- Use `fetch-depth: 0` for CI if the `git` section is kept.
- Record that `_meta.git_sha` is generation-time, not commit-time.
- Regenerate after the final commit if provenance matters.

### P2 — symbols and budget

- Run `make symbols` explicitly when the symbol index is needed.
- Review `context_manifest.json` and budget per section.
- Keep curated docs short enough to avoid truncation.

---

## 5. Decision

| Question | Decision |
| :--- | :--- |
| Is ai-context-core a quality gate? | No; qgis-analyzer is |
| External or builtin? | External only |
| Commit generated context? | Under review; current artifacts are committed but the gate is not trustworthy |
| Curated state? | `.ai-context/current_state.md` |
| CI? | `context-check` alone is insufficient; needs a deterministic diff or artifact publication |
| License | Dev-only; not in the plugin ZIP |

---

## 6. Open follow-ups

1. Implement a deterministic context-freshness check or stop committing the
   generated artifacts.
2. Add `fetch-depth: 0` if git evolution is retained.
3. Add `.pre-commit/` and cache paths to `.analyzerignore`.
4. Track upstream fixes for `context_docs` with external sources and
   `context --check` semantics.
5. Decide whether `symbols.json` is generated in CI or on demand.

---

*Review maintained in `docs/maintainer/AI_CONTEXT_CORE_REVIEW.md`.*
