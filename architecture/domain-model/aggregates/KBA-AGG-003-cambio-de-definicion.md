---
type: AGG
id: "KBA-AGG-003"
title: "Aggregate — CambioDeDefinicion"
description: "Ciclo de un cambio de definición: propuesta, aprobación a release y a main, publicación o cierre sin aprobar."
version: "0.1.1"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-002"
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
  - id: "BR-002"
    resource: "business/rules/BR-002.md"
    title: "Regla BR-002"
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario de publicación de un cambio"
  - id: "US-004"
    resource: "requirements/context-packs/user-stories/RCP-001-US-004.md"
    title: "US-004 Proponer un cambio por MR"
  - id: "US-005"
    resource: "requirements/context-packs/user-stories/RCP-001-US-005.md"
    title: "US-005 Aprobar develop → release → main"
  - id: "US-007"
    resource: "requirements/context-packs/user-stories/RCP-001-US-007.md"
    title: "US-007 Registrar cada cambio en log.md"
  - id: "ADR-KBA-002"
    resource: "architecture/adrs/ADR-KBA-002-imposicion-aprobacion-gitlab.md"
    title: "ADR imposición de aprobación (Propuesto)"
  - id: "ADR-KBA-003"
    resource: "architecture/adrs/ADR-KBA-003-formato-log.md"
    title: "ADR formato de log.md"
related: ["KBA-BC-002", "KBA-VO-005", "KBA-VO-006"]
---
# Aggregate — CambioDeDefinicion

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-002](../../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md). Un aggregate no es una tabla ni un documento OKF concreto.

## Aggregate Root
`CambioDeDefinicion`, identificado por el merge request que lo origina y por el identificador de la definición afectada.

## Entities
No se identifican entidades internas; las aprobaciones y la entrada de log son valores.

## Value Objects
- [KBA-VO-005](../value-objects/KBA-VO-005-aprobacion-del-patrocinador.md)
- [KBA-VO-006](../value-objects/KBA-VO-006-entrada-de-log.md)

## Invariantes
- **INV-1:** todo cambio nace en develop (EN_CAMBIO) ([BR-002](../../../business/rules/BR-002.md)).
- **INV-2:** solo avanza a EN_RELEASE con una `AprobacionDelPatrocinador` para release, y a VIGENTE con otra para main; el aprobador es human:ianache ([BR-002](../../../business/rules/BR-002.md)).
- **INV-3:** el orden es EN_CAMBIO → EN_RELEASE → VIGENTE; no se salta ningún paso (T-DEFINICION-01 a 03).
- **INV-4:** un cambio cerrado sin aprobar es terminal (T-DEFINICION-05; decisión de human:ianache, 2026-12-09).
- **INV-5:** un cambio publicado en main lleva una `EntradaDeLog` ([US-007](../../../requirements/context-packs/user-stories/RCP-001-US-007.md)); formato indefinido.
- Una retirada solo se publica si la definición declara un sustituto (BSN-001, EXC-04); esa comprobación usa datos de otro agregado y se delega al veredicto de verificación.

## Comandos
- `ProponerCambio`, `AprobarParaRelease`, `PublicarEnMain`, `CerrarSinAprobar`, `RegistrarEntradaDeLog`.

## Eventos emitidos
`CambioDeDefinicionPropuesto`, `CambioAprobadoParaRelease`, `CambioPublicadoEnMain`, `CambioCerradoSinAprobar`. Se especifican en T05.

## Límites transaccionales
Una transacción por cambio. La lectura de definiciones y el veredicto de verificación se obtienen por identificador y no se modifican aquí.

## Notas de modelado
IMD-001 pone los estados en la definición; aquí se ponen en el cambio. KBA-BC-001 proyecta VIGENTE y RETIRADA a partir de los eventos. Cambia si el humano decide lo contrario.

## Preguntas abiertas
1. Resuelta el 2026-12-09: sin delegación en S1 (RQ-05 / IM-Q7, INV-2).
2. Resuelta el 2026-12-09: el cierre sin aprobar es terminal (RQ-06 / IM-Q8, INV-4).
3. I-13: formato de la entrada de log (INV-5).

## Trazabilidad
Fuentes: [BR-002](../../../business/rules/BR-002.md), [BSN-001](../../../business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md), [IMD-001](../../../business/information-model/IMD-001-kpi-trazable.md), [US-004](../../../requirements/context-packs/user-stories/RCP-001-US-004.md), [US-005](../../../requirements/context-packs/user-stories/RCP-001-US-005.md), [US-007](../../../requirements/context-packs/user-stories/RCP-001-US-007.md). Contexto: [KBA-BC-002](../../bounded-contexts/KBA-BC-002-gobierno-cambios-definiciones.md).
