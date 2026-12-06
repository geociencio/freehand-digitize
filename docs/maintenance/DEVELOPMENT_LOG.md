# Registro de Desarrollo

> Registro de sesiones técnicas de Freehand Digitize. Las entradas nuevas se
> insertan arriba; consulta
> [`docs/maintainer/LOGGING_GUIDELINES.md`](../maintainer/LOGGING_GUIDELINES.md)
> para el formato.

## [2026-11-29] - Docstrings Google-style (22:30)

### Resultado
- Args/Returns en la API pública; D417 + Google convention.
- `make docstring-check` usa qgis-analyzer 1.20 `docs validate`; 0 findings.
- Analyzer completo: 7 LOW (GOD_OBJECT/MAGIC_NUMBER), 0 errores.
- API de MkDocs muestra Parameters/Returns.
- 183 tests; pre-release verde; CI `46340774676` verde; sin cambios de comportamiento.

---

## [2026-11-29] - MkDocs bilingüe: base (21:10)

### Resultado
- `mkdocs.yml`, Material, `mkdocs-static-i18n`, `mkdocstrings` y `mike`.
- 11 páginas por idioma; API generada desde 25 módulos.
- `make docs-build`, `docs-serve`, `docs-site-check`; build estricto verde.
- Sitio excluido del ZIP; CI `46333069424` verde.
- Ampliado a 32 páginas por idioma + API; build estricto verde.

---

## [2026-11-29] - Iconos SVG en la guía (20:55)

### Resultado
- Tabla de acciones con iconos light; rutas reescritas a `../icons` en la ayuda.
- 183 tests (70 unitarios + 113 integración); help/docs checks verdes.
- Sin release; 2.2.0 pendiente de aprobación de 2.1.0.

---

## [2026-11-29] - Set de iconos theme-aware (20:20)

### Resultado
- 7 iconos light + 7 dark; Clip integrado en el set.
- Carga por paleta, fallback nativo y refresco con `themeChanged`.
- `make icons-check` y CI; ZIP incluye 14 SVG.
- 181 tests (68 unitarios + 113 integración); QGIS 3.28/4.2 y Docker verdes.
- CI `46309326610` verde.

---

## [2026-11-29] - Tooltips e icono Clip (19:45)

### Resultado
- Tooltips con prefijo: Add, Reshape, Difference/cut, Clip, Split, Sampling,
  Help/user guide y Tolerance.
- `icons/clip.svg` propio; fallback `mActionEditCut.svg`.
- 177 tests (68 unitarios + 109 integración); QGIS 3.28/4.2 y Docker verdes.
- 66 mensajes por catálogo; ZIP incluye el icono.

---

## [2026-11-29] - 2.1.0 enviada al portal (19:15)

### Resultado
- ZIP 2.1.0 subido a plugins.qgis.org; estado: pendiente de aprobación.
- 2.2.0 sigue sin tag/release hasta la aprobación.

---

## [2026-11-29] - 2.2.0 clip/split/medidas (17:30)

### Resultado
- Clip, split y longitud/área en vivo implementados.
- Toolbar: create, reshape, difference, clip, split, sampling, spinbox, help.
- 175 tests (68 unitarios + 107 integración); QGIS 3.28/4.2 y Docker verdes.
- `make pre-release`, ZIP temporal y Qt6 verdes; CI `46304676848` verde.
- 66 mensajes en seis catálogos; ZIP incluye help/index-en.html.
- Versión 2.1.0; 2.2.0 sin release.

---

## [2026-11-29] - Ayuda offline (16:20)

### Resultado
- `scripts/build_help.py` genera `help/index-en.html` desde la guía.
- Acción Help en toolbar, Help → Plugins y menú Vector.
- Fallback a GitHub; tres cadenas traducidas en seis catálogos.
- 161 tests (64 unitarios + 97 integración); QGIS 3.28/4.2 y Docker verdes.
- ZIP temporal incluye `help/index-en.html`; `examples/` excluido.
- Sin bump: queda para 2.2.0.

---

## [2026-11-29] - Release 2.1.0 (14:20)

