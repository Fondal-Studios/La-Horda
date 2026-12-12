# Pruebas — producción de animación 02

- Descarga y cotejo de las fuentes 01: PASS; hashes exactos preservados.
- Inspección visual de Códice + dos turnarounds: PASS como identidad de fuente.
- Generación agrupada de dos hojas de 36 poses nominales: PASS.
- Dimensiones: ambas 836×1881; FAIL para atlas runtime.
- Transparencia real: presente; FAIL de alfa binario por píxeles parciales.
- Capturas de gameplay: no ejecutadas; no hay atlas candidato instalable.
- CI de este nuevo head: pendiente tras publicación remota.

No se aplicaron escalado, cuantización, filtro ni recorte para simular un atlas terminado.

