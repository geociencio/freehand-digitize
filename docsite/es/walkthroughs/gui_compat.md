# `gui/qt_compat.py` y capas borradas

> [!abstract] Un único lugar para Qt5/Qt6
> El código nuevo importa constantes de compatibilidad, no enums planos.

Incluye ubicación de `QAction`, botones, teclas, cursor, enums de banda,
`QPalette.ColorRole.Window` y `exec_dialog`.

`gui/layer_utils.py` expone `is_layer_alive`, que comprueba `sip.isdeleted`. Úsalo
antes de llamar a QGIS; limpia referencias tras `destroyed`.