### Resultado
- Tag `v2.1.0` y GitHub Release publicados.
- ZIP 2.1.0 validado y desplegado en QGIS 4.
- Nota con aviso de traducciones iniciales.
- Portal: 2.1.0 pendiente de subida manual.

### Artefacto
- `dist/freehand_digitize.2.1.0.zip`
- SHA256 `b1b5f46d22099cb4793118221e8a22e4bdb58544b1d148f14ebba4361871f4c7`

---

## [2026-11-29] - Preparación de 2.1.0 (14:10)

### Resultado
- Versión 2.1.0 en metadata/pyproject y CHANGELOG.
- Nota `docs/releases/notes/v2.1.0.md` con aviso de traducciones iniciales.
- 157 tests, QGIS 3.28/4.2 y Docker verdes.
- ZIP 2.1.0 validado: seis `.ts` + `.qm`; SHA `b1b5f46d…`.

### Siguiente
- Tag, GitHub Release y subida manual al portal.

---

## [2026-11-29] - 2.0.2 aprobado en el portal (13:40)

### Estado
- 2.0.2 es la última versión estable en plugins.qgis.org; 15 descargas.
- 2.0.1: 103 descargas; 2.0.0: 156.
- El gate de 2.1.0 está abierto.
- 2.1.0 ya tiene i18n + P0 + P1 implementados; falta release.

### Siguiente
- Revisión nativa de traducciones.
- Bump a 2.1.0, nota, gates, tag, GitHub Release y portal.

---

## [2026-11-25] - Hardening de docs, CI y paquete (22:20)

### Resultado
- Guía de estilo y docs index actualizados; CONTRIBUTING/SECURITY/SUPPORT y
  plantillas de issue/PR.
- CI con permisos mínimos, acciones fijadas por SHA, concurrencia, timeouts,
  `release-notes-check` y job QGIS 3.28.
- QGIS 3.28: 93/93 tests de integración.
- ZIP temporal: seis `.ts` + `.qm`, sin `examples/`; `package --repo-check` OK.
- `metadata.category=Vector` ya estaba; sin bump de versión.

---

## [2026-11-25] - Fixes P0 de snapping y diferencia (21:40)

### Resultado
- `StrokeRecorder.add_final`: el vértice final con Ctrl no se descarta.
- `DifferencePickTool`: acepta FIDs negativos y cero del buffer de edición.
- Diferencia sin solapamiento: sin comando de edición ni undo vacío.
- Etiquetas con `displayExpression()`/`displayField()`.
- 157 tests (64 unitarios + 93 integración); catálogos 50 mensajes.
- Versión 2.0.2; sin release.

---

## [2026-11-25] - 2.0.2 subido al portal (20:35)

### Estado
- 2.0.1 aprobado y público (36 descargas).
- 2.0.2 subido al portal; aprobación pendiente.
- Portal público aún muestra 2.0.1 como última estable.
- 2.1.0 bloqueado hasta la aprobación de 2.0.2.

### Siguiente
- Esperar la aprobación de 2.0.2.
- Después: abrir el release gate de 2.1.0 y crear su nota.

---

## [2026-11-25] - 2.0.1 aprobado en el portal (20:20)

### Estado
- 2.0.1 es la última versión estable en plugins.qgis.org; 36 descargas.
- 2.0.2 sigue solo en GitHub; hay que subir el ZIP original.
- 2.1.0 continúa bloqueado hasta la aprobación de 2.0.2.

### Siguiente
- Subir `dist/freehand_digitize.2.0.2.zip` (SHA `74246a6e…`) al portal.
- Tras la aprobación, abrir el release gate de 2.1.0.

---

## [2026-11-22] - Cierre de sesión: análisis y planes (22:40)

### Resultado
- Análisis del repositorio y de la guía de estilo de SecInterp.
- Investigación de requisitos QGIS, seguridad de GitHub Actions, changelog y
  Diátaxis.
- Dos planes PROPOSED: snapping/FIDs y docs/CI/empaquetado.
- Sin cambios de código, versión, tag ni portal.

