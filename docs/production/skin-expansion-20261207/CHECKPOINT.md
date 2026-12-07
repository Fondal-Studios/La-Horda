# Checkpoint de producción — expansión de cinco skins existentes
Fecha de auditoría: 2026-12-07
Base auditada: `main` en `62664a02612dd494ee5b3f8fc7c705c4cdfd605a` (head observado al abrir este PR). La lectura de la entrega quality-five y sus contratos conserva los mismos hashes en esta base.
Rama de este checkpoint: `production/skin-expansion-audit-20261207`.

## Resultado de la conciliación

El lote prioritario de cinco campeones nuevos **no debe repetirse**:

- PR #87 está mergeado en `f7c554829d11640a1218f3af9122e4859f5544d0`.
- `docs/production/quality-five/README.md` confirma kits, talentos, maestría, Códice y una skin original por campeón para Solciju, Brakk, Veyra, Morveth y Aelith.
- PR #78 está cerrado y no mergeado; fue sustituido por #87. Sus kits son antecedente de taller, no una segunda tanda para integrar.
- `docs/production/quality-five/original-identities.json` existe en main. Declara que reconstruye el brief aprobado y **no** es el commit local 7068907. Conserva las cinco identidades y exclusiones de donantes pedidas.
- `docs/production/quality-five/originals/ART-REVIEW.md` registra revisión visual asistida y quince atlas originales (base, skin de concepto y apariencia de Set). Aclara que no es firma humana.

La entrega independiente de cinco skins para campeones que ya existían sigue siendo otra cuota. No contar las apariencias de Set de los cinco originales ni las skins incluidas en la misma entrega que crea un campeón.

## Skins adicionales confirmadas en main

| Skin | Campeón preexistente | Evidencia | Cuenta |
|---|---|---|---:|
| Calderera de las Profundidades | Brasa | PR #148 mergeado como `fa2b5befa9eb57847f4e13dfd6cce7d35b457d35`; atlas 448×1008, 36 poses, Style/Roster/Skin audit y pruebas cosméticas/relay documentadas | 1 |
| Escarcha | Libertador | PR #306 mergeado como `339989b08c839bc5660fe3b37c00587fc60a691d`; 36 poses nativas, 35 estados, Style Gate y skin audit PASS | 1 |
| Ancestral | Libertador | Mismo PR #306 y misma evidencia de integración | 1 |

**Saldo verificable: 3 de 5 skins adicionales. Faltan 2.** No se cuenta Ynara/Guardia Celeste (#39), porque la skin se entregó junto con el campeón nuevo. Tampoco se cuentan los cosméticos de los tres campeones de #90, las apariencias de Set ni rediseños de apariencias ya existentes.

## Talleres y ramas preservados

PRs abiertos observados en main: #309 (enemigos/jefes), #312 (muerte de Saelis), #313 (idle de Oriel) y #314 (fuentes de skins de Aurelia). Ninguno completa la cuota pendiente de skins de campeones existentes; no se modifica ninguno.

- `art/libertador-skins-codex-20261111` corresponde al trabajo que ya fue integrado limpiamente por #306; no reabrir ni duplicar.
- `art/aurelia-skins-codex-20261203` sigue siendo el taller de #314: sus fuentes están marcadas FIX_NOT_APPROVED/NO_INTEGRAR y no son atlas runtime.
- `codex/skins-diseno-propio` está divergida (1 commit adelante y 1825 detrás de main) y contiene un paquete histórico grande de skins; no integrarlo como rama completa.
- `chatgpt/ocho-skins-completas` está 1848 commits detrás de main, sin commits propios adelante; no usarlo como fuente de producción actual.
- `chatgpt/brasa-abyssal-skin-20261019` ya está contenido en main vía #148.

## Reglas y gates aplicables

Leídos en main: `AGENTS.md`, `docs/ART_BIBLE.md`, `docs/production/PRODUCTION_BIBLES.md`, `docs/production/quality-five/README.md`, `docs/bible/ABILITY_GATE.md`, `tools/factory/README.md`, `tools/factory/contracts.js`, `tools/balance/entry-gate.js`, `tools/bible/ability-gate.js`, `tools/quality/test-talent-gate.js` y `tools/art/complete_skins/check.js`.

Para cada skin candidata: preservar estadísticas/progreso y skin base; producir atlas original con cuatro direcciones y estados reales; importar mediante `tools/factory/import-authored-sheet.py`; comprobar estilo estricto, roster, frames/consumidor, cosméticos y que la selección no altera combate. Ejecutar las pruebas existentes y el contrato de fábrica. La CLI define gates de referencia, talentos, habilidades estrictas, recursos, pasivas, balance, visuales, estilo, audio, multiplayer y performance. `STRUCTURAL_PASS`, métricas numéricas o una preview no autorizan integración por sí solos. Si una skin no altera kits, Balance/Ability/Talent deben conservarse como regresión, no modificarse para forzar un resultado.

La última actualización de main al momento de abrir este checkpoint es una auditoría separada de NanoGM (`docs/art-production/manifest.json`, commit `62664a0`); no aporta skins a esta cuota ni modifica los cinco campeones originales.

## Discrepancia que requiere reconciliación

`docs/production/quality-five/README.md` describe la entrega #87 como integrada y los cinco campeones como STANDARD/RELEASED; el PR #87 registra una publicación Pages verificada el 12/10/2026. Sin embargo, `docs/production/quality-five/manifest.json` en main aún dice `DRAFT_NOT_PLAYABLE` y marca los diez candidatos base/skin como `installed:false`. No usar ese manifiesto como prueba de release ni editarlo para ocultar la contradicción: cotejarlo con los registros runtime, atlas, catálogo y manifiesto de publicación en el checkout ejecutable antes de cualquier nueva promoción. El despliegue público actual no fue comprobado en esta auditoría.

## Bloqueo de ejecución de este ciclo

Esta ejecución pudo auditar GitHub y persistir este checkpoint, pero no dispone de un checkout local ejecutable del repositorio ni de un runtime de navegador/Playwright conectado a los archivos del proyecto. El conector permite leer y escribir contenido en GitHub, no ejecutar `tools/factory`, el Pintor, Balance/Ability/Talent Gates ni las pruebas de renderer/relay sobre un árbol local. Por eso **no se fabricaron PNG/atlas, no se alteró código de juego, no se declararon pruebas PASS y no se abrió una PR de assets incompletos**.

## Próximo paso obligatorio

1. Abrir el checkout actualizado desde este SHA y ejecutar inventario real de `SET_SKINS`, `CHAMPION_TAXONOMY`, `CHAMP_PACK`, atlas/consumidores y `tools/art/complete_skins/check.js`; adjudicar si hay otras skins autorales ya integradas que cumplan exactamente la cuota, sin contar recolores ni skins de campeones nuevos.
2. Elegir dos campeones existentes con hueco real y sin taller concurrente; definir dos identidades cosméticas aprobables antes de dibujar.
3. Crear una rama de producción por skin o lote pequeño. Generar fuentes nativas, importar y validar; guardar hashes, previews, receta y pruebas por commit.
4. Integrar únicamente cuando Style/Visual/Roster/Skin Audit, pruebas cosméticas, regresión, compatibilidad multiplayer aplicable y CI del SHA exacto estén verdes. No cambiar estadísticas ni datos de progreso.
5. Actualizar este checkpoint con el resultado exacto y mantener cualquier fuente FIX/NO_INTEGRAR fuera de main.

No se modificaron cuentas, permisos, billeteras, precios, pagos, infraestructura ni despliegues.
