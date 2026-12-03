# CHECKPOINT — Aurelia skins Códice · producción 01

Estado: **GENERADO / FIX_NOT_APPROVED / NO_INTEGRAR**.

Se auditó `main` fresco `3d46c39c20af62a2071e59f3eb265a1bd288718a`. El cuerpo base de Aurelia ya coincide visualmente con la plantilla exacta `assets/ui/codex/champions/aurelia.png`, está conectado por `js/champions/ascension/art.js` y conserva 42 cuadros (36 estados base + seis idles extendidos). No se produjo ni reemplazó el cuerpo.

El faltante real son las apariencias `aurelia_alt1` y `aurelia_alt2`: el inventario las marca como recolores con IoU de silueta 1,0. Se generaron dos fuentes de tres vistas, basadas en la plantilla exacta del Códice:

- **Vitral del Mediodía:** paneles de vitral emplomado, compás de plomo y prismas cian/magenta/ámbar.
- **Catedral Corrupta:** piedra ennegrecida, grietas rojas contenidas, compás y prismas de obsidiana.

Cada fuente mide 2172×724, incluye frente/lado/espalda y conserva identidad, trenzas, compás, tres prismas y proporción chibi. Son fuentes conceptuales con alfa parcial; **no son sprites nativos, atlas ni arte aprobado**. No se instalaron PNG en runtime, no se modificó consumidor, no se generaron capturas de gameplay y no se tocó balance, mecánicas, red, cuentas, cobros o infraestructura.

Próximo paso: revisión visual agrupada de ambas fuentes; corregir identidad/silueta si corresponde; después producir cuadros nativos por estado, forjar atlas de 112×112, validar frente/lado/espalda y recién entonces conectar en una PR limpia.
