# CHECKPOINT — Oriel idle Códice

- Estado: `EN_CORRECCION / FIX_NOT_APPROVED / NO_INTEGRAR`.
- Base auditada: main `3d46c39c20af62a2071e59f3eb265a1bd288718a`.
- Referencia exacta: `assets/ui/codex/champions/oriel.png`.
- Producido: 18 celdas nuevas en total, seis por apariencia (base y dos skins), para completar tres poses idle por dirección.
- Preservado: 108 celdas anteriores en total, 36 por atlas, RGBA idénticas.
- Consumidor candidato montado sólo en la rama: `js/champions/ascension/art.js`; todavía no integrado en main.
- Pruebas nuevas: build, confinamiento de píxeles, alfa, bordes, sintaxis y `ATLAS_ARTE --check` PASS.
- Bloqueo concreto: dos intentos de captura abortaron antes de cargar el juego porque no hay un ejecutable Chromium válido; 0 capturas generadas.
- Pendiente: capturas de gameplay, matriz de apariencias/viewports/arenas, Art Gate y CI exacto.
- Próximo paso: montar la rama en el juego, capturar antes/después y sólo entonces decidir si las poses son suficientemente legibles a escala real.
