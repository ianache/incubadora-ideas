---
type: BCAP
id: "BCAP-002"
title: "Capacidad de negocio — Planificación y registro de trabajo en GitLab"
description: "Planificar sprints y registrar tareas, historias, defectos y horas en los repositorios GitLab de cada producto."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [business, bcap, gitlab]
product: "KBA"
pack: business-knowledge
skill: biz-stakeholder-capability-mapper
generated:
  by: "biz-stakeholder-capability-mapper/1.0.0"
  at: "2026-12-08T18:00:00-05:00"
sources:
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff (convención GitLab declarada por el patrocinador)"
  - id: "IDE-PF"
    resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    title: "Encuadre del problema (As-Is: clasificación de issues y registro de horas)"
related:
  - "business/objectives/BO-001-trazabilidad-objetivo-kpi.md"
  - "business/stakeholders/STK-005-equipos-producto.md"
---

# Capacidad de negocio — Planificación y registro de trabajo en GitLab

## Descripción
Planificar el trabajo en sprints y registrar su avance y su esfuerzo en GitLab, un repositorio por producto ([IDE-HY]).

## Estado AS-IS
Según la convención declarada por el patrocinador ([IDE-HY], [IDE-PF]):
1. Los issues se clasifican por label: `Task` (tarea planificada para Sprint Planning), `User Story` (historia dentro de un sprint), `Bug` (defecto reportado).
2. El sprint se representa con el Milestone de GitLab; una US y sus Tasks comparten milestone.
3. Las horas se registran con `/spend xhym [yyyy-mm-dd]` en la sección de comentarios del issue.

**Brechas:** la fuente no describe el flujo completo de planificación, ni quién crea los issues, ni con qué frecuencia se cierran los sprints. La cobertura de labels y el uso real de `/spend` no están verificados ([IDE-PF], P4 y P5).

## Actores
- [STK-005](../stakeholders/STK-005-equipos-producto.md): equipos de producto, ejecutores.

## Objetivos asociados
- [BO-001](../objectives/BO-001-trazabilidad-objetivo-kpi.md): es fuente de medición para los KPI de la KB. Vínculo inferido, no declarado por el patrocinador.

## Preguntas abiertas
- ¿Qué proporción de issues tiene label y milestone? Responsable: team:bi-analytics. Brecha: no verificado.
- ¿Los equipos registran horas con `/spend` de forma regular? Responsable: team:bi-analytics. Brecha: no verificado.
- ¿Hay excepciones a la convención (issues sin label, milestones reasignados)? Responsable: team:bi-analytics.
