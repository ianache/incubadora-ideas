---
type: BC
id: "KBA-BC-002"
title: "Bounded Context — Gobierno de Cambios de Definiciones"
description: "Contexto Core del ciclo de cambio de una definición: MR a develop, aprobación a release y main, cierre y registro."
version: "0.1.1"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-002"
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
  - id: "BR-002"
    resource: "business/rules/BR-002.md"
    title: "Regla BR-002"
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario de publicación de un cambio"
  - id: "ADR-KBA-002"
    resource: "architecture/adrs/ADR-KBA-002-imposicion-aprobacion-gitlab.md"
    title: "ADR imposición de aprobación (Propuesto)"
  - id: "ADR-KBA-003"
    resource: "architecture/adrs/ADR-KBA-003-formato-log.md"
    title: "ADR formato de log.md"
  - id: "US-004"
    resource: "requirements/context-packs/user-stories/RCP-001-US-004.md"
    title: "US-004 Proponer un cambio por MR"
  - id: "US-005"
    resource: "requirements/context-packs/user-stories/RCP-001-US-005.md"
    title: "US-005 Aprobar develop → release → main"
  - id: "US-007"
    resource: "requirements/context-packs/user-stories/RCP-001-US-007.md"
    title: "US-007 Registrar cada cambio en log.md"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "DSP-001 — alcance S1"
related: ["KBA-BC-001", "KBA-BC-003"]
---
# Bounded Context — Gobierno de Cambios de Definiciones

> Propuesta de frontera para revisión humana (G1). Subdominio D2 del [descubrimiento](../domain-discovery/domain-discovery.md), Core con alternativa Supporting (decisión humana).

## Responsabilidades y límites
**Dentro:** el ciclo del cambio de una definición: propuesta por merge request a develop, aprobación a release y a main por el patrocinador, publicación, cierre sin aprobar y registro del cambio publicado ([BR-002](../../business/rules/BR-002.md), [BSN-001](../../business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md)).

**Fuera:** el contenido de la definición ([KBA-BC-001](KBA-BC-001-catalogo-definiciones-kpi.md)), la lógica de verificación ([KBA-BC-003](KBA-BC-003-verificacion-integridad.md)) y el alojamiento Git. GitLab es un sistema externo.

## Lenguaje ubicuo
- **Cambio de definición:** merge request que modifica una definición. [TRM-020](../../business/terms/TRM-020-cambio-de-definicion.md).
- **Patrocinador** (TRM-017) y **Equipo BI**, que propone el cambio.
- **Estados del cambio:** EN_CAMBIO, EN_RELEASE, VIGENTE ([IMD-001](../../business/information-model/IMD-001-kpi-trazable.md) §7). Los estados `VIGENTE` y `RETIRADA` del IMD describen a la definición; aquí se modelan como estado del cambio y se proyectan a [KBA-BC-001](KBA-BC-001-catalogo-definiciones-kpi.md). Es una decisión de modelado propuesta.
- **Entrada de log:** registro de un cambio publicado; formato pendiente ([ADR-KBA-003](../adrs/ADR-KBA-003-formato-log.md)).

## Reglas e invariantes
- [BR-002](../../business/rules/BR-002.md): todo cambio entra por merge request a develop; release y main solo con aprobación de human:ianache.
- Transiciones T-DEFINICION-01 a 04 (FACT) y 05 (INFERENCE) de [IMD-001](../../business/information-model/IMD-001-kpi-trazable.md).
- Un cambio publicado en main tiene entrada de log ([US-007](../../requirements/context-packs/user-stories/RCP-001-US-007.md)); formato indefinido.

## Agregados, entidades y valores
Previstos para T04: agregado `CambioDeDefinicion`; valores `AprobacionDelPatrocinador` y `EntradaDeLog`.

## Eventos de dominio
Previstos para T05: `CambioDeDefinicionPropuesto`, `CambioAprobadoParaRelease`, `CambioPublicadoEnMain`, `CambioCerradoSinAprobar`.

## Relaciones con otros contextos
Se definen en el context map (T03). Hipótesis: consume el veredicto de [KBA-BC-003](KBA-BC-003-verificacion-integridad.md) antes de aceptar el MR a develop ([DSP-001](../../requirements/scope-packs/DSP-001-kb-analitica-s1.md), dependencias) y referencia definiciones de [KBA-BC-001](KBA-BC-001-catalogo-definiciones-kpi.md) por identificador.

## Preguntas abiertas
1. Resuelta el 2026-12-09 (human:ianache): sin delegación en S1; human:ianache es el único aprobador (RQ-05 / IM-Q7). Ya no bloquea [US-005](../../requirements/context-packs/user-stories/RCP-001-US-005.md).
2. Resuelta el 2026-12-09 (human:ianache): el cierre sin aprobar es terminal; el cambio se descarta y la definición vigente no cambia (RQ-06 / IM-Q8).
3. Resuelta el 2026-12-09 (human:ianache): se crea el término [TRM-020](../../business/terms/TRM-020-cambio-de-definicion.md) (IM-Q4).
4. ¿Cuál es el formato de la entrada de log? (I-13, [ADR-KBA-003](../adrs/ADR-KBA-003-formato-log.md)).
5. ¿Cómo se impone la aprobación en GitLab? ([ADR-KBA-002](../adrs/ADR-KBA-002-imposicion-aprobacion-gitlab.md), estado Propuesto).

## Trazabilidad
Origen: [descubrimiento](../domain-discovery/domain-discovery.md) D2. Fuentes: [BR-002](../../business/rules/BR-002.md), [BSN-001](../../business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md), [US-004](../../requirements/context-packs/user-stories/RCP-001-US-004.md), [US-005](../../requirements/context-packs/user-stories/RCP-001-US-005.md), [US-007](../../requirements/context-packs/user-stories/RCP-001-US-007.md). US-005 y US-007 están bloqueadas en el DSP-001.
