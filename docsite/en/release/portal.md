# Portal release

> [!abstract] Manual upload
> QGIS plugins are distributed through plugins.qgis.org.

## Order

1. 2.1.0 must be approved in the portal.
2. Bump the version and write the release note.
3. Build/validate the ZIP with `make zip`.
4. Run security and Qt6 checks.
5. Tag and publish the GitHub Release.
6. Upload the ZIP manually to the portal.
7. Wait for portal approval before announcing the version.

The portal URL is <https://plugins.qgis.org/plugins/freehand_digitize/>. Plugin ID:
`7091`. Never rebuild an already-approved ZIP for a new upload.
