---
type: BO
id: "BO-001"
title: "Objetivo de negocio — Trazabilidad objetivo-KPI"
description: "Que cada KPI de la organización declare su objetivo de negocio, su métrica y su medición de forma verificable."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [business, bo, kpi, trazabilidad]
product: "KBA"
pack: business-knowledge
skill: biz-context-objectives-analyst
generated:
  by: "biz-context-objectives-analyst/1.0.0"
  at: "2026-12-08T17:00:00-05:00"
sources:
  - id: "IDE-PF"
    resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    title: "Encuadre del problema (KBA-SOL-002)"
  - id: "G0-NEG"
    resource: ".iap_kbm/business-knowledge/runs/kb-analitica-negocio-20261208/gates/G0/scope.md"
    title: "Alcance G0 de negocio (aprobado por human:ianache)"
related:
  - "business/context-packs/BCP-001-kb-analitica-kpi.md"
---

# Objetivo de negocio — Trazabilidad objetivo-KPI

## Objetivo y resultado esperado
Que cada KPI declare de forma verificable a qué objetivo de negocio responde, qué métrica lo calcula y qué medición lo alimenta. Según [IDE-PF], la falta de esta trazabilidad produce definiciones inconsistentes entre tableros y tiempo de reconciliación entre analistas. Es una hipótesis: no está medido.

## Indicadores (KPI)
| KPI | Definición | Línea base | Meta | Fuente |
|---|---|---|---|---|
| Porcentaje de KPI con objetivo y medición explícitos | KPI con enlaces válidos a objetivo y medición ÷ total de KPI | Por definir | Por definir | [IDE-PF] (P1, sin medir) |
| Tiempo para localizar definición de un KPI | Minutos desde la búsqueda hasta tener definición, objetivo y medición | Por definir (E0 pendiente) | Por definir | [IDE-PF] (P2, sin medir) |

## Contexto
Enlace al [BCP](../context-packs/BCP-001-kb-analitica-kpi.md) que lo origina.

## Preguntas abiertas
- BOQ-01: confirmar si este objetivo es el objetivo de negocio real o un objetivo instrumental de la KB (responsable: human:ianache).
- BOQ-03: definir línea base y meta de ambos KPI (responsable: team:bi-analytics).
