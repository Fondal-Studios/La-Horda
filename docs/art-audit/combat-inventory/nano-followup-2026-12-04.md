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
