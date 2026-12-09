---
type: VO
id: "KBA-VO-007"
title: "Value Object — HallazgoDeVerificacion"
description: "Diferencia o enlace roto detectado al verificar una definición."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-003"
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
  - id: "US-009"
    resource: "requirements/context-packs/user-stories/RCP-001-US-009.md"
    title: "US-009 Detectar enlaces rotos"
related: ["KBA-BC-003"]
---
# Value Object — HallazgoDeVerificacion

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-003](../../bounded-contexts/KBA-BC-003-verificacion-integridad.md).

## Atributos
- `tipo`: ejemplo o enlace.
- `idKpi`, `ejemplo`.
- `valorCalculado`, `valorEsperado` (solo en hallazgos de ejemplo).

## Restricciones
- Incluye el KPI y el detalle del fallo ([US-008](../../../requirements/context-packs/user-stories/RCP-001-US-008.md) CA-1).

## Igualdad por valor
Igual si todos sus atributos son iguales.

## Inmutabilidad
Inmutable: un cambio produce un valor nuevo.

## Preguntas abiertas
Canal de reporte pendiente.

## Trazabilidad
Fuentes: [US-008](../../../requirements/context-packs/user-stories/RCP-001-US-008.md), [US-009](../../../requirements/context-packs/user-stories/RCP-001-US-009.md).
