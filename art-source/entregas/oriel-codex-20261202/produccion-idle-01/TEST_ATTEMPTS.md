# Intentos y pruebas

## Nueva pasada 2026-12-02

- `build_idle.py`: PASS; tres atlas 448×1232, 42 celdas cada uno.
- `verify_idle.py`: PASS; celdas 0–35 idénticas, alfa binario, cambios confinados a regiones de anillos, bordes transparentes.
- `node --check js/champions/ascension/art.js`: PASS.
- Revisión visual de la hoja base+skins: PASS para identidad y continuidad local.

## No ejecutado

Gameplay, relay, rendimiento, matriz integral y Art Gate. No se heredan como aprobados desde pruebas históricas.

## Captura de renderer real

- Attempt01, Playwright por omisión: FAIL antes de cargar página; falta `chromium_headless_shell-1234`.
- Attempt02, `CHROMIUM_PATH=/usr/bin/chromium`: FAIL antes de cargar página; el wrapper apunta a `/usr/lib/chromium/chromium`, que no existe.
- Se produjeron 0 capturas; no hubo página ni errores de juego observables.
- `node tools/art/build-art-atlas.js --check`: PASS (`ATLAS_ARTE --check OK`).

El bloqueo de navegador no se convierte en aprobación visual.
