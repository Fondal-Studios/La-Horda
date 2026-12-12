# Pruebas — recuperación 03

- Descarga de los dos PNG de producción 02: FAIL, `PIL` informa `broken data stream`.
- Regeneración desde Códice y turnarounds exactos: PASS, dos hojas nuevas.
- Separación lossless: PASS, 72/72 celdas.
- Reconstrucción desde celdas: PASS RGBA exacta para ambas hojas.
- Mapeo de índices 0–35: PASS según el consumidor Aurelia vigente.
- Vitral, confinamiento de efectos por celda: FAIL en filas de cast/ultimate.
- Alfa binario: FAIL; ambas hojas contienen alfa parcial.
- Atlas runtime/capturas/CI exact-head: pendientes; no se declara integración.

