---
type: VO
id: "KBA-VO-005"
title: "Value Object — AprobacionDelPatrocinador"
description: "Aprobación registrada para pasar a release o a main."
version: "0.1.1"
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
  - id: "BR-002"
    resource: "business/rules/BR-002.md"
    title: "Regla BR-002"
  - id: "US-005"
    resource: "requirements/context-packs/user-stories/RCP-001-US-005.md"
    title: "US-005 Aprobar develop → release → main"
related: ["KBA-BC-002"]
---
# Value Object — AprobacionDelPatrocinador

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-002](../../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).

## Atributos
- `aprobador`: human:ianache.
- `rama`: release o main.
- `fecha`.

## Restricciones
- Solo el patrocinador aprueba release y main ([BR-002](../../../business/rules/BR-002.md)).
- No hay delegación en S1 (RQ-05, decisión de human:ianache, 2026-12-09).

## Igualdad por valor
Igual si aprobador, rama y fecha son iguales.

## Inmutabilidad
Inmutable: un cambio produce un valor nuevo.

## Preguntas abiertas
Ninguna. RQ-05 / IM-Q7 resuelta el 2026-12-09.

## Trazabilidad
Fuentes: [BR-002](../../../business/rules/BR-002.md), [US-005](../../../requirements/context-packs/user-stories/RCP-001-US-005.md).
