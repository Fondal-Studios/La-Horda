# Saelis — corrección 03

Estado: **EN_CORRECCION · FIX_NOT_APPROVED · NO_INTEGRAR**.

## Referencia exacta

`assets/ui/codex/champions/saelis.png` y escala del atlas vigente `assets/sprites/champions/saelis/atlas.png`.

## Resultado nuevo

`death-strip-attempt04.png` mejora la lectura respecto de los intentos preservados: presenta exactamente cuatro poses separadas en secuencia herida→rodilla→colapso→suelo. Mantiene cabello blanco, alas, halo, paleta azul/blanco/oro y báculo con cristal.

La fuente no supera el gate técnico: conserva 256 niveles de alfa, 692244 píxeles parciales y sólo 242 plenamente opacos. La silueta está rodeada por una franja semitransparente incompatible con el atlas nativo. Tampoco se ha normalizado en cuatro celdas 112×112.

No se aplicó umbral, filtro, reducción ni limpieza automática para fabricar un PASS. No se extrajeron celdas ni se modificó el atlas vigente.

## Alcance preservado

- 0 cuadros instalados;
- 0 PNG/WebP runtime modificados;
- 0 cambios en renderer, skins, mecánicas o balance;
- PR312 continúa como borrador FIX/NO_INTEGRAR.


## Cierre remoto posterior

El blob PNG publicado quedó truncado (786445 bytes frente a 1250280 esperados) y fue retirado. Attempt04 queda sólo como intento histórico; no hay fuente válida ni cuadro instalado procedente de esa pasada.
