# Auditoría de producción de arte — 2026-12-09

**Base de lectura:** rama predeterminada de GitHub consultada el 2026-12-09.  
**Entidad activa:** Nano GM.  
**Resultado:** auditoría documental y de contrato visual; no se integró arte binario ni se modificó código de juego.

## Corrección de fuente y estado

La Art Bible vigente está en `docs/ART_BIBLE.md`, no en la raíz. El Visual Gate exige modern dark-fantasy pixel art, alfa 0/255, consistencia de escala y capas VFX independientes del cuerpo. Los assets que no pasan el gate no se integran.

La auditoría previa dejó dos hojas de exploración rechazadas. No se recuperaron como fuentes válidas ni se contaron como assets.

## Inventario verificable

Se leyó `docs/art-audit/combat-inventory/summary.json`:

- Archivos multimedia rastreados: **3.254**.
- Héroes registrados: **43**.
- Skins registradas: **113**.
- Tipos de enemigos: **104** (32 normales, 21 subélites, 23 élites, 14 jefes y 14 subjefes; las categorías de rango pueden superponerse según el registro).
- Apariencias de héroe probadas: **141**.
- Tipos de enemigo probados: **104**.
- Paquetes de atlas revisados: **154**.
- Fallos de muestreo de héroes: **0**; muestras de héroe vacías: **0**.
- Estados de enemigo vacíos/con error: **0**.
- 13 representaciones de arena de enemigo están identificadas como dibujo intencional de arena.

El propio resumen marca `scopeComplete=false`. Por tanto, **no se publica un total de faltantes globales**. Siguen abiertos: expresiones dinámicas/rutas generadas; clasificación semántica de invocaciones, transformaciones, props y proyectiles; revisión artística cuadro por cuadro; ramas de modo, arena y multijugador no muestreadas; 15 manifestaciones cosméticas universales combinadas con el roster.

## Nano GM — hallazgos actuales

### Cuerpo base

El cargador `js/champions/ascension/art.js` registra `codex-v2/atlas.png` con 192×128 por celda, 8 columnas, 112 cuadros y 28 clips (7 estados × 4 direcciones). El manifiesto histórico cuenta 3 archivos integrados (PNG, WebP y metadatos), 112 cuadros únicos y 28 clips. Es un antecedente ya integrado; **no es una entrega nueva de hoy**.

### Contradicción de alas que debe resolverse por contrato, no por flag aislado

- `docs/ART_BIBLE.md` y `docs/founders/ART_BRIEFS.md` dicen que las alas son VFX independientes y no pertenecen al atlas del cuerpo.
- El atlas actual de Nano contiene las alas y el cargador declara `embeddedWings=true`; el renderer suprime las alas procedurales cuando detecta esa bandera.
- El manifiesto de personaje `docs/production/ascension/nano_gm.json` describe alas asimétricas en la silueta y la definitiva como alas desplegadas.

**Decisión técnica segura:** no cambiar `embeddedWings` por sí solo. Para cumplir la Art Bible, se requiere primero un atlas corporal sin alas y verificar que las capas procedurales mantengan ala anatómica derecha violeta y ala anatómica izquierda dorada en las cuatro direcciones, sin duplicación ni inversión. Hasta entonces, conservar el comportamiento activo.

### Skin Regente del Eclipse Dorado

El cargador registra 36 celdas físicas y 21 clips en tres direcciones; izquierda usa espejo. Seis clips idle/hit usan una sola celda. La skin no tiene un `meta.json` separado porque su registro es inline en `js/champions/ascension/art.js`; esto no es, por sí solo, un fallo de carga.

El brief requiere corona baja mate, hombreras y aro de eclipse, y ribetes dorados en tatuajes. No corresponde contar el halo/alas/VFX procedurales como PNG faltantes. La revisión artística completa de la skin permanece pendiente.

## Contabilidad de esta ejecución

| Métrica | Antes | Después |
|---|---:|---:|
| Assets nuevos integrados | 0 | **0** |
| Assets reemplazados | 0 | **0** |
| Cuadros únicos nuevos integrados | 0 | **0** |
| Candidatos generados pendientes de validar | 0 | **0** |
| Candidatos rechazados históricos, no integrados | 2 | **2** |
| Clips base Nano GM pendientes según el gate histórico | 0 | **0** |
| Clips alternativos sin dirección izquierda propia | 7 | **7** |
| Clips idle/hit alternativos de una sola celda | 6 | **6** |

No se ejecutaron gates de motor, dispositivos, multijugador ni despliegue en esta ejecución. No se afirma que la última versión esté publicada.

## Héroes y enemigos

El ledger histórico marca Nano GM como base aprobada y mantiene 42 héroes pendientes de aprobación base; el array `fullyAuditedHeroes` sigue vacío. Por lo tanto, **0 héroes tienen auditoría integral cerrada**. Los 104 tipos de enemigos fueron muestreados técnicamente en estados de movimiento/ataque/daño/muerte, pero su aprobación artística individual no está cerrada: 0 enemigos completos para el gate artístico.

## Próxima secuencia

1. Mantener el runtime actual de Nano GM; no cambiar el flag de alas aisladamente.
2. Resolver y documentar el contrato cuerpo/VFX con pruebas de orientación anatómica.
3. Completar el rediseño y los ciclos propios de Regente del Eclipse Dorado, sin espejar una asimetría anatómica.
4. Ejecutar scanner, roster visual, runtime y partida local; luego verificar la publicación estática de GitHub Pages y prueba real.
5. Solo después cerrar Nano GM y avanzar a Ilkan y Renko. Luego el resto de héroes, invocaciones y finalmente enemigos/jefes.

## Bloqueos de integración/publicación

La conexión GitHub disponible permite leer y escribir archivos de texto, pero no subir los PNG/WebP binarios de una hoja nueva. La cuenta del hosting anterior (ya retirado) devolvía dos workspaces y exige selección explícita; no se eligió ninguno ni se inició un deploy. El proyecto documenta que el juego web se publica en GitHub Pages; el relay multijugador es el servidor de Fondal (Fly.io), no el frontend estático.

**Estado:** inventario parcial guardado; Nano GM sigue activo; no hay entrega visual nueva.