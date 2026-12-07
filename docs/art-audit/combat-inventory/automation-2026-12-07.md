# Auditoría de producción de arte — 2026-12-07

## Base inspeccionada

- Repositorio: `Fondal-Studios/La-Horda`
- Rama: `main`
- HEAD verificado al iniciar: `e9346b5fc7771f8554a17c25b9600493d51edcba`
- Manifiesto: `docs/art-production/manifest.json`
- Resumen de inventario: `docs/art-audit/combat-inventory/summary.json`
- Esta entrega es auditoría de repositorio y runtime estático. No se modificaron PNG/WebP ni código de combate y no se ejecutó una partida de navegador.

## Inventario global disponible

El último resumen versionado registra 3.254 archivos multimedia rastreados, 43 héroes, 113 skins y 104 tipos de enemigos (32 normales, 21 subélite, 23 élite, 14 jefes y 14 subjefes). También registra 141 apariencias de héroe muestreadas, 104 tipos de enemigo muestreados y 154 paquetes de atlas comprobados.

`scopeComplete` permanece `false`. Siguen pendientes expresiones/rutas dinámicas, combinaciones universales de cosméticos, ramas multijugador/arena no muestreadas y clasificación/validación semántica completa de invocaciones, transformaciones, proyectiles, props y UI. Los faltantes globales de assets y cuadros continúan `null/desconocidos`; las cifras de archivos rastreados no son faltantes ni equivalen a assets aprobados.

## Nano GM — hallazgos cruzados

### Cuerpo base

- Existe `assets/sprites/champions/nano_gm/codex-v2/atlas.png`, `atlas.webp` y `meta.json`.
- El metadata define celdas de 192×128, 8 columnas, 112 índices, 28 clips (7 estados × 4 direcciones) y `embeddedWings:true`.
- La entrega histórica del manifiesto atribuye a esta base 112 cuadros únicos y 28 clips. Esta ejecución no los vuelve a contar como nuevos.
- El cargador de ascensión `js/champions/ascension/render.js` llama a `ascNanoWings`; ese renderer omite las alas procedurales cuando el pack listo declara `embeddedWings`.

### Conflicto de contrato visual que bloquea una nueva hoja

Hay una contradicción documental/runtime que debe resolverse antes de producir otra hoja de Nano GM:
- `docs/founders/ART_BRIEFS.md`, sección Nano GM, dice expresamente que las alas NO van en el atlas y deben ser una capa VFX asimétrica.
- El metadata actual de `codex-v2` declara `embeddedWings:true`, y el renderer usa esa bandera para no dibujar la capa procedural de alas.
- El pedido del propietario exige conservar ala anatómica derecha violeta y ala izquierda dorada, sin invertirlas al girar.

No se debe borrar el arte existente ni regenerar el cuerpo base. Antes de modificar la arquitectura hay que decidir/documentar si las alas del cuerpo codex-v2 son el diseño aprobado o si deben volver a una capa VFX asimétrica. Mientras tanto se conserva el estado publicado y se evita una mezcla de dos sistemas de alas.

### Skin Regente del Eclipse Dorado (`nano_gm_alt1`)

- El directorio actual contiene `atlas.png` (291.490 bytes) y `preview.png` (9.178 bytes); no contiene `meta.json`.
- El registro de producción histórico describe 21 clips, siete estados sin secuencia izquierda propia (resueltos por espejo) y seis clips de una sola celda: idle/hit en down/side/up.
- El brief autoritativo exige hombreras, aro de eclipse posterior, ribetes dorados en tatuajes y corona baja de oro mate. Los efectos de eclipse deben seguir en capa separada.
- La auditoría de arte clasifica el atlas actual como recolor, no como rediseño de silueta/vestuario. La falta de un metadata junto al PNG no demuestra por sí sola que el runtime no pueda cargarlo: parte de la configuración de packs está embebida en JS. Se necesita rastrear el registro exacto de alt1 y su carga antes de cambiarlo.

### Transformación, VFX y proyectiles

- `js/champions/vfx-b/nano_gm.js` contiene los efectos propios de Nano.
- `js/champions/ascension/render.js` dibuja proceduralmente halo, conductos, Forma del Juicio y efectos de habilidades.
- Estas capas procedurales son intencionales; su ausencia como PNG no se cuenta automáticamente como faltante.
- En esta ejecución no se hizo una revisión visual de todas las ramas ni una prueba pública.

## Clasificación

| Categoría | Evidencia | Estado |
|---|---|---|
| Faltante técnico/local | 7 slots izquierdos propios en alt1 se resuelven por espejo | Confirmado en el ledger anterior |
| Defecto de animación | 6 clips de alt1 son de una celda | Confirmado en el ledger anterior |
| Defecto artístico | alt1 es recolor y no cumple la silueta del brief | Confirmado documentalmente |
| Conflicto de especificación | alas embebidas en metadata vs alas VFX según ART_BRIEFS | Confirmado; requiere decisión/normalización |
| Procedural intencional | halo, conductos, transformación y VFX de Nano | Confirmado por código |
| Desconocido | faltantes globales y cobertura de todas las ramas | No cuantificar todavía |

## Contabilidad de esta ejecución

- Entidad: Nano GM — auditoría de base, skin y capas de transformación.
- Assets nuevos integrados: **0**.
- Assets reemplazados: **0**.
- Cuadros únicos nuevos integrados: **0**.
- Fuentes generadas pendientes de validar: **0**.
- Cuerpo base: 0 clips pendientes según el gate versionado; no revalidado en navegador hoy.
- Skin alt1: 7 direcciones izquierdas propias pendientes y 6 clips estáticos pendientes; rediseño de silueta pendiente.
- Faltantes globales: **desconocidos**; inventario incompleto.
- Héroes/enemigos aprobados: se conserva el registro histórico del manifiesto; no se extrapola como recuento de aprobación total del roster.

## Bloqueo concreto y siguiente acción

No se generó una hoja nueva: en este entorno la imagen binaria canónica del Códice no se pudo recuperar como referencia visual utilizable por ImageGen y tampoco hay una vía verificada para incorporar un PNG binario generado al repo desde esta ejecución. Generar una skin de memoria rompería el requisito de usar la referencia aprobada.

Próximo paso: resolver el contrato de alas con ART_BRIEFS/runtime, recuperar la referencia visual canónica de Nano GM y producir una hoja completa propia para alt1 (sin espejo de las alas), importarla con la herramienta del repositorio y pasar los gates existentes. No avanzar a Ilkan hasta cerrar la skin y la auditoría de VFX/transformación de Nano.

## Evidencia

- `docs/art-production/manifest.json`
- `docs/art-audit/combat-inventory/summary.json`
- `assets/sprites/champions/nano_gm/codex-v2/meta.json`
- `assets/sprites/champions/nano_gm/skins/nano_gm_alt1/atlas.png`
- `assets/sprites/champions/nano_gm/skins/nano_gm_alt1/preview.png`
- `docs/founders/ART_BRIEFS.md`
- `docs/production/ascension/nano_gm.json`
- `js/champions/ascension/render.js`
- `js/champions/vfx-b/nano_gm.js`

Esta auditoría no declara terminada la entidad ni el inventario global.
