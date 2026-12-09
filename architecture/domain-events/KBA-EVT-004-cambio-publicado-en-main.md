---
type: EVT
id: "KBA-EVT-004"
title: "Domain Event — CambioPublicadoEnMain"
description: "El patrocinador aprobó el cambio hacia main y la definición quedó vigente."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-002"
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
  - id: "BR-002"
    resource: "business/rules/BR-002.md"
    title: "Regla BR-002"
  - id: "US-005"
    resource: "requirements/context-packs/user-stories/RCP-001-US-005.md"
    title: "US-005 Aprobar develop → release → main"
  - id: "US-007"
    resource: "requirements/context-packs/user-stories/RCP-001-US-007.md"
    title: "US-007 Registrar cada cambio en log.md"
related: ["KBA-BC-002", "KBA-AGG-003"]
---
# Domain Event — CambioPublicadoEnMain

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).

## Clasificación del evento
- Tipo: domain event (interno al contexto). No es un evento de integración.
- Comando que lo origina: `PublicarEnMain` del aggregate [KBA-AGG-003](../domain-model/aggregates/KBA-AGG-003-cambio-de-definicion.md).

## Hecho de negocio
El patrocinador aprobó el cambio hacia main y la definición quedó vigente.

## Productor
[KBA-AGG-003](../domain-model/aggregates/KBA-AGG-003-cambio-de-definicion.md) del contexto [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).

## Ownership
Es propiedad de [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md); los demás contextos no lo modifican.

## Payload
`idCambio`, `idDefinicion`, `esRetirada`, `aprobador`, `fecha`. Mínimo necesario; no incluye datos de otros contextos más allá de identificadores.

## Semántica y versionado
- Garantía de entrega y orden: pendiente de decisión; no hay mecanismo de mensajería definido en S1.
- Idempotencia: propuesta, por `idCambio` o `idDefinicion` más `fecha`.
- Versión del contrato: 1 (propuesta).
- Política de cambios compatibles / incompatibles: añadir campos opcionales es compatible; quitar o renombrar es incompatible. Propuesta.

## Causalidad
Sigue a `CambioAprobadoParaRelease` (T-DEFINICION-03).

## Consumidores conocidos
KBA-BC-001 (aplica la nueva versión o la retirada); registro en `log.md` (US-007).

## Preguntas abiertas
I-13: formato de la entrada de log asociada.

## Trazabilidad
Fuentes: [BR-002](../../business/rules/BR-002.md), [US-005](../../requirements/context-packs/user-stories/RCP-001-US-005.md), [US-007](../../requirements/context-packs/user-stories/RCP-001-US-007.md). Origen: [descubrimiento](../domain-discovery/domain-discovery.md).
