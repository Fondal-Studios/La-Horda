# Revisión — Saelis muerte Códice, producción 01

Referencia exacta: `assets/ui/codex/champions/saelis.png`. Atlas vigente comparado: `assets/sprites/champions/saelis/atlas.png`, celdas 32–35.

## Resultado

Estado: **EN_CORRECCION / FIX_NOT_APPROVED / NO_INTEGRAR**.

- La muerte vigente pierde la silueta alada y termina como partículas dispersas.
- Attempt01 conserva cuatro poses, halo, alas y báculo, pero introduce contaminación roja/amarilla/blanca y alfa parcial por todo el lienzo.
- Attempt02 corrige fondo, separación y lectura de la caída. Mantiene la identidad del Códice y un cuerpo final legible.
- Attempt02 todavía tiene 256 niveles de alfa, 66 píxeles opacos y 216.866 píxeles parciales; no cumple alfa binario ni puede instalarse.
- No se aplica umbral ni filtro para simular aprobación.
- Cero cambios en atlas, WebP, runtime, consumidor, skins, balance o mecánicas.

Próxima acción: edición de fuente que entregue alfa binario real y cuatro celdas 112×112 con escala/pivote verificados; después composición gameplay antes/después, seis arenas, apariencias y escritorio/móvil.
