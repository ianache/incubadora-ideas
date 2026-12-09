---
type: BC
id: "KBA-BC-001"
title: "Bounded Context — Catálogo de Definiciones de KPI"
description: "Contexto Core que mantiene cada KPI como definición única con objetivo, medición, ejemplos y retirada con sustituto."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-001"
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
  - id: "US-002"
    resource: "requirements/context-packs/user-stories/RCP-001-US-002.md"
    title: "US-002 Ver objetivo y medición"
  - id: "US-006"
    resource: "requirements/context-packs/user-stories/RCP-001-US-006.md"
    title: "US-006 Retirar un KPI con sustituto"
related: ["KBA-BC-002", "KBA-BC-003", "KBA-BC-004"]
---
# Bounded Context — Catálogo de Definiciones de KPI

> Propuesta de frontera para revisión humana (G1). Subdominio D1 del [descubrimiento](../domain-discovery/domain-discovery.md), clasificado como Core (inferencia). Un bounded context no equivale a un microservicio ni a un repositorio.

## Responsabilidades y límites
**Dentro:** mantener cada KPI como una definición única, con su objetivo y su medición declarados, sus ejemplos verificables y su retirada con sustituto.

**Fuera:** el cálculo de valores de KPI ([BR-010](../../business/rules/BR-010.md)); el flujo de cambio y aprobación ([KBA-BC-002](KBA-BC-002-gobierno-cambios-definiciones.md)); la verificación de ejemplos y enlaces ([KBA-BC-003](KBA-BC-003-verificacion-integridad.md)); la consulta y el árbol ([KBA-BC-004](KBA-BC-004-consulta-navegacion.md)); las mediciones desde los repositorios de producto (S2).

La persistencia es el repositorio Git central ([BR-001](../../business/rules/BR-001.md)); es un detalle de infraestructura y no define el límite.

## Lenguaje ubicuo
- **KPI** (TRM-001), **Definición de KPI** (TRM-004), **Objetivo de negocio** (TRM-002), **Medición** (TRM-003) y **Repositorio central de definiciones** (TRM-005), según el [glosario TRM](../../business/terms/CTLG-TRM.md).
- **Ejemplo:** par de datos sintéticos y valor esperado incluido en la definición ([US-008](../../requirements/context-packs/user-stories/RCP-001-US-008.md)). No tiene TRM propio: vacío de glosario.
- **Sustituto (`superseded_by`):** documento al que apunta un KPI retirado ([BR-004](../../business/rules/BR-004.md)). Sin TRM propio.

## Reglas e invariantes
- [BR-001](../../business/rules/BR-001.md): las definiciones solo viven en el repositorio central.
- [BR-003](../../business/rules/BR-003.md): todo KPI declara un objetivo y una medición existentes. El contexto exige la declaración; que el enlace resuelva lo comprueba [KBA-BC-003](KBA-BC-003-verificacion-integridad.md).
- [BR-004](../../business/rules/BR-004.md): un KPI retirado queda deprecated y declara un sustituto existente.
- [BR-010](../../business/rules/BR-010.md): la definición no contiene valores calculados.

## Agregados, entidades y valores
Previstos para T04 (sin enlace hasta su creación): agregado `DefinicionDeKpi` y, como supuesto, `ObjetivoDeNegocio`; valores `ReferenciaAObjetivo`, `ReferenciaAMedicion`, `Sustituto` y `EjemploVerificable`.

## Eventos de dominio
Previsto para T05: `DefinicionDeKpiRetirada`. Es un evento de dominio interno, no un evento de integración.

## Relaciones con otros contextos
Se definen en el context map (T03). Hipótesis: [KBA-BC-002](KBA-BC-002-gobierno-cambios-definiciones.md), [KBA-BC-003](KBA-BC-003-verificacion-integridad.md) y [KBA-BC-004](KBA-BC-004-consulta-navegacion.md) dependen de este contexto.

## Preguntas abiertas
1. ¿Un KPI tiene una o varias mediciones, y un objetivo puede tener varios KPI? (IM-Q2, human:ianache). Cambia el agregado.
2. ¿`ObjetivoDeNegocio` pertenece a este contexto o es una referencia a la KB de negocio?
3. ¿Qué ve quien consulta un KPI retirado? ([US-006](../../requirements/context-packs/user-stories/RCP-001-US-006.md), [US-001](../../requirements/context-packs/user-stories/RCP-001-US-001.md)).

## Trazabilidad
Origen: [descubrimiento](../domain-discovery/domain-discovery.md) D1. Fuentes: [IMD-001](../../business/information-model/IMD-001-kpi-trazable.md) (R-01 a R-04), [US-001](../../requirements/context-packs/user-stories/RCP-001-US-001.md), [US-002](../../requirements/context-packs/user-stories/RCP-001-US-002.md), [US-006](../../requirements/context-packs/user-stories/RCP-001-US-006.md). Sin decisiones humanas registradas sobre esta frontera.
