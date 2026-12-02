# Saelis — corrección 04

Estado: **EN_CORRECCION · FIX_NOT_APPROVED · NO_INTEGRAR**.

## Referencia exacta

`assets/ui/codex/champions/saelis.png` y escala del atlas vigente `assets/sprites/champions/saelis/atlas.png`.

## Resultado nuevo

Attempt05 conserva cuatro poses separadas en secuencia herida→rodilla→colapso→suelo. Mantiene cabello blanco, alas, halo, paleta azul/blanco/oro y báculo con cristal. La fuente fue guardada en cinco partes base64 y su reconstrucción es byte exacta.

El gate técnico la rechaza: 256 niveles de alfa, 491100 píxeles parciales y sólo 93 plenamente opacos. No está normalizada en cuatro celdas 112×112. No se aplicó umbral, filtro, reducción ni limpieza automática.

## Alcance preservado

- 0 cuadros instalados;
- 0 PNG/WebP runtime modificados;
- 0 cambios en renderer, skins, mecánicas o balance;
- PR312 continúa como borrador FIX/NO_INTEGRAR.
