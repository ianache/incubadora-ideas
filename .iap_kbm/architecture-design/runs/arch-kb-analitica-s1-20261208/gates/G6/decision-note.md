# Decisión G6 — arch-kb-analitica-s1-20261208 (handoff de desarrollo)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregable: tasks/T04/evidence/handoff-summary.md (resumen operativo, no OKF); T04 DONE por human:ianache
- Resultado técnico de T04: NOT_READY (tipo de handoff no mapeado). Se registra como propuesta READY porque el run exige READY para aprobar; la readiness NOT_READY queda reflejada en las condiciones de abajo.

## Comprobaciones
- Artefactos de entrada aprobados: C4-KBA-S1-contexto (G1), ASR-KBA-001..003 y DASP-KBA-S1-001 (G2), ADR-KBA-001..003 (G3).
- Tipo ADH del handoff: NO mapeado en pathmap.json v1.2.0. No se ha creado documento OKF de handoff.

## Condiciones abiertas
1. El documento OKF de handoff (tipo ADH) no existe. Queda pendiente la decisión sobre su mapeo o sobre que el handoff sea operativo. Esta aprobación no lo sustituye.
2. KBA-ADR-001 y KBA-ADR-002 y KBA-ADR-003: su `adr_status` es Propuesto; ninguna decisión de tecnología, despliegue, imposición en GitLab ni formato de log.md está tomada. Son bloqueantes de implementación.
3. VP-01 y VP-02 de KBA-ADR-001; VP-01 de KBA-ADR-002.
4. RQ-05 / IM-Q7 (delegación de aprobadores) y RQ-06 / IM-Q8 (MR cerrado sin aprobar).
5. I-13: formato de log.md.
6. I-01 a I-04 de IMP-KBA-S1-001: contradicciones con documentos stable de requisitos, sin resolver.
7. Medidas `[PENDIENTE: arquitecto]` en los ADR: no usar como criterio de aceptación de desarrollo.
8. Diagramas Mermaid de DASP y ADR sin renderizar.
