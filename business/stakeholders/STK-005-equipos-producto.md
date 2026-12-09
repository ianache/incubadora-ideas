---
type: STK
id: "STK-005"
title: "Parte interesada — Equipos de producto (productores de medición)"
description: "Registran su trabajo en GitLab (un repositorio por producto); son fuente de mediciones, no dueños de definiciones."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [business, stk, producto]
product: "KBA"
pack: business-knowledge
skill: biz-stakeholder-capability-mapper
generated:
  by: "biz-stakeholder-capability-mapper/1.0.0"
  at: "2026-12-08T18:00:00-05:00"
sources:
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff (restricciones: repos de producto como fuente de mediciones)"
  - id: "IDE-PF"
    resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    title: "Encuadre del problema (productores de datos en GitLab)"
related:
  - "business/capabilities/BCAP-002-planificacion-y-registro-gitlab.md"
---

# Parte interesada — Equipos de producto

## Rol y responsabilidad
- Registran trabajo en GitLab: issues con labels `Task`, `User Story`, `Bug`; milestone = sprint; horas con `/spend` ([IDE-PF], [IDE-HY]).
- Son fuente de mediciones; no definen KPI ([IDE-HY]).

## Interés e influencia
- Interés: que sus datos se interpreten de forma consistente entre productos ([IDE-PF], P4).
- Influencia: media sobre la calidad de la medición; nula sobre la definición de KPI.

## Relaciones
- Capacidad: [BCAP-002](../capabilities/BCAP-002-planificacion-y-registro-gitlab.md), como ejecutores.

## Preguntas abiertas
- ¿Cuántos productos y repositorios GitLab hay, y quién es el responsable de cada uno? Responsable: human:ianache. Brecha: no hay fuente.
- ¿Los equipos aceptan registrar horas con `/spend` de forma sistemática? Responsable: team:bi-analytics. Brecha: no verificado.
