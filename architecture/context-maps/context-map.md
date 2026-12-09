---
type: CTX
id: "KBA-CTX-001"
title: "Context Map — KBA, incremento S1"
description: "Relaciones propuestas entre los cuatro bounded contexts de S1 y los sistemas externos GitLab y repositorios de producto."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
product: "KBA"
pack: ddd-domain-design
skill: ddd-context-map-designer
tags: [ddd, context-map, kba]
generated:
  by: "ddd-context-map-designer/0.5.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (draft)"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "DSP-001 — alcance S1"
  - id: "DASP-KBA-S1"
    resource: "architecture/solutions/DASP-KBA-S1-solucion.md"
    title: "DASP — solución de arquitectura S1"
  - id: "IMD-001"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información conceptual"
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario de publicación de un cambio"
  - id: "ADR-KBA-002"
    resource: "architecture/adrs/ADR-KBA-002-imposicion-aprobacion-gitlab.md"
    title: "ADR imposición de aprobación (Propuesto)"
  - id: "BR-001"
    resource: "business/rules/BR-001.md"
    title: "Regla BR-001"
related: ["KBA-BC-001", "KBA-BC-002", "KBA-BC-003", "KBA-BC-004"]
---
# Context Map — KBA, incremento S1

> Run `ddd-kb-analitica-s1-20261209`. Los patrones son **propuestas** hasta su decisión humana (G1). Contextos definidos en el [catálogo](../bounded-contexts/bounded-contexts.md) y el [descubrimiento](../domain-discovery/domain-discovery.md).

## Contextos participantes
| ID | Contexto | Tipo |
|---|---|---|
| KBA-BC-001 | [KBA-BC-001](../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md) | interno, Core |
| KBA-BC-002 | [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md) | interno, Core |
| KBA-BC-003 | [KBA-BC-003](../bounded-contexts/KBA-BC-003-verificacion-integridad.md) | interno, Supporting |
| KBA-BC-004 | [KBA-BC-004](../bounded-contexts/KBA-BC-004-consulta-navegacion.md) | interno, Supporting |
| KBA-EXT-001 | GitLab (repositorio central, merge requests y aprobaciones) | externo |
| KBA-EXT-002 | Repositorios de producto (fuente de mediciones) | externo, fuera de S1 |

```mermaid
flowchart LR
    EXT2["KBA-EXT-002 Repos de producto (S2)"] -. "separate ways en S1" .-> BC1
    BC1["KBA-BC-001 Catálogo de Definiciones"] -->|Conformist| BC4["KBA-BC-004 Consulta y Navegación"]
    BC1 -->|Conformist| BC3["KBA-BC-003 Verificación"]
    BC3 -->|Customer/Supplier| BC2["KBA-BC-002 Gobierno de Cambios"]
    BC2 -->|Customer/Supplier| BC1
    EXT1["KBA-EXT-001 GitLab"] -->|ACL| BC2
```

## Relaciones

### R1 · KBA-BC-001 → KBA-BC-004
- **Par:** [KBA-BC-001](../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md) ↔ [KBA-BC-004](../bounded-contexts/KBA-BC-004-consulta-navegacion.md).
- **Dirección:** upstream KBA-BC-001; downstream KBA-BC-004.
- **Patrón propuesto:** Conformist. El visor es de solo lectura y no tiene reglas propias, por lo que adopta el modelo de la definición.
- **Alternativas y trade-offs:** (a) Published Language: aísla al visor de cambios del modelo, a costa de un esquema adicional que mantener. (b) ACL: protege el lenguaje del visor, pero este contexto no tiene lenguaje propio que proteger.
- **Estado:** propuesta.

### R2 · KBA-BC-001 → KBA-BC-003
- **Par:** [KBA-BC-001](../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md) ↔ [KBA-BC-003](../bounded-contexts/KBA-BC-003-verificacion-integridad.md).
- **Dirección:** upstream KBA-BC-001; downstream KBA-BC-003.
- **Patrón propuesto:** Conformist. La verificación lee ejemplos, objetivo y medición tal como los declara la definición.
- **Alternativas y trade-offs:** (a) Published Language: desacopla el validador del formato OKF, pero el validador de prueba ya lee OKF directamente. (b) Integrar la verificación en KBA-BC-001: menos fronteras, pero mezcla una regla de integridad con la definición.
- **Estado:** propuesta.