### Handover
- Aprobar o ajustar los planes antes de implementar.
- Portal: 2.0.1 pendiente; 2.0.2 solo GitHub.
- 2.1.0 bloqueado hasta que 2.0.2 sea público.

---

## [2026-11-22] - Cierre de sesión: i18n y release notes (09:00)

### Resultado
- Inglés como fuente + seis catálogos (sin release; versión 2.0.2).
- Release notes versionadas 2.0.0–2.0.2, validador y workflow `--notes-file`.
- Runner de integración estable con `DeferredDelete`; 10/10.
- 150 tests; pre-release y Docker verdes; CI verde.

### Handover
- Portal: 2.0.1 pendiente; 2.0.2 solo en GitHub.
- 2.1.0 y su nota quedan bloqueados hasta que 2.0.2 sea público en el portal.

---

## [2026-11-22] - Release notes versionadas y runner estable

### Resultado
- `docs/releases/notes/v2.0.0.md`, `v2.0.1.md`, `v2.0.2.md` y plantilla.
- `scripts/check_release_notes.py`, `make release-notes-check` y tests.
- Workflow de release con `--notes-file`; ZIP y catálogos actualizados.
- `tests/run_integration.py` procesa `DeferredDelete` antes de salir; 10/10
  ejecuciones estables.
- 150 tests; sin bump de versión ni release.

---

## [2026-11-22] - Inglés como base i18n (sin release)

### Resultado
- Código con cadenas fuente en inglés; 49 mensajes.
- Catálogos `es`, `pt_BR`, `fr`, `de`, `it`, `id` generados y compilados.
- Español conserva exactamente la redacción anterior.
- Tests: 146 (57 unitarios + 89 integración); pre-release y Docker verdes.
- Versión **2.0.2**: sin tag, release ni subida al portal.

### Pendiente
- Publicar 2.1.0 solo cuando 2.0.2 esté público en el portal.

---

## [2026-11-21] - Cierre de sesión: gate + 2.0.2 (07:40)

### Resultado
- Gate `REQUIRE_QGIS=1` y detección de QGIS operativos.
- Guardas P1 y 2.0.2 publicadas, desplegadas y conservadas.
- Tests: 145 (57 unitarios + 88 integración); CI verde.
- Portal: 2.0.0 aprobado; 2.0.1 pendiente; 2.0.2 sin subir.

### Handover
- Esperar la aprobación de 2.0.1 y subir 2.0.2.
- Sincronizar la deriva documental restante.
- Roadmap aprobado; Etapa 1 sin iniciar.

---

## [2026-11-21] - Decisión: conservar 2.0.2 (07:30)

### Decisión
- El usuario decide **conservar 2.0.2** pese a que se implementó antes de la
  aprobación explícita del plan.
- Se mantiene la secuencia del portal: 2.0.1 pendiente; 2.0.2 se subirá después
  de su aprobación.
- Lección registrada: “crea el plan” no es aprobación de implementación.

---

## [2026-11-21] - Guardas de capa eliminada 2.0.2 (07:20)

### Resultado
- Helper `gui/layer_utils.py` y guardas en FeatureCreator, ReshapeCreator,
  FreehandTool y callbacks del plugin.
- Aviso traducido y cancelación limpia; sin edición parcial.
- Tests: 145 (57 unitarios + 88 integración) en QGIS 4.2.2 y contenedor Qt5.
- ZIP 2.0.2 validado; tag y GitHub Release publicados; deploy local.
- Portal: 2.0.1 pendiente de aprobación; 2.0.2 no subido.

### Artefacto
- `dist/freehand_digitize.2.0.2.zip`
- SHA256 `74246a6e8b6973a4af0aadd41ee7dd4f5760c064da229ca06f3b27a575ada960`

---

## [2026-11-21] - Gate de integración QGIS (12:10)

### Problema
`make test-qgis` y `forge project test-full` daban `OK (skipped=81)` cuando el
intérprete del `.venv` no tenía QGIS.

### Solución
- `scripts/find_qgis_python.py` auto-detecta QGIS o respeta `QGIS_PYTHON`.
- `make test-qgis` usa `REQUIRE_QGIS=1` y falla si QGIS no está disponible.
- Test de gate `tests/integration/test_qgis_gate.py`.
- Docker/CI ejecutan el gate.
- `make test`: 139 tests (57 unit + 82 skipped); `make test-qgis`: 82 OK;
  `forge project test-full`: 82 OK.

