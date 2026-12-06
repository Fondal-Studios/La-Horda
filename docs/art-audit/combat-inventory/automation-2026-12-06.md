# Auditoría de producción de arte — 2026-12-06

## Fuente y alcance de esta ejecución

Repositorio: `Fondal-Studios/La-Horda`, rama `main`.
Commit base inspeccionado: `d5ca3baad635c0df2e9ae6a1148966d36fc31fc1`.

Se cruzaron el manifiesto de producción, el resumen de inventario, el manifiesto de Nano GM, el brief de arte, el atlas runtime y el gate de Nano GM. Esta ejecución fue una auditoría documental del estado versionado; no se ejecutó Chromium ni una partida pública y no se modificaron archivos binarios.

## Inventario verificado disponible

El último inventario versionado informa:

- 3.254 archivos multimedia rastreados.
- 43 héroes y 113 skins.
- 104 tipos de enemigos: 32 normales, 21 subélites, 23 élites, 14 jefes y 14 subjefes.
- 141 apariencias de héroe inspeccionadas por probes.
- 104 tipos de enemigo inspeccionados por probes.
- 154 paquetes de atlas revisados.
- Cero errores de probes de héroes, muestras vacías de héroes y estados vacíos/error de enemigos.
- 13 entidades enemigas con dibujo procedural intencional de arena.

El inventario **no está completo**. Siguen pendientes la revisión de expresiones dinámicas/rutas generadas, clasificación semántica de invocaciones, transformaciones, props y proyectiles, revisión artística cuadro por cuadro, ramas runtime no muestreadas, variantes multijugador/arena y 15 manifestaciones cosméticas universales. Por eso los faltantes globales de assets y cuadros permanecen `null/desconocidos`; no se calcula un total.

## Orden de producción

1. Nano GM — skin alternativa `nano_gm_alt1`, transformación/VFX/proyectiles.
2. Ilkan.
3. Renko.
4. Resto de héroes por defectos comprobados.
5. Invocaciones, enemigos, minibosses y jefes.

No se avanza a Ilkan hasta cerrar el alcance pendiente de Nano GM.

## Nano GM — estado reconciliado

### Cuerpo base

- Atlas: `assets/sprites/champions/nano_gm/codex-v2/atlas.png`.
- 112 cuadros únicos, 28 clips, cuatro direcciones propias y siete estados.
- El gate versionado declara PASS para el cuerpo base.
- No regenerar ni volver a contar estos cuadros.

### Skin Regente del Eclipse Dorado (`nano_gm_alt1`)

- Atlas: `assets/sprites/champions/nano_gm/skins/nano_gm_alt1/atlas.png`.
- El manifiesto registra 21 clips, izquierda por espejo, seis clips de una celda (`idle` y `hit` en tres vistas) y siete slots izquierdos sin arte direccional propio.
- El atlas está clasificado como recolor, no como rediseño de vestuario. Requiere silueta secundaria real: hombreras, aro de eclipse posterior, tatuajes con ribetes dorados y corona baja de oro mate.
- El brief exige mantener halo/eclipses y efectos en capas VFX separadas; no hornearlos en el cuerpo.
- No se encontró evidencia de una skin alternativa aprobada por el Visual Gate.

### Transformación, VFX y proyectiles

Existe implementación procedural en `js/champions/ascension/render.js` y el perfil cosmético apunta allí. La ausencia de PNG no se clasifica como faltante por sí sola. Falta revisión visual exhaustiva de cada rama y prueba runtime específica.

## Clasificación de hallazgos

- **Faltante confirmado:** siete slots direccionales propios de la skin alternativa.
- **Defecto artístico confirmado:** la skin alternativa es un recolor y no cumple el brief de silueta/vestuario.
- **Defecto técnico confirmado en metadatos:** seis clips de la skin son de una sola celda; la izquierda se obtiene por espejo.
- **Procedural intencional:** halo, conductos, alas/ornamentos y Forma del Juicio indicados por el renderer; requieren evaluación visual, no reemplazo automático por PNG.
- **Desconocido:** total global de assets/cuadros faltantes y cobertura de categorías suplementarias.

## Métricas de esta ejecución

| Métrica | Resultado |
|---|---:|
| Assets nuevos integrados | 0 |
| Assets reemplazados | 0 |
| Cuadros únicos nuevos integrados | 0 |
| Generados pendientes de validar | 0 |
| Cambios de runtime | 0 |
| Faltantes globales | Desconocidos; inventario incompleto |

No se generó una hoja nueva: en este entorno no hay una ruta disponible para tomar el archivo binario canónico del repositorio como referencia visual y después incorporar de forma verificable un atlas binario al repositorio. Crear una imagen sin ese enlace de referencia y sin integración binaria reproducible no cumpliría el gate solicitado.

## Próximo gate obligatorio

Producir la skin alternativa desde la referencia canónica de Nano GM y el brief. Debe tener atlas completo, cuatro vistas propias (sin espejar alas asimétricas), siete estados, 28 clips, preview y thumbnail. Validar grilla, alfa, pivotes, densidad, bordes, continuidad y render real; ejecutar `scan_sprites.py`, `roster_visual_test.js` y los gates del runtime. Integrar solamente después de PASS. Luego cerrar la inspección de transformación/VFX/proyectiles y prueba en dispositivo antes de cambiar de héroe.
