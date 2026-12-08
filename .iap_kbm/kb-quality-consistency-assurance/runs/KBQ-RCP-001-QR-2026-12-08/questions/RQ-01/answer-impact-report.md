---
type: QAR
id: "KBQ-IMP-RQ-01"
title: "Informe de impacto — respuesta RQ-01 (umbrales de E1 a E4)"
description: "Evaluación de impacto de la respuesta C-1 elegida por el humano: mantener los umbrales de E1 a E4 y confirmarlos como criterio de paso. Sin aplicación de cambios."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [kb-quality, impacto, experimentos]
product: "KBA"
pack: kb-quality-consistency-assurance
skill: kb-question-resolver
generated:
  by: "kb-question-resolver/0.7.0"
  at: "2026-12-08T23:30:00-05:00"
sources:
  - id: "RCP-001"
    resource: "requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md"
    title: "Requirements Context Pack S1 (stable)"
  - id: "EXP"
    resource: "design/ideation/kb-analitica-okf-20261206/experiment-plan.md"
    title: "Plan de experimentos E0–E4"
  - id: "RH"
    resource: "design/ideation/kb-analitica-okf-20261206/requirements-handoff.md"
    title: "Handoff a requirements engineering (stable)"
  - id: "US-008"
    resource: "requirements/context-packs/user-stories/RCP-001-US-008.md"
    title: "User Story US-008 (draft)"
related: ["KBQ-RCP-001-QR-2026-12-08", "Q-0001"]
---

# Informe de impacto — RQ-01

## Resumen
La respuesta elegida (C-1) mantiene los umbrales de E1 a E4 y los confirma como criterio de paso. Choca con dos pasajes de la KB que dicen que los umbrales no están confirmados. Veredicto global: **NOT_READY**. El conflicto lo cubre la decisión humana, pero no se aplica hasta la aprobación HIL 2 de la reescritura exacta.

## Decisión HIL recibida
- Candidata: C-1. Decisor: human:ianache (declaración en la sesión). Aprobación HIL 2: pendiente.

## Documentos afectados

| Ruta | Clasificación | Regla | Estado del hallazgo | Cambio propuesto | Evidencia |
|---|---|---|---|---|---|
| design/ideation/kb-analitica-okf-20261206/experiment-plan.md | CONFLICTO | IMP-CONT-001 | confirmed | Línea 32: sustituir "propuestas de diseño y deben confirmarse antes de ejecutar" por "confirmadas por human:ianache el 2026-12-08" | E-001 (línea 32) |
| requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md | CONFLICTO | IMP-CONT-001 + IMP-STAT-001 (stable) | confirmed | G-06: "Son propuestas de diseño, sin confirmar" contradice la respuesta; RQ-01 pasa a cerrada. Subir versión a 0.1.1 | E-002 (G-06) |
| design/ideation/kb-analitica-okf-20261206/requirements-handoff.md | REVISAR_HUMANO | IMP-STAT-001 (stable) | confirmed | Quitar "Confirmar umbrales y tamaños de muestra de E1–E4" de preguntas abiertas | E-003 (línea 72) |
| requirements/context-packs/user-stories/RCP-001-US-008.md | ACTUALIZAR | Propagación (IMP-PROP-001) | confirmed | En "Preparación": quitar "umbrales de E4 sin confirmar (RQ-01)" | E-004 (línea de DoR) |
| design/ideation/kb-analitica-okf-20261206/handoff.yaml | REVISAR_HUMANO | IMP-PROP-001 | suspected | open_questions de handoff.yaml repite "Confirmar umbrales" | E-005 (línea 39) |

## Contradicciones
- Confirmadas: experiment-plan.md línea 32 y RCP-001 G-06 frente a la respuesta C-1.

## Duplicados
- Ninguno.

## Riesgos
- Confirmar umbrales de 80 %, 4 de 5 y 100 % sin justificación en la KB. El tamaño de muestra es pequeño y el resultado será orientativo (requirements-handoff.md, línea 56).
- Cambiar RCP-001 (stable) exige reaprobar G1 o aceptar el riesgo explícitamente.

## Recomendación
Aprobar en HIL 2 la reescritura exacta de experiment-plan.md línea 32 y de RCP-001 G-06 antes de aplicar. Actualizar US-008 y las preguntas del handoff. Subir RCP-001 a 0.1.1 y registrar en log.md.
