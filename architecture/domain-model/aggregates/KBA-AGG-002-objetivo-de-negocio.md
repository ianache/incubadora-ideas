---
type: AGG
id: "KBA-AGG-002"
title: "Aggregate — ObjetivoDeNegocio"
description: "Objetivo de negocio al que se vinculan los KPI; supuesto de modelado pendiente de confirmar."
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
  - id: "US-002"
    resource: "requirements/context-packs/user-stories/RCP-001-US-002.md"
    title: "US-002 Ver objetivo y medición"
  - id: "US-003"
    resource: "requirements/context-packs/user-stories/RCP-001-US-003.md"
    title: "US-003 Explorar el árbol objetivo → KPI"
related: ["KBA-BC-001"]
---
# Aggregate — ObjetivoDeNegocio

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-001](../../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md). Un aggregate no es una tabla ni un documento OKF concreto.

## Aggregate Root
`ObjetivoDeNegocio` (TRM-002), identificado por su ID documental (por ejemplo BO-001).

## Entities
No se identifican entidades internas.

## Value Objects
Ninguno.

## Invariantes
- **INV-1:** identificador único y estable ([IMD-001](../../../business/information-model/IMD-001-kpi-trazable.md)).
- Un objetivo agrupa N KPI (IM-Q2 resuelta el 2026-12-09; R-01 es FACT).

## Comandos
- `RegistrarObjetivo`. Sin evidencia de que S1 lo cree o modifique: hoy se referencia.

## Eventos emitidos
Ninguno. Se especifican en T05.

## Límites transaccionales
Una transacción por objetivo. La lista de KPI de un objetivo no se guarda aquí: se obtiene a partir de las referencias de cada KPI.

## Notas de modelado
**ASSUMPTION.** Probablemente el objetivo vive en la KB de negocio y KBA-BC-001 solo lo referencia; entonces este agregado se reduce a un valor `ReferenciaAObjetivo`. Se deja como agregado para decidir en revisión.

## Preguntas abiertas
1. ¿`ObjetivoDeNegocio` es del contexto o una referencia externa?
2. IM-Q2 sobre cardinalidad: resuelta el 2026-12-09.

## Trazabilidad
Fuentes: [IMD-001](../../../business/information-model/IMD-001-kpi-trazable.md), [US-002](../../../requirements/context-packs/user-stories/RCP-001-US-002.md), [US-003](../../../requirements/context-packs/user-stories/RCP-001-US-003.md). Contexto: [KBA-BC-001](../../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).
