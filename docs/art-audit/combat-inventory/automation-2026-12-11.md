# Auditoría y producción de arte de combate — 2026-12-11

## Alcance de esta ejecución

Entidad activa: **Nano GM / Regente del Eclipse Dorado**. No se avanzó a Ilkan ni Renko.

Base verificada: rama `main`, commit observado `12e98a73f9aeca012995530f1e41cfc6b28a84a4` al consultar los archivos del repositorio. La auditoría global conserva `scopeComplete:false`; no se calcula ningún total global de faltantes.

## Inventario y evidencia del repositorio

Se consultaron `docs/ART_BIBLE.md`, `docs/founders/ART_BRIEFS.md`, `docs/art-audit/combat-inventory/README.md`, `summary.json`, `registries.json`, `manifest.json`, el atlas y metadatos de Nano GM y `js/champions/ascension/render.js`.

El resumen verificable del inventario registra:
- 3.254 archivos multimedia rastreados.
- 43 héroes.
- 113 apariencias adicionales.
- 104 tipos de enemigos: 32 normales, 21 subélites, 23 élites, 14 subjefes y 14 jefes.
- 154 packs de atlas comprobados.
- 48 formas procedurales registradas; no equivalen todas a transformaciones de cuerpo.
- 315 entradas en `VFX_SPR_EXTRA`; incluye referencias reutilizadas, no equivale a 315 efectos únicos.
- 116 iconos de píxel generados por código.
- 141 apariencias muestreadas en runtime y 104 tipos de enemigo muestreados.

Estas cifras describen lo registrado y muestreado, no un inventario semántico completo ni una aprobación artística.

### Categorías con alcance pendiente
- Expresiones dinámicas y rutas generadas.
- Las 15 manifestaciones cosméticas universales combinadas con cada héroe.
- Correspondencia semántica y ramas reales de invocaciones, transformaciones, props, proyectiles y UI.
- Ramas fuera de los estados muestreados, modos competitivos, multiplayer y variantes de arena.
- Revisión artística cuadro por cuadro contra las 43 referencias canónicas y la Master Reference.

## Nano GM — hallazgos

### Identidad canónica
El brief exige rulos oscuros, tatuajes negros en ambos brazos, ropa negra con oro contenido y alas fuera del atlas corporal. La skin Regente del Eclipse Dorado agrega corona baja mate, aro de eclipse, hombreras y ribetes dorados en los tatuajes.

La instrucción de orientación del propietario se conserva como requisito: **ala anatómica derecha violeta y ala anatómica izquierda dorada**, sin invertirlas al cambiar de dirección.

### Atlas base actual
`assets/sprites/champions/nano_gm/codex-v2/meta.json` define celdas 192×128, 8 columnas, 112 índices, 28 clips (7 estados × 4 direcciones) y `embeddedWings:true`. El renderer de ascensión suprime las alas procedurales cuando el pack declara alas embebidas. Esto evita duplicación visual, pero el atlas no cumple el contrato de cuerpo sin alas del brief. No se modificó el flag ni el atlas.

### Skin alternativa
El ledger previo identifica el pack `nano_gm_alt1` con 21 clips, izquierda espejada y seis clips idle/hit de una sola celda. En esta consulta no se encontró `assets/sprites/champions/nano_gm/skins/nano_gm_alt1/meta.json`; no se inventa un archivo ni se altera su cargador. La ausencia de ese meta local debe resolverse siguiendo el registro efectivo en el loader antes de cambiar el formato.

### VFX y transformación intencionales
`js/champions/ascension/render.js` implementa las alas, conductos tatuados y Forma del Juicio como capas de código. No se cuentan como PNG faltantes. El renderer actual dibuja el ala de luz a un lado y la de sombra al otro; falta una prueba direccional en runtime que certifique que el lado anatómico se conserva en las cuatro orientaciones.

## Producción de esta ejecución

Se generó un candidato nuevo con ImageGen para el cuerpo de la skin, sin alas. El archivo de salida fue inspeccionado localmente:

- Dimensiones: 1254×1254 RGBA.
- Píxeles con alfa distinto de 0 y 255: **565.956**.
- Gate de alfa binaria de ART_BIBLE §6: **FAIL**.
- Grilla de celdas uniforme verificable: **FAIL** (dimensiones no divisibles en una grilla 4×4 de celdas enteras iguales con padding y gutters identificables).
- Pivotes, continuidad, contaminación de bordes y reproducción en motor: no ejecutados porque falló el gate inicial.

Resultado: **RECHAZADO como fuente de producción**. No se cuenta como atlas integrado ni como cuadro nuevo. No se reemplazó ningún asset.

## Contabilidad

| Métrica | Antes | Después |
|---|---:|---:|
| Archivos de assets nuevos integrados | 0 | 0 |
| Archivos de assets reemplazados | 0 | 0 |
| Cuadros únicos nuevos integrados | 0 | 0 |
| Generados pendientes de validar | 0 | 0 |
| Candidato rechazado en esta ejecución | 0 | 1 |
| Clips base Nano GM pendientes | 0 | 0 |
| Slots direccionales propios pendientes de skin (ledger previo) | 7 | 7 |
| Clips idle/hit de una celda en skin (ledger previo) | 6 | 6 |
| Faltantes globales | desconocidos | desconocidos |

Los 112 cuadros/28 clips del cuerpo base son una integración histórica; no se vuelven a contar como nuevos en esta ejecución.

## Héroes y enemigos

- Cuerpo base de Nano GM: integrado históricamente; no equivale a auditoría integral cerrada.
- Héroes con auditoría integral cerrada: 0 según el resumen de inventario.
- Héroes pendientes de auditoría integral: 43 registrados.
- Enemigos con aprobación artística registrada: 0.
- Tipos de enemigo muestreados técnicamente: 104; siguen pendientes de revisión artística y de ramas no muestreadas.
- No se declara completo ningún héroe o enemigo por la sola existencia de un atlas o una muestra de runtime.

## Pruebas ejecutadas

- Lectura cruzada de Art Bible, brief, resumen, registros, manifiesto, metadata y renderer.
- Inspección de dimensiones y distribución alfa del candidato generado.
- No se ejecutaron scanner completo, roster visual test, prueba de pivotes/continuidad del candidato ni partida real, porque el candidato falló el gate de alfa/grilla.
- No se hizo commit de assets binarios ni cambio de cargadores.

## Próximo orden

1. Mantener Nano GM como entidad activa.
2. Resolver contrato cuerpo/alas y verificar las cuatro orientaciones en runtime.
3. Resolver metadata/registro de la skin y producir atlas válido para idle, walk, attack, cast, ultimate, hit y death con direcciones requeridas.
4. Correr Visual Gate, pruebas de carga y partida real.
5. Solo tras cerrar Nano GM, pasar a Ilkan y luego Renko.
