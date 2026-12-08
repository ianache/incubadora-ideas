---
type: STK
id: "STK-001"
title: "Parte interesada — Patrocinador (Jefe de Área de Desarrollo)"
description: "Define y aprueba los objetivos de negocio de la KB y decide sobre su gobierno y su alcance."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [business, stk, patrocinador]
product: "KBA"
pack: business-knowledge
skill: biz-stakeholder-capability-mapper
generated:
  by: "biz-stakeholder-capability-mapper/1.0.0"
  at: "2026-12-08T18:00:00-05:00"
sources:
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff de ideación (stakeholders y decisiones humanas)"
  - id: "BCP-001"
    resource: "business/context-packs/BCP-001-kb-analitica-kpi.md"
    title: "Business Context Pack KBA (G1 aprobado con condiciones)"
related:
  - "business/objectives/BO-001-trazabilidad-objetivo-kpi.md"
  - "business/capabilities/BCAP-001-gestion-definiciones-kpi.md"
---

# Parte interesada — Patrocinador

## Rol y responsabilidad
- Identificado en [IDE-HY] como `human:ianache`, Jefe de Área de Desarrollo, con rol de patrocinador.
- Aprueba los gates de la ideación y es el único aprobador de `release` y `main` en el repo central de definiciones (declaración registrada en [IDE-HY]).

## Interés e influencia
- Interés declarado: que la KB vincule objetivos de negocio, métricas y KPI de forma verificable. Fuente: [BCP-001] y [IDE-HY].
- Influencia: alta sobre el alcance y el gobierno. Fuente: [IDE-HY], rol de aprobador único.

## Relaciones
- Objetivo: [BO-001](../objectives/BO-001-trazabilidad-objetivo-kpi.md). Según BOQ-01, la KB es trazabilidad instrumental.
- Capacidad: [BCAP-001](../capabilities/BCAP-001-gestion-definiciones-kpi.md), en el papel de aprobador de cambios.

## Preguntas abiertas
- Confirmar si el rol de aprobador único debe delegarse (BRISK-02 en [BCP-001]). Responsable: human:ianache.