---

## [2026-11-21] - Cierre de sesión: 2.0.1 y portal (06:15)

### Estado
- 2.0.0 **aprobado y público** en plugins.qgis.org (plugin ID 7091).
- 2.0.1 publicado en GitHub y desplegado; portal pendiente de subida manual.
- Roadmap de features aprobado, sin etapas iniciadas.

### Verificación
- 138 tests (57 unitarios + 81 integración); 37 tests del framework agéntico.
- CI verde en los commits del fix y documentación.

---

## [2026-11-21] - 2.0.0 aprobado en el portal (06:00)

### Estado
- plugins.qgis.org: **2.0.0 aprobado y público** (plugin ID 7091).
- GitHub: 2.0.1 publicado con el fix de capa eliminada.
- Portal: sigue sirviendo 2.0.0; 2.0.1 pendiente de subida manual.

### Siguiente
- Subir `dist/freehand_digitize.2.0.1.zip` al portal para reemplazar la versión
  con el bug de ciclo de vida.

---

## [2026-11-21] - Release 2.0.1 (05:40)

### Resultado
- Fix de capa eliminada implementado y desplegado en QGIS 4.
- Tag `v2.0.1` y GitHub Release publicados con ZIP y SHA256.
- ZIP 2.0.1 validado con `qgis-manage`.
- Portal: 2.0.0 sigue pendiente de aprobación; 2.0.1 no se ha subido aún.

### Artefacto
- `dist/freehand_digitize.2.0.1.zip`
- SHA256 `63c6d36e39aee87bec850f9b871643263215bf9401628e540b1f1fbf5d492fdb`

---

## [2026-11-21] - Fix de capa eliminada (2.0.1)

### Problema
`RuntimeError: wrapped C/C++ object of type QgsVectorLayer has been deleted`
al desconectar las señales de edición de una capa ya destruida.

### Solución
- Guardas con `sip.isdeleted` y `_layer_alive`.
- `_disconnect_editing_signals` limpia la referencia antes de desconectar.
- Señal `destroyed` conectada por capa activa; limpia referencia y pick tool.
- Tests de capa eliminada, referencia obsoleta, unload y difference pick.
- Tests: 138 totales (57 unitarios + 81 integración).

### Pendiente
- Publicar 2.0.1 en GitHub y desplegar; portal 2.0.1 después del estado de 2.0.0.

---

## [2026-11-20] - ZIP subido al portal QGIS; aprobación pendiente (01:32)

### Resumen
El ZIP 2.0.0 se subió a plugins.qgis.org. El release de GitHub ya está publicado;
queda esperar la aprobación del portal.

### Estado
- Portal: `uploaded; pending approval`.
- GitHub Release: publicado con ZIP y SHA256.
- Tag `v2.0.0`: creado y subido.
- Roadmap 2.1.0/2.2.0/2.3.0 aprobado; ninguna etapa iniciada.

### Pendiente
- Aprobación del portal (externo).
- Smoke test opcional en QGIS 3.28.
- Iniciar Etapa 1 solo con una orden explícita.

---

## [2026-11-20] - Roadmap de features aprobado (01:24)

### Resumen
Se creó y aprobó el roadmap de 10 etapas para 2.1.0 (quick wins), 2.2.0
(edición de geometrías) y 2.3.0 (guarda de solapamientos). No se implementó
ninguna etapa; el código sigue en v2.0.0.

### Etapas
1. Backspace para quitar el último vértice.
2. Contador de vértices.
3. Suavizado opcional.
4. Pausa/reanudación.
5. Atajos + ajuste siempre.
6. Longitud/área en vivo.
7. Dividir con trazo.
8. Agregar anillo.
9. Agregar parte.
10. Guarda de solapamientos.

### Documentación
- [Roadmap](../maintainer/PLAN_FEATURE_ROADMAP.md) aprobado; cada etapa requiere
  un kickoff explícito.

