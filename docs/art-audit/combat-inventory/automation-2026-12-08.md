# Auditoría y entrega de producción — 2026-12-08

**Base verificada:** `main` en `62664a02612dd494ee5b3f8fc7c705c4cdfd605a`  
**Entidad activa:** Nano GM.  
**Resultado de esta ejecución:** auditoría incremental; no se integró arte nuevo.

## Hallazgos verificables

### Reconciliación del roster

- `assets/ui/codex/champions/`: 43 retratos PNG y sus 43 versiones WebP.
- `assets/sprites/champions/`: 46 carpetas.
- Carpetas sin retrato PNG homónimo en el códice: `ilsa`, `kora`, `vorn`.
- El registro histórico de inventario declara 43 héroes, 113 skins y 104 tipos de enemigos, pero `scopeComplete=false`. Las tres carpetas adicionales no se clasifican automáticamente como héroes faltantes: podrían ser prototipos, alias o contenido legado; requieren reconciliación con registros y uso alcanzable.

### Nano GM — cuerpo base

- Canon visual consultado: `assets/ui/codex/champions/nano_gm.png`.
- Atlas activo: `assets/sprites/champions/nano_gm/codex-v2/atlas.png`; metadatos: 192×128 por celda, 8 columnas, 112 cuadros y 28 clips en cuatro direcciones.
- El atlas visible contiene las dos alas dentro de cada cuadro y declara `embeddedWings=true`.
- `js/champions/ascension/render.js` omite las alas procedurales cuando el pack declara alas embebidas. Por tanto, el juego evita dibujarlas dos veces, pero el contrato de arte difiere de `docs/founders/ART_BRIEFS.md`, que exige cuerpo sin alas y alas como VFX independiente.
- No se cambia el flag a ciegas: hacerlo sin retirar las alas del atlas produciría alas duplicadas.

### Nano GM — Regente del Eclipse Dorado

- Atlas actual: `assets/sprites/champions/nano_gm/skins/nano_gm_alt1/atlas.png`; 36 celdas físicas en una grilla 4×9.
- El registro inline de `js/champions/ascension/art.js` expone 21 clips para tres direcciones; izquierda se espeja.
- Seis clips de idle/hit reutilizan una sola celda por dirección. Es una limitación de animación, no seis archivos ausentes.
- La carpeta no contiene `meta.json`; los metadatos se declaran inline en el cargador. No es por sí mismo un fallo de carga.
- El atlas alternativo también incorpora alas en el cuerpo. La apariencia necesita rediseño estructural (corona baja, hombreras y aro de eclipse) y revisión de la separación cuerpo/VFX, no un recolor adicional.

### VFX y transformaciones

- Las alas asimétricas, conductos tatuados, Forma del Juicio y el perfil de skin tienen implementación procedural documentada en `js/champions/ascension/render.js`.
- La forma de definitiva de Nano también se registra en `js/champions/ult-forms/bind.js` y `kit.js`.
- Estos elementos se clasifican como **procedurales intencionales** mientras su registro y uso se mantengan; no se cuentan como PNG faltantes por defecto.

## Generación evaluada en esta ejecución

Se generó una hoja candidata para explorar la skin. **Fue rechazada antes de integración**:

- 1024×1536 px; no respeta celdas de 112×112.
- 644.481 píxeles con alfa parcial; el estándar exige alfa binario 0/255.
- Las cuatro poses por dirección no muestran un ciclo de animación suficientemente distinto.
- El fondo conserva contaminación oscura/gradientes.

No se cuenta como asset nuevo, sprite integrado ni fuente aprobada. Se descarta para producción y no reemplaza el atlas actual.

## Contabilidad

| Métrica | Antes | Después |
|---|---:|---:|
| Archivos de assets nuevos integrados | 0 | 0 |
| Archivos de assets reemplazados | 0 | 0 |
| Cuadros únicos nuevos integrados | 0 | 0 |
| Candidatos generados pendientes de validar | 0 | 0 (1 rechazado) |
| Clips base pendientes de Nano GM | 0 | 0 |
| Clips alternativos de izquierda sin autoría propia | 7 | 7 |
| Clips idle/hit alternativos de una sola celda | 6 | 6 |

**Faltantes globales:** desconocidos. No se publica total mientras el inventario semántico no esté completo.

## Estado del inventario

La captura previa registra 43 héroes, 113 skins, 104 tipos de enemigos y 154 paquetes de atlas comprobados. No equivale a aprobación artística. Siguen pendientes la clasificación y el uso alcanzable de invocaciones, transformaciones, VFX, proyectiles, props, UI, combinaciones universales, ramas dinámicas y variantes de modo/multijugador.

## Próximas acciones

1. Mantener el atlas base vigente; no duplicar las alas mediante un cambio aislado de metadatos.
2. Rediseñar Regente del Eclipse Dorado como cuerpo completo sin alas embebidas, usando el retrato de códice como referencia y conservando las alas asimétricas como VFX.
3. Producir los ciclos de idle/hit y las direcciones faltantes de la skin; completar el set antes de sustituir el atlas activo.
4. Ejecutar `tools/art/scan_sprites.py`, el Roster Visual Test y el runtime gate; validar en partida local y despliegue público antes de declarar integración.
5. No pasar a Ilkan hasta cerrar la auditoría integral de Nano GM. Luego Ilkan y Renko; después el resto de héroes y finalmente enemigos/jefes.

**Pruebas de esta ejecución:** lectura de árbol de GitHub, metadatos del atlas, cargador inline, ART_BIBLE, ART_BRIEFS, registro de producción y revisión de la hoja candidata. No se ejecutaron tests de motor, dispositivo ni multiplayer.

### Segunda generación evaluada

Se produjo una segunda hoja de exploración (1536×1024). También fue **REJECT**: contiene rótulos y texto dentro del atlas, paneles/fondos, distribución irregular de filas y 1.015.480 píxeles con alfa parcial. No cumple una grilla de celdas uniforme ni alfa 0/255. No se integra ni se contabiliza como sprites nuevos. Total de candidatos generados en esta ejecución: 2; aceptados: 0; rechazados: 2.
