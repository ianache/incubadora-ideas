---
type: VO
id: "KBA-VO-006"
title: "Value Object — EntradaDeLog"
description: "Registro de un cambio publicado en `log.md`."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-002"
pack: ddd-domain-design
skill: ddd-tactical-model-designer
tags: [ddd, vo, kba]
generated:
  by: "ddd-tactical-model-designer/0.10.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "US-007"
    resource: "requirements/context-packs/user-stories/RCP-001-US-007.md"
    title: "US-007 Registrar cada cambio en log.md"
  - id: "ADR-KBA-003"
    resource: "architecture/adrs/ADR-KBA-003-formato-log.md"
    title: "ADR formato de log.md"
related: ["KBA-BC-002"]
---
# Value Object — EntradaDeLog

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-002](../../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).

## Atributos
- `idDefinicion`, `fecha`, `descripcion` (**ASSUMPTION**: el formato real está pendiente).

## Restricciones
- Una entrada por cambio publicado ([US-007](../../../requirements/context-packs/user-stories/RCP-001-US-007.md)).

## Igualdad por valor
Igual si todos sus atributos son iguales.

## Inmutabilidad
Inmutable: un cambio produce un valor nuevo.

## Preguntas abiertas
I-13: formato de la entrada.

## Trazabilidad
Fuentes: [US-007](../../../requirements/context-packs/user-stories/RCP-001-US-007.md), [ADR-KBA-003](../../adrs/ADR-KBA-003-formato-log.md).
