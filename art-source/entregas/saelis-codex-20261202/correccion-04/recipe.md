# Receta reproducible — Saelis muerte corrección 04

1. Referencias exactas: `assets/ui/codex/champions/saelis.png` y `assets/sprites/champions/saelis/atlas.png`.
2. Generar cuatro poses horizontales: herida de pie, rodilla, colapso lateral y suelo; conservar cabello blanco, alas, halo, azul/blanco/oro y báculo.
3. Exigir fondo transparente, bordes pixel art duros, sin texto, partículas, sangre ni objetos extra.
4. Guardar el PNG exacto en fragmentos: `base64 -w0 death-strip-attempt05.png | split -b 350000 -d -a 2 - sources/death-strip-attempt05.png.b64.part`.
5. Reconstruir: `cat sources/death-strip-attempt05.png.b64.part* | base64 -d > death-strip-attempt05.png`.
6. Verificar SHA-256 `d51163f2ca089f079c53675a265ba5ac40a81ba76cb47f20adb898cfcecf1b81` y 1077706 bytes.
7. Medir RGBA sin alterar; rechazar si el alfa no es binario o no existen cuatro celdas 112×112.
8. No aplicar umbral/filtro ni instalar hasta superar el gate.
