# TEST_ATTEMPTS — corrección Vitral 04

- Recuperación de ocho intentos individuales previos desde almacenamiento persistente: **NO DISPONIBLES**; no se declararon recuperados.
- Nueva hoja agrupada 4×2 con transparencia: **PASS**.
- Separación geométrica uniforme directa: **FAIL**, por residuos desconectados y encuadre no uniforme; se conserva en `cells/` y `SCAN.json` como evidencia.
- Extracción por componentes conectados, sin reescalado ni filtro: **PASS**.
- Confinamiento ≥12 %: **PASS 8/8**; mínimo 13,32 %.
- Bordes tocados: **0/8**.
- Identidad Códice y continuidad visual agrupada: **PASS_SOURCE_CANDIDATE**.
- Alfa binario: **FAIL/PENDIENTE**.
- Atlas 112×112, consumidor, renderer, escritorio/móvil, multiplayer y capturas: **NO EJECUTADOS** porque todavía no existe candidato runtime.

Las pruebas técnicas históricas del head anterior no se atribuyen al nuevo head hasta que CI termine sobre el SHA exacto.
