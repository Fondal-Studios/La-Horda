# Nano GM — seguimiento de auditoría de arte, 2026-12-04

Base examinada: `main` en `3d46c39c20af62a2071e59f3eb265a1bd288718a`.

## Estado corregido del cuerpo base

El cuerpo base de Nano GM **ya está integrado** en `assets/sprites/champions/nano_gm/codex-v2/`; no debe volver a contarse como pendiente ni regenerarse. La entrega vigente es la registrada en `docs/art-gate/nano-gm-codex-v2/README.md` y `docs/art-production/manifest.json`:

- 3 archivos nuevos de runtime (PNG, WebP y metadatos), 0 reemplazados.
- 112 cuadros únicos aprobados, 28 clips propios, 7 estados × 4 direcciones.
- 184 comprobaciones runtime PASS; density/packing y cuatro direcciones competitivas PASS en práctica local.
- No equivale a validación multiplayer real ni a certificación de FPS en dispositivos.

Las siete hojas antiguas de `art-source/sprite-rework/nano_gm/` son fuentes históricas superadas, no una segunda tanda lista para integrar.

## Trabajo que sigue abierto dentro de Nano GM

### Skin `nano_gm_alt1`

El registro de producción y la inspección de metadatos señalan:

- 21 clips declarados.
- La dirección izquierda se resuelve por espejo: siete estados sin secuencia izquierda propia (idle, walk, attack, cast, ultimate, hit, death).
- Seis clips tienen una sola celda: idle/hit en down, side y up.
- La skin conserva su atlas y efectos; el gate del cuerpo base no la aprueba artísticamente.

No se genera una hoja alternativa a ciegas: la especificación actual solo dice “nuevo outfit variant” y no fija el diseño concreto del vestuario. Antes de dibujar hay que recuperar la referencia aprobada de la skin o una decisión visual inequívoca; no se deben inventar colores/ropa ni cambiar la identidad del personaje.

### Transformación, VFX y proyectiles

Auditoría estática de consumidores actuales:

- `js/champions/vfx-b/nano_gm.js` registra efectos propios: `nano.sentence`, `nano.edict`, `nano.invert` y `nano.judgement`, además de motivos, haces, decals y partículas.
- `js/champions/ascension/render.js` contiene geometría procedural para halo, conductos y Forma del Juicio.
- El cuerpo base nuevo declara alas embebidas; el consumidor evita dibujar una segunda pareja de plumas procedurales cuando el pack cargado declara `embeddedWings`. No se debe “corregir” eliminando la geometría procedural de halo/conductos/transformación, que cumple otra función.
- La revisión actual es de código/registro, no una aprobación visual de todas las ramas ni una medición en dispositivo.

## Resultado de esta ejecución

- Entidad trabajada: Nano GM (seguimiento del cuerpo base, skin y efectos).
- Assets nuevos integrados: 0.
- Assets reemplazados: 0.
- Cuadros nuevos integrados: 0.
- Fuentes generadas pendientes de validar: 0 nuevas en esta ejecución.
- Cuerpo base: 0 clips pendientes según gate vigente.
- Skin alternativa: 7 slots direccionales propios pendientes y 6 clips estáticos por corregir; estos son defectos de cobertura/animación, no faltantes globales de archivos.
- Faltantes globales: desconocidos; el inventario semántico conserva `scopeComplete:false`.
- Próxima prioridad: resolver referencia visual de `nano_gm_alt1`, producir sus direcciones/estados propios y ejecutar gate de densidad, runtime, apariencias y combate. Después cerrar la auditoría visual de transformación/VFX/proyectiles de Nano GM. No pasar a Ilkan hasta cerrar el alcance de Nano.

## Evidencia

- `docs/art-gate/nano-gm-codex-v2/README.md`
- `docs/art-gate/nano-gm-codex-v2/runtime.json`
- `docs/art-gate/nano-gm-codex-v2/competitive.json`
- `docs/art-production/manifest.json`
- `docs/art-audit/combat-inventory/nano-audit-2026-11-26.json`
- `js/champions/vfx-b/nano_gm.js`
- `js/champions/ascension/render.js`

