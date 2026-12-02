# Receta reproducible

Herramienta: image_gen integrado, edición con fondo transparente.

Referencias, en orden:
1. `assets/ui/codex/champions/saelis.png` — identidad obligatoria.
2. `assets/sprites/champions/saelis/atlas.png` — escala, píxel, paleta y equipo.
3. Para attempt02, `sources/death-strip-attempt01.png` como objetivo de corrección.

## Attempt01

Generar una tira horizontal de cuatro poses cronológicas de muerte no gráfica: pérdida de equilibrio, rodilla, caída lateral y cuerpo final legible. Mantener pelo blanco, traje azul/blanco/oro, dos alas, halo y báculo; cuatro celdas iguales, fondo transparente, píxel duro, sin VFX.

## Attempt02

Editar attempt01 preservando poses e identidad; eliminar contaminación, humo, suelo y brillo; fondo transparente real; alfa binario; celdas iguales sin solapamiento; misma escala y línea de suelo.

Attempt01 se conserva sin cambios en cuatro partes Base64. Reconstrucción: `cat sources/death-strip-attempt01.png.b64.part* | base64 -d > death-strip-attempt01.png`; verificar SHA-256 `8bcbc30a75eb2262c54298c5fdb02a13dd66d766a7f0250ecfe4423509f25956`.
