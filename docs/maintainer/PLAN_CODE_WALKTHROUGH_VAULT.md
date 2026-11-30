# Implementation Plan — MkDocs Material Code Walkthrough

> **Status: IMPLEMENTED (foundation, 2026-11-29), UNRELEASED** — the MkDocs
> site builds and ships 11 bilingual pages; expansion to the full ~31-page
> catalogue remains as follow-up content work.
>
> Target: Freehand Digitize **2.2.0** | Date: 2026-11-29
> Supersedes the two-vault approach in the previous revision of this file.

---

## 1. Goal

Publish one bilingual developer documentation site with MkDocs Material, while
keeping the Markdown portable and editable in Obsidian.

```text
mkdocs.yml
docsite/
├── en/
│   ├── index.md
│   ├── explanation/
│   ├── walkthroughs/
│   ├── reference/
│   └── ...
└── es/
    └── ... same paths ...
```

The site is the deliverable; Obsidian is an authoring option, not a separate
duplicated vault.

---

## 2. Stack

| Layer | Choice |
| :--- | :--- |
| Generator | **MkDocs Material** |
| i18n | **mkdocs-static-i18n** (folder structure) |
| API reference | **mkdocstrings** in static/Griffe mode |
| Versioning | **mike** |
| Diagrams | Mermaid via `pymdownx.superfences` |
| Hosting | GitHub Pages |
| Checks | `mkdocs build --strict`, link check, i18n parity, source freshness |

### Important lifecycle note

- Material for MkDocs entered maintenance mode and has an **EOL extension until
  May 5, 2027**; Zensical is the successor.
- `mkdocs-static-i18n` is frozen because MkDocs upstream is uncertain.
- Both are usable for this release, but the plan treats them as **transitional**:
  content stays plain Markdown, and a Zensical migration is a follow-up.
- Do not use deep MkDocs-specific syntax; keep frontmatter, tables, admonitions
  and Mermaid portable.

Sources:
- <https://zensical.org/upcoming-changes/>
- <https://github.com/ultrabug/mkdocs-static-i18n>
- <https://squidfunk.github.io/mkdocs-material/setup/>

---

## 3. Information architecture

Use Diátaxis:

- **Explanation**: architecture, data flow, lifecycle, QGIS traps.
- **Walkthroughs**: file/module narrative.
- **Reference**: generated API.
- **How-to**: contributing, regenerating docs, release.
- **Testing**: test map and QGIS environments.

Proposed nav:

```text
Home
Explanation
  Architecture
  Data flow
  Drawing pipeline
  Editing operations
  Lifecycle
  I18N, icons and help
  QGIS/Qt traps
Walkthroughs
  Core
  GUI
  Plugin
Reference
  API
Testing
Release
Glossary
```

---

## 4. Content scope

### Manual pages (~30 per language)

| Area | Pages |
| :--- | ---: |
| Index | 1 |
| Explanation | 8 |
| Walkthroughs | 15 |
| Testing | 4 |
| Release/how-to | 2 |
| Glossary | 1 |
| **Total manual** | **~31** |

### Generated reference

`mkdocstrings` generates the API reference for the 25 substantive modules from
docstrings, so signatures are not duplicated by hand.

If QGIS imports block static inspection, add `allow_inspection: false` and use
Griffe static analysis; if that still fails, generate the reference with a small
AST script (`scripts/gen_api_reference.py`) and commit the generated Markdown.

This replaces the previous 46-note-per-language hand-written vault.

---

## 5. Bilingual strategy

```text
docsite/en/...   # canonical
docsite/es/...   # reviewed translation
```

- Same paths and filenames in both locales.
- English is canonical; Spanish is translated prose.
- Code identifiers, QGIS classes, commands and paths stay English.
- Code blocks must be identical in both locales.
- `translation_status: source|complete|pending` in frontmatter.
- No separate EN/ES vaults; one site, two locales.

Glossary:

| English | Español |
| :--- | :--- |
| feature | entidad |
| layer | capa |
| stroke | trazo |
| tolerance | tolerancia |
| reshape | reformar |
| clip | recortar |
| split | dividir |
| sampling | muestreo |
| edit buffer | búfer de edición |
| snap | ajuste |

---

## 6. MkDocs configuration

`mkdocs.yml` at the repository root:

```yaml
site_name: Freehand Digitize — Developer Docs
site_url: https://geociencio.github.io/freehand-digitize/
docs_dir: docsite

theme:
  name: material
  language: en
  features:
    - navigation.sections
    - navigation.indexes
    - content.code.copy
    - search.suggest

plugins:
  - search
  - i18n:
      docs_structure: folder
      languages:
        - locale: en
          default: true
          name: English
          build: true
        - locale: es
          name: Español
          build: true
  - mkdocstrings:
      handlers:
        python:
          paths: [".."]
          options:
            allow_inspection: false
            show_source: false

extra:
  version:
    provider: mike

markdown_extensions:
  - admonition
  - pymdownx.details
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  - pymdownx.tabbed:
      alternate_style: true
```

Exact plugin versions are pinned in `pyproject.toml` / `uv.lock`.

---

## 7. Validation and CI

Add:

