---
type: EVT
id: "KBA-EVT-005"
title: "Domain Event — CambioCerradoSinAprobar"
description: "Un merge request se cerró sin ser aprobado y el cambio se descartó."
version: "0.1.1"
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
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario de publicación de un cambio"
related: ["KBA-BC-002", "KBA-AGG-003"]
---
# Domain Event — CambioCerradoSinAprobar

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).

## Clasificación del evento
- Tipo: domain event (interno al contexto). No es un evento de integración.
- Comando que lo origina: `CerrarSinAprobar` del aggregate [KBA-AGG-003](../domain-model/aggregates/KBA-AGG-003-cambio-de-definicion.md).

## Hecho de negocio
Un merge request se cerró sin ser aprobado y el cambio se descartó.

## Productor
[KBA-AGG-003](../domain-model/aggregates/KBA-AGG-003-cambio-de-definicion.md) del contexto [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).

## Ownership
Es propiedad de [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md); los demás contextos no lo modifican.

## Payload
`idCambio`, `motivo` (opcional), `fecha`. Mínimo necesario; no incluye datos de otros contextos más allá de identificadores.

## Semántica y versionado
- Garantía de entrega y orden: pendiente de decisión; no hay mecanismo de mensajería definido en S1.
- Idempotencia: propuesta, por `idCambio` o `idDefinicion` más `fecha`.
- Versión del contrato: 1 (propuesta).
- Política de cambios compatibles / incompatibles: añadir campos opcionales es compatible; quitar o renombrar es incompatible. Propuesta.

## Causalidad
Puede seguir a `CambioDeDefinicionPropuesto` (T-DEFINICION-05).

## Consumidores conocidos
Ninguno confirmado.

## Preguntas abiertas
Resuelta el 2026-12-09 (RQ-06 / IM-Q8): el cierre sin aprobar es terminal; el evento deja de ser una inferencia.

## Trazabilidad
Fuentes: [BR-002](../../business/rules/BR-002.md), [BSN-001](../../business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md). Origen: [descubrimiento](../domain-discovery/domain-discovery.md).
