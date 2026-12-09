---
type: EVT
id: "KBA-EVT-001"
title: "Domain Event — DefinicionDeKpiRetirada"
description: "Una definición de KPI quedó retirada y declara su sustituto."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-001"
pack: ddd-domain-design
skill: ddd-domain-event-designer
tags: [ddd, evt, kba]
generated:
  by: "ddd-domain-event-designer/0.10.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (draft)"
  - id: "BR-004"
    resource: "business/rules/BR-004.md"
    title: "Regla BR-004"
  - id: "US-006"
    resource: "requirements/context-packs/user-stories/RCP-001-US-006.md"
    title: "US-006 Retirar un KPI con sustituto"
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario de publicación de un cambio"
related: ["KBA-BC-001", "KBA-AGG-001"]
---
# Domain Event — DefinicionDeKpiRetirada

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-001](../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).

## Clasificación del evento
- Tipo: domain event (interno al contexto). No es un evento de integración.
- Comando que lo origina: `RetirarKpi` del aggregate [KBA-AGG-001](../domain-model/aggregates/KBA-AGG-001-definicion-de-kpi.md).

## Hecho de negocio
Una definición de KPI quedó retirada y declara su sustituto.

## Productor
[KBA-AGG-001](../domain-model/aggregates/KBA-AGG-001-definicion-de-kpi.md) del contexto [KBA-BC-001](../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).

## Ownership
Es propiedad de [KBA-BC-001](../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md); los demás contextos no lo modifican.

## Payload
`idKpi`, `idSustituto`, `idCambio`, `fecha`. Mínimo necesario; no incluye datos de otros contextos más allá de identificadores.

## Semántica y versionado
- Garantía de entrega y orden: pendiente de decisión; no hay mecanismo de mensajería definido en S1.
- Idempotencia: propuesta, por `idCambio` o `idDefinicion` más `fecha`.
- Versión del contrato: 1 (propuesta).
- Política de cambios compatibles / incompatibles: añadir campos opcionales es compatible; quitar o renombrar es incompatible. Propuesta.

## Causalidad
`CambioPublicadoEnMain` (de una retirada) → KBA-BC-001 aplica la retirada.

## Consumidores conocidos
KBA-BC-004 (hipótesis: marcar el KPI como retirado en el árbol). Ningún consumidor confirmado.

## Preguntas abiertas
¿Qué ve quien consulta un KPI retirado?

## Trazabilidad
Fuentes: [BR-004](../../business/rules/BR-004.md), [US-006](../../requirements/context-packs/user-stories/RCP-001-US-006.md), [BSN-001](../../business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md). Origen: [descubrimiento](../domain-discovery/domain-discovery.md).
