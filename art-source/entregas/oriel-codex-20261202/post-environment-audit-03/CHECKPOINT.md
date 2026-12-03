# Oriel — checkpoint de entorno 03

- Estado: **EN_CORRECCION / FIX_NOT_APPROVED / NO_INTEGRAR**.
- PR: https://github.com/Fondal-Studios/La-Horda/pull/313
- Rama: `art/oriel-codex-idle-20261202`.
- Main fresco auditado: `3d46c39c20af62a2071e59f3eb265a1bd288718a`.
- Head fresco auditado: `2ed804a3dd8bf4673eccdbb9a91cf92b17c21a56`.
- Referencia exacta preservada: `assets/ui/codex/champions/oriel.png`.

## Evidencia nueva

- El launcher `/usr/bin/chromium` existe, pero su línea de ejecución apunta a `/usr/lib/chromium/chromium`.
- Ese binario no existe; `chromium --version` termina con código 127 antes de cargar una página.
- No se encontró otro ejecutable Chrome/Chromium utilizable en las rutas del sistema auditadas.
- Capturas nuevas: 0. No se infiere aprobación visual desde hojas estáticas.
- Cambios de atlas, runtime o mecánicas en esta pasada: 0.

## CI del head auditado

- QA regresión central `46984474345`: SUCCESS.
- QA regresión central `46932112579`: SUCCESS.
- QA regresión central `46937157959`: CANCELLED por ejecución duplicada; no se cuenta como aprobación ni fallo del componente.
- Emoji lint `46930279501`: SUCCESS.
- El estado combinado clásico no devolvió contextos adicionales.

## Cierre

El bloqueo de captura real queda demostrado y reproducible. PR313 permanece borrador/FIX/NO_INTEGRAR; no se hizo merge. El próximo paso sigue siendo ejecutar la matriz antes/después en un entorno con Chromium válido y revisar escritorio, móvil, arenas y las tres apariencias.
