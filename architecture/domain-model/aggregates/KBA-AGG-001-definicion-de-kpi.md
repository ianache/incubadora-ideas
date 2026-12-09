---
type: AGG
id: "KBA-AGG-001"
title: "Aggregate — DefinicionDeKpi"
description: "Define un KPI único con su objetivo, medición, ejemplos y retirada con sustituto."
version: "0.1.1"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-001"
pack: ddd-domain-design
skill: ddd-tactical-model-designer
tags: [ddd, agg, kba]
generated:
  by: "ddd-tactical-model-designer/0.10.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (draft)"
  - id: "IMD-001"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información conceptual"
  - id: "BR-001"
    resource: "business/rules/BR-001.md"
    title: "Regla BR-001"
  - id: "BR-003"
    resource: "business/rules/BR-003.md"
    title: "Regla BR-003"
  - id: "BR-004"
    resource: "business/rules/BR-004.md"
    title: "Regla BR-004"
  - id: "BR-010"
    resource: "business/rules/BR-010.md"
    title: "Regla BR-010"
  - id: "US-001"
    resource: "requirements/context-packs/user-stories/RCP-001-US-001.md"
    title: "US-001 Consultar la definición de un KPI"
  - id: "US-006"
    resource: "requirements/context-packs/user-stories/RCP-001-US-006.md"
    title: "US-006 Retirar un KPI con sustituto"
related: ["KBA-BC-001", "KBA-VO-001", "KBA-VO-002", "KBA-VO-003", "KBA-VO-004"]
---
# Aggregate — DefinicionDeKpi

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-001](../../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md). Un aggregate no es una tabla ni un documento OKF concreto.

## Aggregate Root
`DefinicionDeKpi`, identificada por el identificador único del KPI en el repositorio central ([US-001](../../../requirements/context-packs/user-stories/RCP-001-US-001.md)).

## Entities
No se identifican entidades internas; sus partes son valores.

## Value Objects
- [KBA-VO-001](../value-objects/KBA-VO-001-referencia-a-objetivo.md)
- [KBA-VO-002](../value-objects/KBA-VO-002-referencia-a-medicion.md)
- [KBA-VO-003](../value-objects/KBA-VO-003-sustituto.md)
- [KBA-VO-004](../value-objects/KBA-VO-004-ejemplo-verificable.md)

## Invariantes
- **INV-1:** declara una `ReferenciaAObjetivo` y una `ReferenciaAMedicion` ([BR-003](../../../business/rules/BR-003.md)).
- **INV-2:** un KPI retirado declara un `Sustituto`, y el sustituto no es el propio KPI ([BR-004](../../../business/rules/BR-004.md)).
- **INV-3:** no almacena valores calculados de KPI ([BR-010](../../../business/rules/BR-010.md)).
- **INV-4:** un solo KPI por definición ([IMD-001](../../../business/information-model/IMD-001-kpi-trazable.md) R-02).
- Que los enlaces resuelvan a documentos existentes no es invariante del agregado: lo comprueba [KBA-BC-003](../../bounded-contexts/KBA-BC-003-verificacion-integridad.md) porque requiere leer otros documentos.

## Comandos
- `RegistrarDefinicion`, `ModificarDefinicion`, `RetirarKpi(sustituto)`. Se materializan como cambios por MR; la aprobación la gobierna KBA-BC-002.

## Eventos emitidos
`DefinicionDeKpiRetirada`. Se especifican en T05.

## Límites transaccionales
Una definición por transacción. Los cambios entre definiciones se coordinan por identificador y no por referencia directa.

## Notas de modelado
IM-Q2 se resolvió el 2026-12-09: un KPI tiene una medición, por lo que INV-1 y `ReferenciaAMedicion` se mantienen como valor único.

## Preguntas abiertas
1. Resuelta el 2026-12-09 (IM-Q2): un KPI tiene una medición.
2. ¿Qué campos tiene la definición? ([US-001](../../../requirements/context-packs/user-stories/RCP-001-US-001.md) lo marca como parcial).

## Trazabilidad
Fuentes: [BR-001](../../../business/rules/BR-001.md), [BR-003](../../../business/rules/BR-003.md), [BR-004](../../../business/rules/BR-004.md), [BR-010](../../../business/rules/BR-010.md), [US-006](../../../requirements/context-packs/user-stories/RCP-001-US-006.md), [IMD-001](../../../business/information-model/IMD-001-kpi-trazable.md). Contexto: [KBA-BC-001](../../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).
