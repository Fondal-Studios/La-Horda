# TEST ATTEMPTS — Aurelia Vitral · candidato nativo 05

## 01 — cabello corto castaño, rechazado

- SHA-256: `1aa02ea59e1118aa75faa69d1f15c4f399191a437c4cfc50fdaed9803c1d76fa`.
- Resultado técnico: 36 cuadros, alfa binario.
- Resultado artístico: rechazado; no conserva la trenza rubia de la plantilla exacta.
- Evidencia preservada en `attempts/01-short-brown/`.

## 02 — trenza rubia, candidato vigente

- SHA-256: `3624a92dc9e6ff18fe4841caab84f77a77b6b9adcc06cb11275ee3160b3b9263`.
- `python3 -m py_compile build_native_candidate.py`: PASS.
- `python3 tools/art/painter/style_gate.py out/atlas.png`: PASS.
- `python3 tools/art/painter/test_pose_heads.py`: PASS, 6/6.
- `python3 tools/art/painter/test_style_gate.py`: PASS.
- Escaneo propio: 36/36 no vacíos, 0 alfa parcial, 0 bordes tocados, IoU medio 0,8843.
- Inspección visual: la comparación de ocho poses recupera cabello rubio largo, rostro y silueta de Aurelia.

No se ejecutaron pruebas de runtime, escritorio, móvil ni multijugador porque el candidato no está instalado.
