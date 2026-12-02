# Intentos y pruebas

## Nueva pasada 2026-12-02

- `build_idle.py`: PASS; tres atlas 448×1232, 42 celdas cada uno.
- `verify_idle.py`: PASS; celdas 0–35 idénticas, alfa binario, cambios confinados a regiones de anillos, bordes transparentes.
- `node --check js/champions/ascension/art.js`: PASS.
- `node --check js/modes/crystal-wars/atlas.js`: PASS.
- `node tests/competitive-roster.test.js`: PASS; 38 campeones y todos los marcos declarados dentro del atlas.
- `python3 -m unittest discover -s tools/art/aelith-recovery -p test_reconstruct.py`: PASS; 4 tests, incluida mutación del literal Aelith rechazada.
- `node tools/art/build-art-atlas.js --check`: PASS tras sincronizar metadatos, tamaños, estados y retirar sólo el gap idle de Oriel.
- `sync_inventory.js`: reproducción acotada del inventario con `serialize`, `renderMd` y `sourcesDigest` canónicos del generador.
- Revisión visual de hoja base+skins: PASS para identidad y continuidad local.

## Correcciones frente al primer head de PR313

- El primer CI detectó `atlas.js` todavía en 448×1008: corregido a 448×1232 con marcos 36–41.
- El test Aelith fijaba por hash todo `ascension/art.js`: se conserva el fail-closed de Aelith sobre su literal exacto, evitando bloquear el cambio Oriel en el mismo registro.
- No se atribuyen como válidos los checks del primer head al head nuevo.

## Captura de renderer real

- Attempt01, Playwright por omisión: FAIL antes de cargar página; falta `chromium_headless_shell-1234`.
- Attempt02, `CHROMIUM_PATH=/usr/bin/chromium`: FAIL antes de cargar página; el wrapper apunta a `/usr/lib/chromium/chromium`, que no existe.
- Se produjeron 0 capturas; no hubo página ni errores de juego observables.

Gameplay, relay, rendimiento, matriz integral y Art Gate siguen pendientes. El bloqueo de navegador no se convierte en aprobación visual.
