---
type: VO
id: "KBA-VO-004"
title: "Value Object — EjemploVerificable"
description: "Par de datos sintéticos y valor esperado incluido en la definición."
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
  - id: "US-008"
    resource: "requirements/context-packs/user-stories/RCP-001-US-008.md"
    title: "US-008 Verificar ejemplos"
  - id: "BR-010"
    resource: "business/rules/BR-010.md"
    title: "Regla BR-010"
related: ["KBA-BC-001"]
---
# Value Object — EjemploVerificable

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-001](../../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).

## Atributos
- `datos`: conjunto sintético.
- `valorEsperado`: número.
- `formula`: media, suma, mediana, porcentaje en plazo o ratio.

## Restricciones
- Los datos son sintéticos; no hay cálculo de KPI sobre datos reales ([BR-010](../../../business/rules/BR-010.md)).

## Igualdad por valor
Igual si datos, valor esperado y fórmula son iguales.

## Inmutabilidad
Inmutable: un cambio produce un valor nuevo.

## Preguntas abiertas
Formato exacto de los datos: sin definir.

## Trazabilidad
Fuentes: [US-008](../../../requirements/context-packs/user-stories/RCP-001-US-008.md), [BR-010](../../../business/rules/BR-010.md).