---

## [2026-11-20] - Release v2.0.0 (01:05)

### Resumen
Se ejecutó `/release-plugin` hasta la preparación de la publicación.

### Resultados
- Gates: `make pre-release`, `make security-scan`, `make qt6-check`,
  `make zip`, `make portal-check` verdes.
- ZIP `dist/freehand_digitize.2.0.0.zip` validado; SHA256
  `2faa4a4542f8bb041e1c1823e5eff7f22227671bb6b000a06bb297c60ef37b5d`.
- Tag anotado `v2.0.0` creado y subido a `origin`.
- GitHub Release **publicado** con el ZIP y el SHA256 adjuntos:
  <https://github.com/geociencio/freehand-digitize/releases/tag/v2.0.0>.
- CI verde en `main` (run 44684907873).

### Pendiente
- Subir el ZIP a plugins.qgis.org y completar la validación del portal.
- Smoke test real en QGIS 3.28 (el ZIP declara 3.28 como mínimo).

---

## [2026-11-20] - CI verde en checkout con guion (05:45)

### Resumen
Se corrigió el layout de CI: el repositorio se clona como `freehand-digitize`,
pero el paquete es `freehand_digitize`. Se expone el paquete con un symlink en
`RUNNER_TEMP`, se configuró Ruff para imports first-party y `mypy` usa
`--explicit-package-bases`.

### Resultados
- GitHub Actions run 44682503490: quality, unitarias, Qt6 e integración QGIS
  verdes.
- `make pre-release` local sigue verde.
- Sin cambios de código de producto; solo CI/Makefile/Ruff y documentación.

### Documentación
- [Plan de CI](../maintainer/PLAN_CI_CHECKOUT.md) implementado.
- Workflow de release actualizado para catálogos `.qm` y CI verde.

---

## [2026-11-20] - Diferencia de entidades (00:30)

### Resumen
Se añadió la diferencia objetivo − corte, con dos entidades seleccionadas o
selección por mouse (clic objetivo, clic corte) y diálogo de confirmación.

### Logros
- `DifferenceDialog`, `DifferencePickTool` y `DifferenceCreator`.
- `QgsGeometry.difference` con rechazo de resultados vacíos/no válidos; la
  entidad de corte no se modifica; una sola operación de deshacer.
- Acción habilitada en edición; sin par seleccionado se activa el pick tool.
- Traducciones ES→EN (48 mensajes) y tests de creador, diálogo, pick tool y
  plugin.
- Tests: 134 totales (57 unitarios, 77 integración) en QGIS 4.2.2 y contenedor
  Qt5/QGIS 3.99.

### Documentación
- README, guía de usuario, arquitectura, CHANGELOG, metadata y paridad.
- [Plan de diferencia](../maintainer/PLAN_FEATURE_DIFFERENCE.md) implementado.

---

## [2026-11-19] - Muestreo configurable y gating de edición (23:38)

### Resumen
Se añadieron las opciones de muestreo (píxeles o unidades de capa) y el plugin
pasó a respetar la sesión de edición de QGIS.

### Logros
- `SamplingOptions`/`StrokeRecorder` con thinning por píxeles o por unidades de
  capa; distancias separadas por unidad.
- `SamplingStore` y `SamplingDialog` con advertencia de CRS geográfico (grados y
  latitud).
- Las acciones de crear/reformar solo se habilitan con la capa en edición; al
  detener la edición se cancela el trazo y se desactiva la herramienta.
- Se eliminó el auto-inicio de edición del plugin, `FreehandTool`,
  `FeatureCreator` y `ReshapeCreator`.
- Tests: 117 totales (57 unitarios, 60 integración); `make test-qgis` y
  `make docker-test` verdes.
- Catálogo inglés: 34 mensajes.

### Documentación
- README, guía de usuario, arquitectura, CHANGELOG, metadata y paridad.
- Planes [edit-session](../maintainer/PLAN_EDIT_SESSION.md) y
  [vertex sampling](../maintainer/PLAN_VERTEX_SAMPLING.md) implementados.

---

## [2026-11-19] - Freehand reshape implementado (23:05)

