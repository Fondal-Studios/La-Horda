# Receta reproducible — Saelis muerte corrección 02

1. Referencias: `assets/ui/codex/champions/saelis.png`, atlas vigente `assets/champions/saelis.png` y `produccion-01/sources/death-strip-attempt02.png`.
2. Edición built-in imagegen con transparencia real solicitada, cuatro poses horizontales, misma identidad del Códice, bordes pixel art duros, interiores opacos, sin partículas/fondo/sombras.
3. Medir RGBA sin alterar la fuente: tamaño, niveles de alfa, alfa 0/255/parcial, bounds y píxeles rojos dominantes.
4. Rechazar si el alfa no es binario, hay contaminación o no existen cuatro celdas normalizables 112×112.
5. No instalar ni correr gates de gameplay hasta superar el gate de fuente.

SHA-256 esperado de la fuente: `437af62d6fce5f772c11a9a5da99d4128175be5591bf62e99e75612215decaa9`.
