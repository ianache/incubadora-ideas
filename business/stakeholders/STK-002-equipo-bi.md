---
type: STK
id: "STK-002"
title: "Parte interesada — Equipo BI (team:bi-analytics)"
description: "Operador y responsable de mantenimiento de la KB de KPI: gobierna definiciones y mantiene la base de conocimiento."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [business, stk, bi]
product: "KBA"
pack: business-knowledge
skill: biz-stakeholder-capability-mapper
generated:
  by: "biz-stakeholder-capability-mapper/1.0.0"
  at: "2026-12-08T18:00:00-05:00"
sources:
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff de ideación (stakeholders)"
  - id: "IDE-PF"
    resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    title: "Encuadre del problema (actores y roles)"
related:
  - "business/objectives/BO-001-trazabilidad-objetivo-kpi.md"
  - "business/capabilities/BCAP-001-gestion-definiciones-kpi.md"
---

# Parte interesada — Equipo BI

## Rol y responsabilidad
- Operador de la KB: mantiene las definiciones de KPI en el repositorio central ([IDE-PF], [IDE-HY]).
- Abre merge requests a `develop`; la publicación en `release` y `main` la aprueba el patrocinador ([IDE-HY]).

## Interés e influencia
- Interés: definiciones consistentes y gobierno de cambios sin herramientas nuevas ([IDE-PF]).
- Influencia: media. Propone cambios, pero no aprueba la publicación.

## Relaciones
- Objetivo: [BO-001](../objectives/BO-001-trazabilidad-objetivo-kpi.md).
- Capacidad: [BCAP-001](../capabilities/BCAP-001-gestion-definiciones-kpi.md), como operador.

## Preguntas abiertas
- ¿Quiénes son los miembros del equipo BI y su capacidad disponible para mantener la KB? Responsable: human:ianache. Brecha: no hay fuente con nombres ni dedicación.
- Frecuencia real de cambios de definición (declarada "bajo demanda", sin cadencia). Responsable: team:bi-analytics.
