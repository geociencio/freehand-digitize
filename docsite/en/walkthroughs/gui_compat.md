# `gui/qt_compat.py` and deleted layers

> [!abstract] One place for Qt5/Qt6 differences
> New code imports compatibility constants, never flat enums.

Includes `QAction` location, mouse buttons, keys, cursor shape, rubber-band
geometry enums, `QPalette.ColorRole.Window` and `exec_dialog`.

`gui/layer_utils.py` exposes `is_layer_alive`, checking `sip.isdeleted`. Use it
before QGIS calls in tools, creators and callbacks; clear references after
`destroyed`.
