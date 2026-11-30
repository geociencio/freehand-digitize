# Release

> [!abstract] Gate before versioning
> 2.2.0 is implemented but unreleased; 2.1.0 is awaiting portal approval.

## Checklist

1. 2.1.0 approved on plugins.qgis.org.
2. Bump `metadata.txt`, `pyproject.toml` and metadata tests.
3. Move `[Unreleased]` to `[2.2.0]`; create `docs/releases/notes/v2.2.0.md`.
4. `make pre-release`.
5. `make zip`; validate the artifact.
6. `make security-scan` and `make qt6-check`.
7. Tag `v2.2.0`; publish GitHub Release with `--notes-file`.
8. Upload the ZIP to the portal.

## Artifact rules

- `.ts` and `.qm` catalogs ship; `examples/` does not.
- `help/index-en.html` and `icons/` ship.
- The documentation site (`docsite/`, `site/`) does not ship.
- Portal upload is manual.

## Versioning

The plugin follows semver. 2.2.0 adds Clip, Split, live measurements, offline help,
prefixed tooltips and theme-aware icons.