### Resumen
Se implementó la revisión 2 del plan de reshape: el trazo reforma las geometrías
que quedan bajo él, con selección opcional como filtro y una sola operación de
deshacer.

### Logros
- `gui/reshape_creator.py` con detección por bounding box + intersección,
  `QgsGeometry.reshapeGeometry`, filtro por selección y edición atómica.
- `FreehandTool` con `MODE_CREATE`/`MODE_RESHAPE` y trazo de línea abierta.
- Segunda acción/tool en `freehand_plugin.py`; limpieza y ciclo de vida
  refactorizados.
- Traducciones español→inglés (22 mensajes), tests de catálogo y de integración.
- Tests: 97 totales (49 unitarios, 48 integración) en QGIS 4.2.2 y en el
  contenedor Qt5/QGIS 3.99.
- `make pre-release`, `make zip`, `make security-scan`, `make qt6-check` verdes;
  smoke test del plugin desplegado en QGIS 4.

### Documentación
- README, guía de usuario, arquitectura, CHANGELOG, metadata y paridad.
- [Plan de reshape](../maintainer/PLAN_RESHAPE.md) marcado como implementado.

---

## [2026-11-19] - Proceso plan-first y plan de reshape (22:35)

### Resumen
Se estableció la regla de planificación previa a cualquier cambio de código y se
documentó el plan de la función reshape, sin tocar código.

### Logros
- Procedimiento `docs/maintainer/CHANGE_PROCEDURE.md` (análisis → plan →
  aprobación → implementación → verificación).
- Skill `plan-first` y workflow `/plan-change`.
- `AGENTS.md`, `opencode.json` y README actualizados con la regla.
- Plan propuesto `docs/maintainer/PLAN_RESHAPE.md` con evidencia de API, diseño,
  pruebas, riesgos y procedimiento.
- Revisión 2 del plan: el objetivo es la geometría bajo el trazo; la selección
  actúa como filtro opcional.

### Resultados
- Sin cambios de código; el plan de reshape queda pendiente de aprobación.
- `make agent-validate` y `make docs-check` se ejecutan tras el cambio.

### Documentación
- [Procedimiento de cambios](../maintainer/CHANGE_PROCEDURE.md)
- [Plan de reshape](../maintainer/PLAN_RESHAPE.md)

---

## [2026-11-19] - i18n: catálogo inglés y sistema de traducciones (22:05)

### Resumen
Se adaptó el sistema de traducción de SecInterp a Freehand Digitize: cadenas de
UI con `QCoreApplication.translate`, catálogo inglés, carga según el locale de
QGIS y validación de catálogos.

### Logros
- Cadenas de UI centralizadas o marcadas con el contexto `FreehandDigitize`.
- Catálogo `i18n/freehand_digitize_en.ts/.qm` y memoria de traducción JSON.
- Cargador `gui/i18n.py` con fallback de locale completo a idioma y limpieza en
  `unload`.
- `make transup`, `make transcompile`, `make i18n-check` y tests de catálogo.
- Metadatos con `general_description` y README/user guide actualizados.

### Resultados
- 85 tests (49 unitarios, 36 de integración), incluidos 7 de catálogo y 4 de
  carga de traducciones.
- `make i18n-check`, `make test` y `make test-qgis` en verde.
- Catálogo inglés compilado y empaquetado; `.ts` excluido del ZIP.

### Documentación
- [Guía i18n](../../scripts/i18n/README.md)
- [Arquitectura](../ARCHITECTURE_EN.md)

---

## [2026-11-19] - Paridad 2.0.0, sistema agéntico y QA (21:25)

### Resumen

Se restauró la paridad funcional con el plugin original `freehandEditing` y se
modernizó el plugin a QGIS 3.28–4.x (Qt5/Qt6). Además se copió y adaptó el
sistema agéntico (Agentic Forge) y el QA del proyecto de referencia, y se adaptó
la guía de modernización con `uv`.

### Logros

- Plan aprobado en `docs/maintainer/PLAN_FREEHAND_PARITY.md`; se revirtió el
  andamiaje no revisado y se creó un commit baseline del plugin original.
