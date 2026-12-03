# CHECKPOINT — Oriel idle Códice

- Estado: `EN_CORRECCION / FIX_NOT_APPROVED / NO_INTEGRAR`.
- PR remoto: `#313`, rama `art/oriel-codex-idle-20261202`, head de producción correctiva `a65aaac8859d6e8ea2456f6776cbb5ceda4b71b6`.
- Base auditada: main `3d46c39c20af62a2071e59f3eb265a1bd288718a`.
- Referencia exacta: `assets/ui/codex/champions/oriel.png`.
- Producido: 18 celdas nuevas, seis por apariencia (base y dos skins), para completar tres poses idle por dirección.
- Preservado: 108 celdas anteriores, 36 por atlas, RGBA idénticas.
- Consumidores candidatos de rama: `js/champions/ascension/art.js` y `js/modes/crystal-wars/atlas.js`; 0 integración en main.
- Corrección de CI: metadatos Crystal Wars alineados a 448×1232/42 celdas; el guard Aelith conserva sus tres hashes y ahora fija el literal Aelith dentro del registro compartido, sin bloquear cambios ajenos en Oriel.
- Inventario canónico regenerado: Oriel base+skins pasan a `CODEX_OK`, se retira sólo el gap `idle` de Oriel y `ATLAS_ARTE --check` pasa.
- Pruebas nuevas: build/confinamiento/alfa/bordes, sintaxis, roster competitivo 38 campeones, 4 tests Aelith y `ATLAS_ARTE --check` PASS.
- Bloqueo concreto: dos intentos de captura abortaron antes de cargar el juego porque no hay un ejecutable Chromium válido; 0 capturas generadas.
- Pendiente: capturas de gameplay, matriz de apariencias/viewports/arenas, Art Gate y todos los checks del nuevo head exacto.
- Próximo paso: obtener capturas reales antes/después; mantener el PR en draft/FIX hasta validar legibilidad y movimiento a escala de juego.
