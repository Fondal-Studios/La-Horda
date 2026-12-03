# Intentos y pruebas — auditoría de entorno 03

## Nuevos

1. `readlink -f /usr/bin/chromium`: confirma el launcher del sistema.
2. Inspección del launcher: `LIBDIR=/usr/lib/chromium` y `exec $LIBDIR/$APPNAME`.
3. `/usr/bin/chromium --version`: FAIL reproducible, `/usr/lib/chromium/chromium: not found`, código 127.
4. Búsqueda dirigida en `/usr/lib/chromium`, `/usr/lib/chromium-browser`, `/opt/google/chrome` y `/opt/chrome`: ningún binario alternativo utilizable.
5. Refs remotos frescos: main `3d46c39c...`; rama Oriel `2ed804a3...`.
6. Workflows observados del head exacto: dos QA SUCCESS, un QA duplicado CANCELLED y Emoji lint SUCCESS.

## No repetido

No se repitieron build, alfa, bordes, forja, inventario ni pruebas de consumidores porque no hubo cambios de arte o runtime. Los resultados históricos permanecen en los checkpoints anteriores.

## Resultado

La captura aborta antes de cargar el renderer. Se mantienen 0 capturas nuevas y el componente continúa FIX/NO_INTEGRAR.
