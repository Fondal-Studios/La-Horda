# RECETA REPRODUCIBLE — Aurelia Vitral · candidato nativo 05

No se usó ImageGen, reescalado de fuente ni filtro de estilización.

1. `spec.json` ensambla nativamente a 112×112 con el Painter: cuerpo `sira_set`, cabeza `orsa`, `headLongHair: true` y rampa rubia explícita.
2. `build_native_candidate.py` agrega mediante dibujo determinista paneles de vitral con plomo oscuro, compás solar y tres prismas de color.
3. La receta produce 36 cuadros en grilla 4×9, atlas 448×1008, hoja de revisión y vista previa.
4. El script exige alfa binario y escribe `out/report.json` con hash del atlas.
5. `NATIVE_SCAN.json` registra, cuadro por cuadro, contenido, márgenes, contacto con borde, cambio RGBA e IoU contra el atlas legado.

Comando desde la raíz del repositorio:

```bash
python3 art-source/entregas/aurelia-skins-codex-20261203/candidato-nativo-vitral-05/build_native_candidate.py
```

La salida es fuente candidata. El script no escribe en rutas runtime ni modifica consumidores.
