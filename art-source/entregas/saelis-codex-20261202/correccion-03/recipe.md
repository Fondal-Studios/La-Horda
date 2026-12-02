# Receta reproducible — Saelis muerte corrección 03

1. Referencias exactas: `assets/ui/codex/champions/saelis.png` para identidad y `assets/sprites/champions/saelis/atlas.png` para escala.
2. Generar una fuente transparente con cuatro poses horizontales: herida de pie, rodilla, colapso lateral y suelo.
3. Exigir cabello blanco, alas, halo, paleta azul/blanco/oro y báculo con cristal en todas las fases; sin fondo, texto, partículas, sangre ni objetos extra.
4. Solicitar pixel art nativo de bordes duros y fondos realmente transparentes, sin antialias, blur ni degradados.
5. Medir RGBA sin alterar la fuente: tamaño, niveles de alfa, alfa 0/255/parcial, bounds y contaminación cromática.
6. Rechazar si el alfa no es binario o no existen cuatro celdas normalizables 112×112.
7. No aplicar umbral/filtro ni instalar hasta superar el gate.

SHA-256 esperado de la fuente: `b925108b07ef648ed6de4aa1d6763007142afff149587da3f50e091ce3361693`.
