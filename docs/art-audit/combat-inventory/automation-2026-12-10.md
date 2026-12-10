# Auditoría y producción de arte — 2026-12-10

**Entidad activa:** Nano GM / Regente del Eclipse Dorado.  
**Resultado:** recuperación de fuente, generación de un candidato y gate técnico. Sin integración de arte.

## Fuentes y contrato verificados

- `docs/ART_BIBLE.md`: pixel art nativo, alfa estrictamente 0/255, grilla estable, consistencia por estado y VFX fuera del cuerpo.
- `docs/founders/ART_BRIEFS.md`: Nano GM debe conservar rulos oscuros, tatuajes negros en ambos brazos, túnica negra con oro contenido; alas fuera del atlas corporal. La skin Regente del Eclipse Dorado añade corona baja mate, aro de eclipse, hombreras y ribetes dorados en tatuajes.
- `docs/production/ascension/nano_gm.json`: define kit y VFX de habilidades; no se modifica gameplay.
- `js/champions/ascension/art.js`: el cuerpo base carga 112 celdas, 28 clips, 7 estados × 4 direcciones. La skin alt1 registra 36 celdas y 21 clips; left usa espejo y seis clips idle/hit son de una sola celda.
- `docs/art-audit/combat-inventory/summary.json`: `scopeComplete=false`; no se calculan faltantes globales.

## Recuperación de la fuente de conversación

Se recuperó `atlas_de_sprites_del_guardián_alado.png` (1262×1246 RGBA). No es un atlas 4×4 aceptable: incluye alas dentro del cuerpo, composición irregular/no divisible en celdas iguales y 753.763 píxeles con alfa parcial. Se conserva como fuente de conversación no validada; no se cuenta como asset integrado ni como cuadro utilizable.

## Candidato ImageGen de esta ejecución

Se generó un candidato de Regente del Eclipse Dorado (1254×1254 RGBA). Gate:
- alfa 0/255: **FAIL** — 562.410 píxeles con alfa parcial.
- grilla exacta 4×4 de celdas uniformes: **FAIL** — no hay separación de celdas reproducible.
- identidad/skin: revisión visual preliminar; no se puede certificar frente a la hoja canónica del Códice porque no se incorporó esa referencia como imagen de control en esta generación.
- pivotes, continuidad temporal y render real en motor: no ejecutados.

**Resultado: REJECT.** No recortar ni filtrar para ocultar el fallo; regenerar con fuente canónica adjunta y luego pasar el pipeline del repositorio.

## Hallazgo técnico conservado

El contrato de alas continúa en conflicto: la Art Bible/brief exige alas VFX separadas, mientras que el atlas base histórico y su metadata las incorporan y el renderer suprime la capa procedural cuando `embeddedWings=true`. No cambiar el flag aislado. Primero hace falta un atlas corporal aprobado sin alas y prueba de orientación anatómica en las cuatro direcciones: ala derecha violeta y ala izquierda dorada, sin invertir ni duplicar.

## Contabilidad de esta ejecución

| Métrica | Resultado |
|---|---:|
| Assets nuevos integrados | 0 |
| Assets reemplazados | 0 |
| Cuadros únicos integrados | 0 |
| Candidatos ImageGen generados | 1 |
| Candidatos rechazados | 1 |
| Generados pendientes de validar | 0 |
| Skin alt1: clips left propios pendientes | 7 |
| Skin alt1: clips idle/hit de una celda | 6 |
| Base Nano GM: clips pendientes en registro histórico | 0 |

Faltantes globales: **desconocidos** (inventario incompleto). No se publica total global.

## Estado de inventario y aprobaciones

El resumen existente registra 3.254 archivos multimedia, 43 héroes, 113 skins y 104 tipos de enemigos; 141 apariencias de héroe y 104 tipos de enemigo fueron muestreados técnicamente, y 154 paquetes de atlas revisados. Estos muestreos no equivalen a aprobación artística. Siguen pendientes expresiones dinámicas, clasificación semántica completa de invocaciones/transformaciones/VFX/proyectiles/props/UI, ramas de modos/arenas/multijugador y revisión artística por cuadro.

- Héroes con auditoría integral cerrada: 0; Nano GM tiene base histórica aprobada, pero entidad/skin/VFX aún abiertos.
- Enemigos con gate artístico cerrado: 0; 104 tipos muestreados técnicamente, no aprobados artísticamente.
- Entidad activa: Nano GM. Ilkan y Renko no comienzan hasta cerrar sus pendientes.

## Bloqueos y correcciones de registro

La API de GitHub conectada sí ofrece operaciones Git de blobs/trees que pueden transportar contenido base64; por eso no se repite como bloqueo absoluto la afirmación anterior de que la integración binaria es imposible. En esta ejecución no hubo binario que superara el Visual Gate. No se ejecutaron pruebas de motor, dispositivo, partida pública ni multiplayer; no se declara despliegue.

**Siguiente paso:** regenerar únicamente la skin alt1 con la hoja canónica del Códice como referencia visual adjunta; atlas corporal sin alas, celdas uniformes, alfa duro 0/255 y animación real. Mantener alas procedurales separadas y validar anatomía antes de tocar el loader.
