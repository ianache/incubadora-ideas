---
type: CTLG
id: "KBA-CTLG-EVT-001"
title: "Catálogo de eventos de dominio — KBA S1"
description: "Índice de los seis eventos de dominio propuestos para el incremento S1."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
product: "KBA"
pack: ddd-domain-design
skill: ddd-domain-event-designer
tags: [ddd, domain-event, catalog]
indexes: EVT
generated:
  by: "ddd-domain-event-designer/0.10.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (draft)"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "DSP-001 — alcance S1"
related: ["KBA-EVT-001", "KBA-EVT-002", "KBA-EVT-003", "KBA-EVT-004", "KBA-EVT-005", "KBA-EVT-006"]
---
# Catálogo de eventos de dominio — KBA S1

> Índice de los EVT del run `ddd-kb-analitica-s1-20261209`. No repite sus definiciones. Propuesta para G2.

| ID | Evento | Bounded Context | Ruta |
|---|---|---|---|
| KBA-EVT-001 | DefinicionDeKpiRetirada | KBA-BC-001 | [KBA-EVT-001-definicion-de-kpi-retirada.md](KBA-EVT-001-definicion-de-kpi-retirada.md) |
| KBA-EVT-002 | CambioDeDefinicionPropuesto | KBA-BC-002 | [KBA-EVT-002-cambio-de-definicion-propuesto.md](KBA-EVT-002-cambio-de-definicion-propuesto.md) |
| KBA-EVT-003 | CambioAprobadoParaRelease | KBA-BC-002 | [KBA-EVT-003-cambio-aprobado-para-release.md](KBA-EVT-003-cambio-aprobado-para-release.md) |
| KBA-EVT-004 | CambioPublicadoEnMain | KBA-BC-002 | [KBA-EVT-004-cambio-publicado-en-main.md](KBA-EVT-004-cambio-publicado-en-main.md) |
| KBA-EVT-005 | CambioCerradoSinAprobar | KBA-BC-002 | [KBA-EVT-005-cambio-cerrado-sin-aprobar.md](KBA-EVT-005-cambio-cerrado-sin-aprobar.md) |
| KBA-EVT-006 | VerificacionDeIntegridadRegistrada | KBA-BC-003 | [KBA-EVT-006-verificacion-de-integridad-registrada.md](KBA-EVT-006-verificacion-de-integridad-registrada.md) |

Todos son domain events internos; ninguno es evento de integración. KBA-BC-004 no produce eventos.
