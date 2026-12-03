# Receta reproducible

1. Partir de los tres atlas exactos de main indicados en `sources/*-before.png`.
2. Ejecutar `python3 build_idle.py` con Pillow.
3. El script copia sin cambios las celdas 0–35 y crea 36–41 desde idle frontal/lateral/trasero.
4. La única transformación es desplazar ±1 píxel, en coordenadas enteras, los anillos de fractura separados del cuerpo. No hay reescalado, interpolación, filtros, cuantización ni umbral.
5. Ejecutar `python3 verify_idle.py` y `node --check js/champions/ascension/art.js`.
