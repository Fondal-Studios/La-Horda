# Intentos y pruebas — post-correction-02

## Nuevos

1. Sintaxis de `tools/art/aelith-recovery/runtime.js`: PASS.
2. Sintaxis de `tools/art/aelith-recovery/test.js`: PASS.
3. Compilación de `tools/art/painter/test_forge.py`: PASS.
4. Parseo JSON de `manifest.v1.json` y tres specs Oriel: PASS.
5. Cotejo Git blob de los ocho archivos publicados: PASS, 8/8.

## Bloqueados o pendientes

- `python3 tools/art/painter/test_forge.py`: no ejecutado; `ModuleNotFoundError: cv2` antes de las aserciones.
- Captura de gameplay: no repetida; los dos fallos históricos por Chromium ausente siguen vigentes.
- GitHub Actions del head `1ad0a35b...`: cero runs devueltos en consultas `pull_request` y `push`; no se declara CI aprobado.

## Histórico preservado

Los resultados y fallos anteriores permanecen en `produccion-idle-01/TEST_ATTEMPTS.md`. No se reescriben ni se dan por superados salvo las cuatro causas corregidas explícitamente en el PR.
