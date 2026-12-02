# Revisión visual — Oriel idle

Estado: **EN_CORRECCION · FIX_NOT_APPROVED · NO_INTEGRAR**.

## Confirmado

- Base, `oriel_alt1` y `oriel_alt2` conservan cuerpo, llave, rostro, paleta y silueta del Códice.
- Las 36 celdas runtime anteriores son RGBA idénticas.
- Cada dirección idle pasa de una pose a tres poses distintas; el consumidor propone la secuencia `origen, alta, origen, baja`.
- Alfa binario y cero píxeles opacos en los bordes de las seis celdas nuevas.
- Revisión estática: `review-idle-cycle.png` y `review-idle-cycle-2x.png`; GIF por apariencia incluido.

## Pendiente antes de integrar

- Capturas antes/después dentro del renderer real a escala de juego.
- Matriz escritorio/móvil, arenas y las tres apariencias.
- Verificación multijugador sólo si el ciclo visual comparte estado remoto relevante.
- Art Gate integral y todos los workflows del head exacto.

La ausencia de estas pruebas impide aprobar o instalar el componente en main.