- Arquitectura `core/` (sin QGIS/Qt) + `gui/` (PyQGIS) + `freehand_plugin.py`
  (orquestación), con shims PyQt5/PyQt6 en `gui/qt_compat.py`.
- Paridad restaurada: tolerancia persistente, política de CRS geográfico,
  snapping CTRL del primer y último vértice, cursor de lápiz, trazo en CRS de
  capa, formulario de atributos, valores por defecto, comando de deshacer, aviso
  de geometría inválida, habilitación por capa, botón secundario y `Esc`.
- QA: `pyproject.toml` + `uv.lock`, Makefile, ruff, flake8, mypy,
  `qgis-analyzer`, `qgis-manage`, pre-commit, CI, Docker, baseline de
  detect-secrets y tests unitarios e integración.
- Sistema agéntico: `.agent/` vendorizado, `.agent-state/` adaptado,
  `AGENTS.md`, `forge.toml`, `opencode.json`, `.ai-context/` y workflows.
- Documentación: README, CHANGELOG, metadatos y guía de usuario en inglés;
  informe de paridad, plan, registro y guía de logging en español; arquitectura,
  guía `uv` y convenciones de mantenimiento en inglés.

### Resultados

- **Tests**: 74 en total; 42 unitarios sin QGIS y 32 de integración.
  - QGIS 4.2.2 / Qt6 (host): 32 OK.
  - `qgis/qgis:latest` / Qt5 (contenedor): 32 OK.
- **Calidad**: ruff, flake8, mypy y analyzer sin errores; CC ≤ 10; 100 % de
  docstrings; 3 avisos LOW (`GOD_OBJECT`).
- **Paquete**: `dist/freehand_digitize.2.0.0.zip`, 18 archivos, ~31 KB;
  `package --repo-check` y `validate --zip` OK.
- **Seguridad**: `qgis-manage security --portal` con 0 hallazgos (0 críticos).
- **Qt6**: `pyqgis4-checker` sin `Enum error`.
- **Sistema agéntico**: `forge validate` OK (17 skills, 18 workflows, 3
  plantillas).
- **Commits**: `d1857d0` (baseline) y `a8c8d04` (2.0.0).

### Documentación

- [Plan de paridad](../maintainer/PLAN_FREEHAND_PARITY.md)
- [Informe de paridad](../maintainer/FEATURE_PARITY.md)
- [Arquitectura](../ARCHITECTURE_EN.md)
- [Guía de modernización con uv](../maintainer/uv_modernization_guide.md)
- [Reglas de agentes](../../AGENTS.md)
- [Convenciones de commit](../maintainer/COMMIT_GUIDELINES.md)

---

## [2026-11-29] - ai-context-core 5.1 (22:00)

### Resultado
- `ai-context-core` 5.1 como dependencia dev; `make context` y `context-check`.
- `AI_CONTEXT.md` generado (1.421/8.000 tokens) + `context_manifest.json`.
- Estado manual preservado en `.ai-context/current_state.md`; `--source external`
  no embebe `context_docs`.
- CI ejecuta `context-check` (run `46343648315` verde); artefactos de análisis fuera del ZIP.

## [2026-11-29] - Revisión de ai-context-core (22:15)

- Guardado `docs/maintainer/AI_CONTEXT_CORE_REVIEW.md`.
- `context --check` puede dar falso verde; `context_docs` se ignora con external.
- Fixes P0/P1 propuestos; no aplicados todavía.

## [2026-11-29] - ai-context-core 5.1.1 (22:30)

- `context --check` ahora no escribe y detecta artefactos editados.
- Revalidado en worktree: tamper => exit 1.
- `context_docs` sigue sin embederse con `--source external`.
- Dependencia y artefactos regenerados.
- CI: `fetch-depth: 0` para que la sección git no invalide el contexto.

## [2026-11-29] - 5.1.1 y límite de CI (22:45)

- 5.1.1 `context --check` no escribe y detecta tamper.
- CI no puede usarlo aún: `analysis_results/project_context.json` incluye
  `analyzed_at` y ruta absoluta; el check lo ve como fuente distinta.
