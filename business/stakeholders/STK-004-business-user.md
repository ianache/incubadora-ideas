---
type: STK
id: "STK-004"
title: "Parte interesada — Business User"
description: "Usuario de los tableros que decide con los indicadores, sin construirlos."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [business, stk, usuario]
product: "KBA"
pack: business-knowledge
skill: biz-stakeholder-capability-mapper
generated:
  by: "biz-stakeholder-capability-mapper/1.0.0"
  at: "2026-12-08T18:00:00-05:00"
sources:
  - id: "IDE-PF"
    resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    title: "Encuadre del problema (actores y JTBD)"
  - id: "G0-NEG"
    resource: ".iap_kbm/business-knowledge/runs/kb-analitica-negocio-20261208/gates/G0/scope.md"
    title: "Alcance G0 de negocio (audiencia)"
related:
  - "business/objectives/BO-001-trazabilidad-objetivo-kpi.md"
---

# Parte interesada — Business User

## Rol y responsabilidad
- Usuario de los tableros; decide con los indicadores ([IDE-PF], [G0-NEG]).

## Interés e influencia
- Interés: saber a qué objetivo responde un indicador y si está en meta ([IDE-PF], JTBD 2).
- Influencia: alta sobre la utilidad percibida; no interviene en el gobierno de definiciones.

## Relaciones
- Objetivo: [BO-001](../objectives/BO-001-trazabilidad-objetivo-kpi.md).

## Preguntas abiertas
- ¿Qué Business Users concretos (áreas, roles) consumen los indicadores hoy? Responsable: human:ianache. Brecha: no hay fuente.
- Validar la comprensión del árbol objetivo-KPI con E2 (pendiente). Responsable: team:bi-analytics.