### R3 · KBA-BC-003 → KBA-BC-002
- **Par:** [KBA-BC-003](../bounded-contexts/KBA-BC-003-verificacion-integridad.md) ↔ [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).
- **Dirección:** upstream KBA-BC-003 (veredicto); downstream KBA-BC-002.
- **Patrón propuesto:** Customer/Supplier. El gobierno de cambios es cliente del veredicto y exige antes de abrir el MR a develop que el cambio pase ([DSP-001](../../requirements/scope-packs/DSP-001-kb-analitica-s1.md), dependencias de US-004).
- **Alternativas y trade-offs:** (a) Fusionar KBA-BC-003 en KBA-BC-002: una sola frontera, pero se acopla la verificación al flujo de aprobación. (b) Partnership: coordinación bidireccional, innecesaria porque el flujo es de una dirección.
- **Estado:** propuesta.

### R4 · KBA-BC-002 → KBA-BC-001
- **Par:** [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md) ↔ [KBA-BC-001](../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).
- **Dirección:** upstream KBA-BC-002 (resultado de publicación o retirada); downstream KBA-BC-001. Las definiciones se referencian por identificador en sentido contrario.
- **Patrón propuesto:** Customer/Supplier sobre el resultado de publicación; el identificador de la definición es el único elemento compartido.
- **Alternativas y trade-offs:** (a) Shared Kernel del identificador de definición: simple, pero acopla ambos equipos. (b) Fusionar los dos contextos: elimina la relación, pero junta dos lenguajes distintos (contenido frente a proceso de aprobación).
- **Estado:** propuesta; depende de la decisión de IMD-001 sobre qué concepto lleva los estados (ver [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md)).

### R5 · KBA-EXT-001 → KBA-BC-002
- **Par:** GitLab ↔ [KBA-BC-002](../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).
- **Dirección:** upstream GitLab; downstream KBA-BC-002.
- **Patrón propuesto:** Anticorruption Layer. Evita que los conceptos de GitLab (merge request, protección de ramas) entren en el lenguaje del dominio.
- **Alternativas y trade-offs:** (a) Conformist con GitLab: menos código, pero el dominio queda atado a su modelo. (b) Sin imposición técnica (opción O3 de [ADR-KBA-002](../adrs/ADR-KBA-002-imposicion-aprobacion-gitlab.md)): sin capa, pero sin garantía de la regla BR-002.
- **Estado:** propuesta; la imposición técnica es una decisión pendiente (ADR-KBA-002, Propuesto).

### R6 · KBA-EXT-002 → KBA-BC-001
- **Par:** Repositorios de producto ↔ [KBA-BC-001](../bounded-contexts/KBA-BC-001-catalogo-definiciones-kpi.md).
- **Dirección:** upstream repositorios de producto.
- **Patrón propuesto:** Separate Ways en S1. Las mediciones solo se referencian por enlace; no hay integración ([BR-001](../../business/rules/BR-001.md), [DSP-001](../../requirements/scope-packs/DSP-001-kb-analitica-s1.md), trabajo excluido).
- **Alternativas y trade-offs:** (a) Conformist en S2, cuando se lean mediciones: aceptable si GitLab es estable. (b) ACL en S2: más robusto si cambia la convención de labels (IM-Q3).
- **Estado:** propuesta; revisar al planificar S2.

## Sistemas externos
- **GitLab:** aloja el repositorio central, los merge requests y las aprobaciones. Se encapsula con una ACL en KBA-BC-002. La persistencia de las definiciones en Git no define la frontera de KBA-BC-001.
- **Repositorios de producto:** fuente de mediciones; fuera de S1.

## Riesgos y decisiones pendientes
- La imposición de la aprobación no se verifica con GitLab real (E3 es sintético, merges locales).
- Si IM-Q2 cambia la cardinalidad KPI–medición, puede cambiar R2 y R6.
- Si se decide fusionar KBA-BC-003 en KBA-BC-002, desaparece R3.
- Decisión humana: confirmar o cambiar cada patrón.

## Trazabilidad
Origen: [catálogo de BC](../bounded-contexts/bounded-contexts.md), [descubrimiento](../domain-discovery/domain-discovery.md), [DASP](../solutions/DASP-KBA-S1-solucion.md), [IMD-001](../../business/information-model/IMD-001-kpi-trazable.md), [BSN-001](../../business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md).
