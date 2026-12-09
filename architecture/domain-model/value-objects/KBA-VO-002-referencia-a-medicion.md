---
type: VO
id: "KBA-VO-002"
title: "Value Object — ReferenciaAMedicion"
description: "Enlace de un KPI a su medición de origen."
version: "0.1.1"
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
  - id: "BR-003"
    resource: "business/rules/BR-003.md"
    title: "Regla BR-003"
  - id: "IMD-001"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información conceptual"
related: ["KBA-BC-001"]
---
# Value Object — ReferenciaAMedicion

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-001](../../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).

## Atributos
- `idMedicion`: identificador de la medición.

## Restricciones
- No vacío. Debe resolver a un documento existente ([BR-003](../../../business/rules/BR-003.md)). La medición proviene de un repositorio de producto.

## Igualdad por valor
Igual si `idMedicion` es igual.

## Inmutabilidad
Inmutable: un cambio produce un valor nuevo.

## Preguntas abiertas
IM-Q2 resuelta el 2026-12-09: una medición por KPI.

## Trazabilidad
Fuentes: [BR-003](../../../business/rules/BR-003.md), [IMD-001](../../../business/information-model/IMD-001-kpi-trazable.md).
