# CHECKPOINT — Aurelia Vitral · corrección 04

Estado: **PASS_SOURCE_CONTAINMENT / EN_CORRECCION / FIX_NOT_APPROVED / NO_INTEGRAR**.

- Base y `main` auditados: `3d46c39c20af62a2071e59f3eb265a1bd288718a`.
- Head de partida de PR314: `9380df98e35f657119079ecee036ecae7f264942`.
- Referencia exacta: `assets/ui/codex/champions/aurelia.png`, SHA-256 `fa0a30c45862c4ed37225731e87d13324a99f597b30dbb7186ce9f452a97ebc4`.
- Se regeneraron cast 0–3 y ultimate 0–3 de Vitral del Mediodía como una hoja fuente 4×2.
- La extracción reproducible conserva el RGBA generado, elimina fragmentos aislados menores a 50 píxeles conectados y centra sin reescalar ni filtrar.
- Gate de confinamiento: 8/8 celdas, margen mínimo 13,32 %, ninguna toca borde.

Las fuentes anteriores permanecen preservadas. Esta corrección no reemplaza todavía las celdas de producción 03: conserva alfa parcial y resolución 443×443, por lo que no es atlas runtime. Instalación: 0 atlas, 0 cambios de consumidor, 0 capturas de gameplay.

Próximo gate: autoría nativa 112×112 con alfa binario y continuidad; recién después forjar atlas reproducible y validar renderer real.
