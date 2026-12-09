# Decisión G5 — kb-analitica-okf-re-20261208 (análisis de impacto)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregable: requirements/impact-analysis/IMP-KBA-S1-001-analisis-impacto.md (T04)
- Resultado técnico de T04: CONDITIONAL. Se registra como propuesta READY porque el run exige READY para aprobar; la readiness CONDITIONAL queda reflejada en las condiciones de abajo.

## Comprobaciones
- validate_okf.py sobre IMP-KBA-S1-001: OK (sin aprobación humana).
- validate_pathmap.py --type IMP: valid true.
- 14 impactos: 9 confirmados, 5 hipotéticos, 0 inferidos.

## Condiciones abiertas
1. I-01, I-02 y I-04: RCP-001 (stable, G-06 y RQ-01/RQ-03), requirements-handoff.md (stable, líneas 72 y 74) y experiment-plan.md (línea 32) contradicen las decisiones ya tomadas. Corregirlos reabre G1 y G3; pendiente de decisión humana.
2. I-03: handoff.yaml de ideación repite la pregunta de umbrales y declara vacíos los resultados de E3 y E4 (contradicción C-01).
3. I-06 a I-09: dependen de RQ-05 / IM-Q7 (delegación de la aprobación) y de RQ-06 / IM-Q8 (MR cerrado sin aprobar). Si se decide delegar, cambian BSN-001, IMD-001 y BCP-001.
4. I-13: la KB de requisitos no tiene log.md y el formato de la entrada no está definido. Bloquea US-007.
5. I-14: S2 queda fuera de alcance; cualquier decisión sobre S2 reabre este análisis.
6. Las condiciones de G3 y G4 siguen vigentes.