```bash
make docs-serve         # local preview
make docs-build         # mkdocs build --strict
make docs-site-check    # links, i18n parity, source freshness
```

`scripts/check_docs_site.py`:

- every nav entry exists;
- every local link and image resolves;
- both locales have the same page paths;
- code blocks match between EN/ES;
- frontmatter has `lang` and `translation_status`;
- `source_sha256` matches the documented module.

`scripts/check_i18n_parity.py`:

- same filenames and headings;
- same code blocks;
- translated prose not empty;
- no English-only pages in `es/`.

CI:

- build the site with `--strict`;
- run link/parity checks;
- upload the built site as an artifact;
- deploy with `mike` only on version tags.

`docsite/` remains excluded from the plugin ZIP.

---

## 8. Phases

| Phase | Deliverable | Acceptance |
| :--- | :--- | :--- |
| 0 | `mkdocs.yml`, deps, `docsite/en`, `docsite/es` skeleton | `mkdocs build --strict` passes |
| 1 | Index, glossary, architecture, data flow | Nav works in both locales |
| 2 | 15 walkthroughs (core/gui/plugin) | File coverage table complete |
| 3 | API reference + test/release/how-to | Generated API builds |
| 4 | Spanish translation | Parity check passes |
| 5 | CI, mike, link/freshness checks | Artifact deployed |
| 6 | QA | Search, mobile, Mermaid, links |

Estimated effort: **5–7 days** for both locales, including review.

---

## 8.1 Zensical migration gate (2026-11-29)

A Zensical port is **not safe yet**:

- Zensical does not run arbitrary MkDocs plugins; unsupported plugins are
  silently ignored.
- `mkdocs-static-i18n` is not in Zensical's supported plugin list, so the EN/ES
  site would lose its language selector and locale builds.
- `zensical-i18n` is an alpha wrapper for Zensical, but its 0.3.0 metadata
  requires `zensical>=0.0.70,<0.1`; the current Zensical 0.1.0 is outside that
  range.
- Zensical supports `mkdocstrings` and the mike fork, so the API/versioning parts
  are portable; i18n is the blocker.
- Material remains supported until May 5, 2027, which leaves time.

Decision: finish the content on Material, keep Markdown portable, run a
**Zensical spike** (English-only or two separate locale builds) when
`zensical-i18n` supports 0.1, and port when the bilingual build is verified.
Do not migrate production now.

Sources:
- <https://zensical.org/docs/compatibility/mkdocs/plugins/>
- <https://zensical.org/docs/compatibility/mkdocs/mike/>
- <https://pypi.org/project/zensical-i18n/>

## 9. Risks

| Risk | Mitigation |
| :--- | :--- |
| Material EOL May 2027 | Content portable; plan Zensical migration |
| `mkdocs-static-i18n` frozen | Pin version; keep locale folders; fallback to two builds |
| mkdocstrings imports QGIS | Static/Griffe mode or AST generator |
| Doc drift | `source_sha256` + CI freshness check |
| Translation drift | Parity script; code blocks compared |
| Mermaid not rendered in CI | Build check + manual preview |
| Scope creep | ~31 manual pages; no vault duplication |
| Site excluded from ZIP | Verify package |

---

## 10. Acceptance criteria

- [ ] `mkdocs build --strict` passes.
- [ ] EN/ES pages have identical paths and nav.
- [ ] ~31 manual pages per locale, no placeholders.
- [ ] API reference generated for the 25 modules.
- [ ] All local links and images resolve.
- [ ] Code blocks identical EN/ES.
- [ ] `make docs-site-check` passes.
- [ ] GitHub Pages artifact builds.
- [ ] Vault not included in the plugin ZIP.
- [ ] No runtime changes.

---

## 11. Procedure

1. Approve this plan.
2. Add MkDocs dependencies and `mkdocs.yml`.
3. Create the EN/ES skeleton, index and glossary.
4. Write explanation and walkthrough pages.
5. Add the generated API reference.
6. Add checks and CI.
7. Translate to Spanish and run parity.
8. Build, review, commit as `docs: add the bilingual MkDocs walkthrough`.
9. No release.

---

## 12. Results (foundation)

- `mkdocs.yml`, MkDocs Material, `mkdocs-static-i18n`, `mkdocstrings` and `mike`
  configured.
- `docsite/en` and `docsite/es` with 11 pages each: index, 5 explanation pages,
  module walkthrough, testing, release, glossary and API.
- API reference generated from the 25 module docstrings; Spanish links to the
  canonical English API to avoid duplicate anchors.
- `make docs-build`, `make docs-serve` and `make docs-site-check` added.
- `mkdocs build --strict` passes; the site is excluded from the plugin ZIP.
- **Remaining:** expand the explanation/walkthrough catalogue to the planned
  ~31 pages per language.
- **Commit:** `a1aa9db docs: add the bilingual MkDocs developer docs`; package fix
  `4a4bf61 fix: prepare the docs package for mkdocstrings`.

---

## 13. Approval

The plan is **PROPOSED**.

1. MkDocs Material + mkdocs-static-i18n.
2. One bilingual site, not two vaults.
3. ~31 manual pages + generated API.
4. Portable Markdown with a Zensical migration note.
5. CI build, parity and freshness checks.

Do you approve this plan?
