---
type: CTLG
id: "KBA-CTLG-AGG-001"
title: "Catálogo del modelo táctico — KBA S1"
description: "Índice de los cuatro aggregates y siete value objects propuestos para el incremento S1."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
product: "KBA"
pack: ddd-domain-design
skill: ddd-tactical-model-designer
tags: [ddd, aggregate, catalog]
indexes: AGG
generated:
  by: "ddd-tactical-model-designer/0.10.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (draft)"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "DSP-001 — alcance S1"
related: ["KBA-AGG-001", "KBA-AGG-002", "KBA-AGG-003", "KBA-AGG-004", "KBA-VO-001", "KBA-VO-002", "KBA-VO-003", "KBA-VO-004", "KBA-VO-005", "KBA-VO-006", "KBA-VO-007"]
---
# Catálogo del modelo táctico — KBA S1

> Índice de aggregates y value objects del run `ddd-kb-analitica-s1-20261209`. No repite sus definiciones. Propuesta para G2.

| ID | Aggregate | Bounded Context | Ruta | Entidades/VO |
|---|---|---|---|---|
| KBA-AGG-001 | DefinicionDeKpi | KBA-BC-001 | [KBA-AGG-001-definicion-de-kpi.md](aggregates/KBA-AGG-001-definicion-de-kpi.md) | VO-001, VO-002, VO-003, VO-004 |
| KBA-AGG-002 | ObjetivoDeNegocio | KBA-BC-001 | [KBA-AGG-002-objetivo-de-negocio.md](aggregates/KBA-AGG-002-objetivo-de-negocio.md) | — |
| KBA-AGG-003 | CambioDeDefinicion | KBA-BC-002 | [KBA-AGG-003-cambio-de-definicion.md](aggregates/KBA-AGG-003-cambio-de-definicion.md) | VO-005, VO-006 |
| KBA-AGG-004 | InformeDeVerificacion | KBA-BC-003 | [KBA-AGG-004-informe-de-verificacion.md](aggregates/KBA-AGG-004-informe-de-verificacion.md) | VO-007 |

## Value objects
- [KBA-VO-001](value-objects/KBA-VO-001-referencia-a-objetivo.md) ReferenciaAObjetivo (KBA-BC-001)
- [KBA-VO-002](value-objects/KBA-VO-002-referencia-a-medicion.md) ReferenciaAMedicion (KBA-BC-001)
- [KBA-VO-003](value-objects/KBA-VO-003-sustituto.md) Sustituto (KBA-BC-001)
- [KBA-VO-004](value-objects/KBA-VO-004-ejemplo-verificable.md) EjemploVerificable (KBA-BC-001)
- [KBA-VO-005](value-objects/KBA-VO-005-aprobacion-del-patrocinador.md) AprobacionDelPatrocinador (KBA-BC-002)
- [KBA-VO-006](value-objects/KBA-VO-006-entrada-de-log.md) EntradaDeLog (KBA-BC-002)
- [KBA-VO-007](value-objects/KBA-VO-007-hallazgo-de-verificacion.md) HallazgoDeVerificacion (KBA-BC-003)

## Entidades y modelos de lectura
- No se identifican entidades internas en S1.
- `ArbolObjetivoKpi` de [KBA-BC-004](../bounded-contexts/KBA-BC-004-consulta-navegacion.md) es una proyección de solo lectura derivada de KBA-BC-001; no es un aggregate.
