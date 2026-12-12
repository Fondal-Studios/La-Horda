# Oriel — checkpoint post-correction-02

- Estado: **EN_CORRECCION / FIX_NOT_APPROVED / NO_INTEGRAR**
- PR: https://github.com/Fondal-Studios/La-Horda/pull/313
- Base auditada: `3d46c39c20af62a2071e59f3eb265a1bd288718a`
- Head de corrección funcional: `1ad0a35b93398cf46b646f94a057710c3639e1fe`
- Referencia exacta: `assets/ui/codex/champions/oriel.png`

## Corrección preservada

Se reconciliaron los gates de evidencia, recuperación Aelith, forja extendida y VisualPackage para los tres atlas Oriel 448×1232. El contrato de forja exige prefijo RGBA exacto de las nueve filas históricas y hash completo de las once filas instaladas. No se modificaron balance, mecánicas ni infraestructura.

## Verificación nueva

- `node --check`: PASS en `runtime.js` y `test.js` de recuperación Aelith.
- `python3 -m py_compile`: PASS en `test_forge.py`.
- JSON parse: PASS en tres specs Oriel y manifiesto VisualPackage.
- Los ocho archivos cotejan exactamente sus Git blob SHA remotos.
- La prueba integral de forja no arrancó localmente: falta el módulo `cv2`.
- GitHub Actions: ningún workflow registrado todavía para `1ad0a35b...` después de consultas repetidas; no equivale a PASS ni a FAIL.

## Bloqueos

Siguen faltando capturas reales antes/después del renderer, escritorio/móvil, arenas y apariencias. El entorno tampoco dispone de Chromium válido. El PR permanece borrador/FIX y no se integra.

## Siguiente acción

Esperar/consultar los workflows del head final de cierre; si aparecen fallos vinculados, corregirlos por causa. Obtener capturas reales antes de cualquier aprobación visual o merge.
