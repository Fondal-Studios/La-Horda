# TEST_ATTEMPTS — Saelis corrección 05

## Pruebas nuevas

- Auditoría fresca main/PR/blob de atlas: PASS; no hubo trabajo concurrente sobre el atlas de Saelis.
- Revisión visual attempt06: PASS sólo como fuente; identidad Códice y cronología legibles.
- Medición RGBA attempt06: FAIL, 256 niveles alfa y 542.506 píxeles parciales.
- Edición dirigida sólo a transparencia attempt07: FAIL, 256 niveles alfa y 540.458 píxeles parciales.
- Comparación attempt06/07: PASS como evidencia; attempt07 elimina el fragmento del borde izquierdo y conserva las cuatro poses.
- Instalación/runtime: no ejecutados porque el gate de fuente falló.

## Histórico no repetido

Gameplay, skins, móvil/escritorio, relay y Art Gate integral no se repitieron porque no existe candidato instalable. El reintento independiente de Fast regression del head anterior seguía en curso durante el checkpoint; no se usa como aprobación de arte.