Esta nota no modifica assets ni runtime y no declara el inventario global completo.


## Reconciliación de evidencia — 2026-12-05

Se corrigió una afirmación del apartado anterior: **sí existe una especificación visual suficientemente concreta para la skin `nano_gm_alt1`**. La referencia autoritativa es `docs/founders/ART_BRIEFS.md`, sección “Nano GM”, y el registro de cosméticos en `docs/production/ascension/nano_gm.json`. El diseño exige hombreras con aro de eclipse detrás, ribetes dorados dibujados en los tatuajes y corona baja de oro mate; el VFX del eclipse corresponde a `ASC_SKIN_PROFILES` y debe permanecer como capa separada. Por tanto, ya no corresponde bloquear el trabajo por falta de concepto. La fuente anterior que pide un genérico “new outfit variant” es una instrucción histórica incompleta y queda subordinada a ese brief.

### Hallazgos cruzados

1. `docs/art-gate/nano-gm-codex-v2/README.md` y `art-source/sprite-rework/nano_gm/status.json` certifican el cuerpo base: 112 cuadros únicos, 28 clips y 4 direcciones propias; no regenerar ni contar otra vez.
2. `docs/art-production/manifest.json` registra la skin alternativa como atlas propio con 21 clips, izquierda por espejo y seis clips de una celda. Esto confirma defectos reales de cobertura, pero la documentación de la entrega base no autoriza a afirmar que la skin también está aprobada.
3. `docs/art/ATLAS_ARTE.md` etiqueta la skin `FALTA_ANIMACION`; `docs/art-brief/ASSETS_FALTANTES_CAMPEONES.md` clasifica `nano_gm_alt1` como recolor (IoU ≥ 0,90) y pide rediseño. Es un defecto artístico independiente de los huecos de clips.
4. `js/champions/ascension/render.js` implementa halo, alas/ornamentos, conductos y Forma del Juicio de manera procedural. Son capas intencionales, no assets PNG ausentes. La skin no debe hornear sus VFX dentro del cuerpo.
5. `docs/art-audit/combat-inventory/summary.json` mantiene `scopeComplete:false`, categorías suplementarias sin cerrar y faltantes globales `null`. No se publican totales globales.

### Estado de esta ejecución

- Entidad: Nano GM — auditoría documental reconciliada; no se generó ni integró una imagen nueva.
- Assets nuevos integrados: 0. Reemplazados: 0. Cuadros únicos nuevos: 0.
- Fuentes generadas pendientes de validar: 0.
- Cuerpo base: 0 clips pendientes según gate vigente.
- Skin alternativa: siete slots direccionales propios pendientes; seis clips estáticos pendientes de redibujo/animación; además, atlas marcado como recolor y requiere rediseño. No se suman categorías distintas como si fueran un único conteo de cuadros.
- Transformación/VFX/proyectiles: existe implementación procedural; revisión visual rama por rama sigue pendiente.
- Inventario global: abierto; faltantes globales desconocidos.

### Siguiente paso de producción

Producir la skin completa de `nano_gm_alt1` con la hoja canónica de Nano GM como referencia obligatoria y el brief de fundadores como contrato de vestuario. El atlas debe tener las mismas 7 animaciones y 4 vistas propias del cuerpo base, mantener los tatuajes legibles y el vestuario oscuro/dorado; aro de eclipse y efectos quedan en capa VFX. Pasar packing, alfa binaria, densidad, pivotes, Roster Visual Gate, render de los 28 clips y prueba de selección/combate antes de integrar. No reutilizar el atlas de cuerpo base recoloreándolo ni espejar una vista con las alas asimétricas.

Esta reconciliación no declara aprobada la skin ni completa la auditoría de Nano GM o del juego.
