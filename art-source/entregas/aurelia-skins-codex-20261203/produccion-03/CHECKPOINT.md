# Aurelia skins — recuperación y celdas fuente 03

- Estado: **EN_CORRECCION / FIX_NOT_APPROVED / NO_INTEGRAR**.
- Main auditado: `3d46c39c20af62a2071e59f3eb265a1bd288718a`.
- Referencia exacta: `assets/ui/codex/champions/aurelia.png`, SHA-256 `fa0a30c45862c4ed37225731e87d13324a99f597b30dbb7186ce9f452a97ebc4`.
- Se detectó que los dos PNG monolíticos de producción 02 quedaron truncados en GitHub; se rechazan y se retiran.
- Se regeneraron ambas hojas desde los turnarounds exactos y se separaron sin reescalar ni filtrar en 72 celdas fuente: 36 por skin.
- `extract_source_cells.py` reconstruye cada hoja RGBA exacta a partir de sus celdas.
- Mapeo real: índices 0–35 del consumidor, caminar/ataque en tres orientaciones, cast, ultimate y muerte.
- Runtime: 0 atlas instalados, 0 consumidor modificado, 0 capturas de gameplay.

Próximo gate: corregir desborde de efectos de Vitral y alfa parcial, autorar celdas nativas 112×112, forjar atlas y validar gameplay.

