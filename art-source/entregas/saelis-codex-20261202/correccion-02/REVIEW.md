# Saelis — corrección 02

Estado: **EN_CORRECCION · FIX_NOT_APPROVED · NO_INTEGRAR**.

## Referencia exacta

`assets/ui/codex/champions/saelis.png` y escala del atlas vigente `assets/champions/saelis.png`.

## Resultado nuevo

`death-strip-attempt03.png` conserva mejor la identidad del intento 02: halo, alas, báculo y progresión herida→rodilla→colapso→suelo. La inspección visual confirma cuatro poses separadas, pero el gate técnico rechaza la fuente: 256 niveles de alfa, 374768 píxeles parciales, sólo 154 plenamente opacos, 1938 píxeles rojos dominantes y fragmentos desconectados entre poses.

No se aplicó umbral, filtro ni limpieza automática para fabricar un PASS. No se extrajeron celdas ni se modificó el atlas vigente.

## Alcance preservado

- 0 cuadros instalados;
- 0 PNG/WebP runtime modificados;
- 0 cambios en renderer, skins, mecánicas o balance;
- PR312 continúa como borrador FIX/NO_INTEGRAR.
