---
type: BCAP
id: "BCAP-001"
title: "Capacidad de negocio — Gestión de definiciones de KPI"
description: "Crear, cambiar, retirar y consultar las definiciones de KPI del repositorio central, con trazabilidad de versión."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [business, bcap, kpi]
product: "KBA"
pack: business-knowledge
skill: biz-stakeholder-capability-mapper
generated:
  by: "biz-stakeholder-capability-mapper/1.0.0"
  at: "2026-12-08T18:00:00-05:00"
sources:
  - id: "IDE-PF"
    resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    title: "Encuadre del problema (proceso actual: definiciones dispersas, cambios bajo demanda)"
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff (gobierno git-flow)"
related:
  - "business/objectives/BO-001-trazabilidad-objetivo-kpi.md"
  - "business/stakeholders/STK-001-patrocinador.md"
  - "business/stakeholders/STK-002-equipo-bi.md"
  - "business/stakeholders/STK-003-bi-analyst.md"
  - "business/stakeholders/STK-004-business-user.md"
---

# Capacidad de negocio — Gestión de definiciones de KPI

## Descripción
Mantener las definiciones de KPI como documentos versionados en un repositorio central, con cambios revisados antes de publicarse ([IDE-HY]).

## Estado AS-IS
- Según [IDE-PF]: no hay material de analítica documentado; las definiciones están dispersas y cambian bajo demanda, sin cadencia ni versión.
- Pasos principales del proceso actual: **no documentados en ninguna fuente**. Brecha.
- Lo que sí aparece en las fuentes es el modelo objetivo (to-be) de [IDE-HY]: MR a `develop`, aprobación en `release` y `main`.

## Actores
- [STK-002](../stakeholders/STK-002-equipo-bi.md): operador, propone cambios.
- [STK-001](../stakeholders/STK-001-patrocinador.md): aprueba `release` y `main`.
- [STK-003](../stakeholders/STK-003-bi-analyst.md) y [STK-004](../stakeholders/STK-004-business-user.md): consumidores.

## Objetivos asociados
- [BO-001](../objectives/BO-001-trazabilidad-objetivo-kpi.md). Vínculo declarado en [IDE-PF] (P1, P2).

## Preguntas abiertas
- Describir el proceso AS-IS real de cambio de definiciones (quién, cómo, con qué herramienta). Responsable: team:bi-analytics. Brecha.
- Frecuencia real de cambios. Responsable: team:bi-analytics.
