# Revisión visual — Oriel idle

Estado: **EN_CORRECCION · FIX_NOT_APPROVED · NO_INTEGRAR**.

## Confirmado

- La referencia exacta es `assets/ui/codex/champions/oriel.png`.
- Base, `oriel_alt1` y `oriel_alt2` conservan cuerpo, llave, rostro, paleta y silueta del Códice.
- Las 36 celdas runtime anteriores por atlas son RGBA idénticas.
- Cada dirección idle pasa de una pose a tres; el consumidor propone `origen, alta, origen, baja`.
- Alfa binario y cero píxeles opacos en los bordes de las 18 celdas nuevas.
- `js/modes/crystal-wars/atlas.js` declara 448×1232, marcos 36–41 y las mismas secuencias idle.
- El inventario generado reconoce Oriel y sus dos skins como `CODEX_OK`; la comprobación canónica pasa.
- Revisión estática disponible en `review-idle-cycle.png`, `review-idle-cycle-2x.png` y un GIF por apariencia.

## Pendiente antes de integrar

- Capturas antes/después dentro del renderer real a escala de juego.
- Matriz escritorio/móvil, arenas y las tres apariencias.
- Verificación multijugador si el ciclo comparte estado remoto relevante.
- Art Gate integral y todos los workflows del head exacto.

La evidencia estática no aprueba la integración.
