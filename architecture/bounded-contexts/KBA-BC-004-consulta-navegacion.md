---
type: BC
id: "KBA-BC-004"
title: "Bounded Context — Consulta y Navegación"
description: "Contexto Supporting de solo lectura que presenta definiciones de KPI y el árbol objetivo → KPI sin calcular valores."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-004"
pack: ddd-domain-design
skill: ddd-bounded-context-designer
tags: [ddd, bounded-context, kba]
generated:
  by: "ddd-bounded-context-designer/0.5.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (draft)"
  - id: "BR-010"
    resource: "business/rules/BR-010.md"
    title: "Regla BR-010"
  - id: "US-001"
    resource: "requirements/context-packs/user-stories/RCP-001-US-001.md"
    title: "US-001 Consultar la definición de un KPI"
  - id: "US-002"
    resource: "requirements/context-packs/user-stories/RCP-001-US-002.md"
    title: "US-002 Ver objetivo y medición"
  - id: "US-003"
    resource: "requirements/context-packs/user-stories/RCP-001-US-003.md"
    title: "US-003 Explorar el árbol objetivo → KPI"
  - id: "US-006"
    resource: "requirements/context-packs/user-stories/RCP-001-US-006.md"
    title: "US-006 Retirar un KPI con sustituto"
  - id: "DASP-KBA-S1"
    resource: "architecture/solutions/DASP-KBA-S1-solucion.md"
    title: "DASP — solución de arquitectura S1"
related: ["KBA-BC-001"]
---
# Bounded Context — Consulta y Navegación

> Propuesta de frontera para revisión humana (G1). Subdominio D4 del [descubrimiento](../domain-discovery/domain-discovery.md), Supporting. Es un modelo de lectura sin reglas propias.

## Responsabilidades y límites
**Dentro:** presentar la definición de un KPI con su objetivo y su medición, y el árbol objetivo → KPI en solo lectura ([US-001](../../requirements/context-packs/user-stories/RCP-001-US-001.md), [US-002](../../requirements/context-packs/user-stories/RCP-001-US-002.md), [US-003](../../requirements/context-packs/user-stories/RCP-001-US-003.md)).

**Fuera:** modificar definiciones, calcular valores de KPI ([BR-010](../../business/rules/BR-010.md), [KBA-ASR-003 vía DASP](../solutions/DASP-KBA-S1-solucion.md)) y decidir qué es "en meta" (BOQ-03, sin resolver).

## Lenguaje ubicuo
- **Árbol objetivo → KPI:** vista que agrupa los KPI bajo cada objetivo. Sin TRM.
- **No encontrado:** respuesta ante un identificador sin definición ([US-001](../../requirements/context-packs/user-stories/RCP-001-US-001.md) CA-2).
- Usa los términos de [KBA-BC-001](KBA-BC-001-catalogo-definiciones-kpi.md) sin redefinirlos (Conformist).

## Reglas e invariantes
- [BR-010](../../business/rules/BR-010.md): ninguna respuesta contiene un valor calculado de KPI.
- Solo lectura: ninguna operación del contexto cambia una definición.

## Agregados, entidades y valores
No tiene agregados. Modelo de lectura previsto: `ArbolObjetivoKpi`, derivado de [KBA-BC-001](KBA-BC-001-catalogo-definiciones-kpi.md). Se registra en T04 como proyección, no como AGG.

## Eventos de dominio
No produce eventos de dominio.

## Relaciones con otros contextos
Se definen en el context map (T03). Hipótesis: downstream de [KBA-BC-001](KBA-BC-001-catalogo-definiciones-kpi.md).

## Preguntas abiertas
1. ¿Qué muestra al consultar un KPI retirado? ([US-001](../../requirements/context-packs/user-stories/RCP-001-US-001.md), [US-006](../../requirements/context-packs/user-stories/RCP-001-US-006.md)).
2. Línea base y meta de KPI (BOQ-03), que condicionan [US-003](../../requirements/context-packs/user-stories/RCP-001-US-003.md).
3. H1 y H2 sin ejecutar; el diseño del visor no está validado con usuarios.

## Trazabilidad
Origen: [descubrimiento](../domain-discovery/domain-discovery.md) D4. Fuentes: [US-001](../../requirements/context-packs/user-stories/RCP-001-US-001.md), [US-002](../../requirements/context-packs/user-stories/RCP-001-US-002.md), [US-003](../../requirements/context-packs/user-stories/RCP-001-US-003.md), [BR-010](../../business/rules/BR-010.md).
