# CHECKPOINT — Saelis corrección 05

- PR: https://github.com/Fondal-Studios/La-Horda/pull/312
- Rama: `art/saelis-codex-death-20261202`
- Estado: **EN_CORRECCION · FIX_NOT_APPROVED · NO_INTEGRAR**
- Main auditado: `3d46c39c20af62a2071e59f3eb265a1bd288718a`
- Head previo: `38e9d38511f344a1602cac73e9e139df6aecc5fd`
- Referencia exacta: `assets/ui/codex/champions/saelis.png`
- Fuentes nuevas: fuentes reconstruibles desde `sources/death-strip-attempt06.png.b64.part*` y `sources/death-strip-attempt07-alpha-edit.png.b64.part*`
- Gate: FAIL en ambas (256 niveles alfa; 542.506 y 540.458 píxeles parciales)
- Resultado visual: identidad Códice y cuatro poses cronológicas mejoradas; attempt07 elimina el fragmento lateral
- Runtime/atlas instalado: ninguno; blob de atlas preservado `d024050cbf1b5633ba3a580a47d65cab15e4bad5`
- Pruebas nuevas: auditoría de concurrencia, revisión visual, métricas RGBA y comparación; Fast regression del head anterior aún en reintento al guardar
- Pruebas históricas no repetidas: gameplay, skins, móvil/escritorio, relay y Art Gate integral
- Siguiente acción: limpieza autoral por celda o nueva fuente verdaderamente nativa con alfa binario; después normalizar cuatro celdas 112×112 y recién entonces ejecutar gates de runtime.
