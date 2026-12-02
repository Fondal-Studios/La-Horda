# Receta reproducible — Saelis muerte corrección 05

1. Usar simultáneamente `assets/ui/codex/champions/saelis.png` como identidad obligatoria y `assets/sprites/champions/saelis/atlas.png` como escala, densidad, contorno y staging.
2. Producir exactamente cuatro poses horizontales: herida de pie, rodilla, colapso lateral y suelo.
3. Conservar cabello blanco, alas, halo, azul/blanco/oro, hombreras y báculo con cristal; el báculo acompaña la caída.
4. Exigir fondo transparente, contorno duro y alfa 0/255; sin texto, grilla, sangre, VFX ni objetos extra.
5. Intento de corrección: editar sólo la transparencia, preservando diseño, píxeles, poses y layout.
6. Medir RGBA sin transformar. Rechazar si el alfa no es binario o no hay cuatro celdas 112×112.
7. No aplicar umbral, filtro, reducción ni instalar hasta superar el gate.
