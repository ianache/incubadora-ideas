---
type: VO
id: "KBA-VO-003"
title: "Value Object — Sustituto"
description: "Documento al que apunta un KPI retirado (`superseded_by`)."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-001"
pack: ddd-domain-design
skill: ddd-tactical-model-designer
tags: [ddd, vo, kba]
generated:
  by: "ddd-tactical-model-designer/0.10.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "BR-004"
    resource: "business/rules/BR-004.md"
    title: "Regla BR-004"
  - id: "US-006"
    resource: "requirements/context-packs/user-stories/RCP-001-US-006.md"
    title: "US-006 Retirar un KPI con sustituto"
related: ["KBA-BC-001"]
---
# Value Object — Sustituto

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-001](../../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).

## Atributos
- `idSustituto`: identificador del KPI sustituto.

## Restricciones
- Obligatorio al retirar ([BR-004](../../../business/rules/BR-004.md)). Debe apuntar a un documento existente y distinto del KPI retirado.

## Igualdad por valor
Igual si `idSustituto` es igual.

## Inmutabilidad
Inmutable: un cambio produce un valor nuevo.

## Preguntas abiertas
¿Qué ve quien consulta un KPI retirado?

## Trazabilidad
Fuentes: [BR-004](../../../business/rules/BR-004.md), [US-006](../../../requirements/context-packs/user-stories/RCP-001-US-006.md).
