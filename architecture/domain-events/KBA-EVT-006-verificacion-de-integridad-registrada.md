---
type: EVT
id: "KBA-EVT-006"
title: "Domain Event — VerificacionDeIntegridadRegistrada"
description: "Se registró el resultado de verificar los ejemplos y enlaces de una definición."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-003"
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
  - id: "US-008"
    resource: "requirements/context-packs/user-stories/RCP-001-US-008.md"
    title: "US-008 Verificar ejemplos"
  - id: "US-009"
    resource: "requirements/context-packs/user-stories/RCP-001-US-009.md"
    title: "US-009 Detectar enlaces rotos"
  - id: "BR-003"
    resource: "business/rules/BR-003.md"
    title: "Regla BR-003"
related: ["KBA-BC-003", "KBA-AGG-004"]
---
# Domain Event — VerificacionDeIntegridadRegistrada

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-003](../bounded-contexts/KBA-BC-003-verificacion-integridad.md).

## Clasificación del evento
- Tipo: domain event (interno al contexto). No es un evento de integración.
- Comando que lo origina: `VerificarEjemplos / VerificarEnlaces` del aggregate [KBA-AGG-004](../domain-model/aggregates/KBA-AGG-004-informe-de-verificacion.md).

## Hecho de negocio
Se registró el resultado de verificar los ejemplos y enlaces de una definición.

## Productor
[KBA-AGG-004](../domain-model/aggregates/KBA-AGG-004-informe-de-verificacion.md) del contexto [KBA-BC-003](../bounded-contexts/KBA-BC-003-verificacion-integridad.md).

## Ownership
Es propiedad de [KBA-BC-003](../bounded-contexts/KBA-BC-003-verificacion-integridad.md); los demás contextos no lo modifican.

## Payload
`idDefinicion`, `resultado` (pasa o no pasa), `hallazgos[]`, `fecha`. Mínimo necesario; no incluye datos de otros contextos más allá de identificadores.

## Semántica y versionado
- Garantía de entrega y orden: pendiente de decisión; no hay mecanismo de mensajería definido en S1.
- Idempotencia: propuesta, por `idCambio` o `idDefinicion` más `fecha`.
- Versión del contrato: 1 (propuesta).
- Política de cambios compatibles / incompatibles: añadir campos opcionales es compatible; quitar o renombrar es incompatible. Propuesta.

## Causalidad
Sigue a la solicitud de verificación de un cambio.

## Consumidores conocidos
KBA-BC-002 (condición previa del MR a develop, según DSP-001).

## Preguntas abiertas
Canal de reporte del hallazgo (US-008 parcial).

## Trazabilidad
Fuentes: [US-008](../../requirements/context-packs/user-stories/RCP-001-US-008.md), [US-009](../../requirements/context-packs/user-stories/RCP-001-US-009.md), [BR-003](../../business/rules/BR-003.md). Origen: [descubrimiento](../domain-discovery/domain-discovery.md).