- Gate de CI retirado; `make context-check` queda para local.

## [2026-11-29] - ai-context local-only (23:00)

- Decisión: `ai-context-core` solo para desarrollo local.
- `AI_CONTEXT.md`, `context_manifest.json` y `project_context.json` fuera de Git.
- `current_state.md` sigue versionado; sin gate en CI.

## [2026-11-29] - Cierre de sesión ai_context_local_only (23:35)

- 2.1.0 en GitHub; portal pendiente de aprobación.
- 2.2.0 implementado y verificado: 183 tests, QGIS 3.28/4.2, Docker.
- MkDocs 32 páginas/idioma + API; docstrings Google; analyzer 1.20.
- ai-context-core 5.1.1 local-only; sin gate CI.
- `make pre-release`, `forge lint/format/test-full` y `.agent/tests` verdes.

## [2026-11-30] - qgis-manage 0.18.1 (00:05)

- 0.18.1 es un patch documental sobre 0.18.0.
- 0.18.0 añade `docs validate` y exige analyzer >=1.20.
- `make docstring-check` usa ahora `qgis-manage docs validate --style google --strict`.
- `make pre-release` y ZIP con 0.18.1 verdes.

## [2026-11-30] - qgis-plugin-analyzer 1.21.0 (00:15)

- 1.21 añade tipos, baseline, `# noqa` DOCSTRING_* y reglas de yields/asserts.
- Gate por defecto sigue limpio (184 items, 0 findings).
- `--check-types` opt-in: 15 errores / 191 warnings; no se activa aún.
- Analyzer completo: 7 LOW, 0 errores.

## [2026-11-30] - qgis-plugin-analyzer 1.21.1 (00:30)

- Patch de normalización de baselines (`section`/`expected` nulos).
- Gate por defecto sin cambios: 184 items, 0 findings.
- Analyzer: 7 LOW, 0 errores.

## [2026-11-30] - Cierre de sesión tooling_updates (00:40)

- qgis-manage 0.18.1 y qgis-plugin-analyzer 1.21.1 verificados.
- Gate de docstrings: 184 items, 0 findings; analyzer 7 LOW, 0 errores.
- `make pre-release` y `.agent/tests` (37) verdes.
- 2.1.0 portal pendiente; 2.2.0 sin release.

## [2026-12-02] - Release 2.2.0 y cierre (06:00)

- 2.1.0 aprobado en el portal; 2.2.0 preparado y publicado en GitHub.
- 183 tests; pre-release, seguridad, Qt6, ZIP y portal-check verdes.
- ZIP solo con `.qm`; SHA256 `730e1240...`; portal pendiente.
- Lecciones: auditar `.ts` en el ZIP y separar GitHub de portal.

## [2026-12-02] - Envío de 2.2.0 al portal (05:35)

- ZIP 2.2.0 subido a plugins.qgis.org; pendiente de aprobación.
- No re-subir mientras esté en cola; si Blocked, usar 2.2.1.

## [2026-12-05] - 2.2.0 aprobado y arranque de sesión (05:20)

- Portal QGIS: 2.2.0 aprobado y latest stable (10 descargas).
- `uv.lock` actualizado de 2.1.0 a 2.2.0; `uv lock --check` verde.
- Tests 183; integración 113; analyzer y docs-check verdes.
- Siguiente: plan 2.3.0, traducciones nativas y GitHub Pages.

## [2026-12-05] - Cierre 2.2.0 aprobado y diseño (06:10)

- 2.2.0 aprobado y latest stable (10 descargas).
- `uv.lock` corregido; `uv lock --check` verde.
- Source notes HTML/CSS alineadas con el guide principal.
- Sin bloqueadores; siguiente plan 2.3.0.

## [2026-12-06] - Help corregido y 2.2.1 en pausa (15:15)

- User guide/help: 2.2.0, 2026-12-02; developer docs sin "unreleased".
- `help/index-en.html` regenerado; docs-check y help-html-check verdes.
- Plan 2.2.1 creado y en ON HOLD hasta pruebas manuales.
- Snapping/tracing revisados: snapping Ctrl solo inicio/fin; tracing no implementado.
