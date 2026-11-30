# Session 2026-11-29 — 2.2.0, docs and local AI context

## Scope

- Finished the 2.2.0 implementation: Clip, Split, live measurements, offline
  Help, action-prefixed tooltips, theme-aware icons and guide icons.
- Added the bilingual MkDocs Material site (32 pages per locale + generated API).
- Added Google-style `Args`/`Returns` docstrings and qgis-analyzer 1.20
  `docs validate`.
- Reviewed ai-context-core 5.1.1 and made it **local-only**.

## Current state

- **2.1.0**: GitHub Release and tag `v2.1.0` published; portal submission awaiting
  approval. This is the 2.2.0 release gate.
- **2.2.0**: implemented, unreleased. Version remains 2.1.0.
- **Tests**: 183 (70 unit + 113 integration), green on QGIS 4.2/Qt6,
  QGIS 3.28/Qt5 and Docker/Qt5.
- **Docs**: 32 pages per locale; generated API; `make docs-site-check` green.
- **Quality**: qgis-analyzer 1.20, 0 docstring findings; 7 LOW
  (4 GOD_OBJECT, 3 MAGIC_NUMBER).
- **AI context**: local-only (`make context`), generated artifacts ignored;
  curated state in `.ai-context/current_state.md`; no CI gate.
- **MkDocs**: Material EOL May 2027; Zensical port deferred until
  `zensical-i18n` supports 0.1 or native i18n.

## Decisions

- 2.2.0 scope: help + clip + split + live length/area.
- Toolbar order: Add → Reshape → Difference/cut → Clip → Split → Sampling →
  Tolerance → Help.
- Clip is feature-level intersection, not layer-level Processing.
- Split requires one selected feature.
- AI context is a developer aid, not a quality gate.
- Zensical migration is a follow-up, not a release blocker.

## Verification

```bash
make pre-release
make context
make context-check
make docs-site-check
```

`pytest .agent/tests -q` (ephemeral pytest): 37 passed.
`make pre-release`: green.
CI after the local-only context change: run `46349875606` green.

## Pending

1. Await 2.1.0 portal approval.
2. Prepare 2.2.0 release: bump, note, ZIP, gates, tag, GitHub Release, portal.
3. Native translation review (`pt_BR`, `fr`, `de`, `it`, `id`).
4. Publish the MkDocs site to GitHub Pages.
5. Start 2.3.0 (remaining roadmap features).

## Key commits

- `3424cde` — qgis-analyzer 1.20 and docstrings.
- `a1aa9db` — MkDocs site foundation.
- `5f9b488` — 32 pages/locale.
- `c2beaf0` — ai-context integration.
- `4db4833` — ai-context local-only.
