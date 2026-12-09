---
type: CTLG
id: "KBA-CTLG-BC-001"
title: "Catálogo de bounded contexts — KBA S1"
description: "Índice de los cuatro bounded contexts propuestos para el incremento S1."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
product: "KBA"
pack: ddd-domain-design
skill: ddd-bounded-context-designer
tags: [ddd, bounded-context, kba]
indexes: BC
generated:
  by: "ddd-bounded-context-designer/0.5.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (draft)"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "DSP-001 — alcance S1"
related: ["KBA-BC-001", "KBA-BC-002", "KBA-BC-003", "KBA-BC-004"]
---
# Catálogo de bounded contexts — KBA S1

> Índice de los BC del run `ddd-kb-analitica-s1-20261209`. No repite sus definiciones. Propuesta para G1.

| ID | Nombre | Ruta | Estado |
|---|---|---|---|
| KBA-BC-001 | Catálogo de Definiciones de KPI | [KBA-BC-001-catalogo-definiciones-kpi.md](KBA-BC-001-catalogo-definiciones-kpi.md) | draft |
| KBA-BC-002 | Gobierno de Cambios de Definiciones | [KBA-BC-002-gobierno-cambios-definiciones.md](KBA-BC-002-gobierno-cambios-definiciones.md) | draft |
| KBA-BC-003 | Verificación de Integridad | [KBA-BC-003-verificacion-integridad.md](KBA-BC-003-verificacion-integridad.md) | draft |
| KBA-BC-004 | Consulta y Navegación | [KBA-BC-004-consulta-navegacion.md](KBA-BC-004-consulta-navegacion.md) | draft |

## Clasificación propuesta (decisión humana pendiente)
- KBA-BC-001: Core (propuesto).
- KBA-BC-002: Core (propuesto).
- KBA-BC-003: Supporting (propuesto).
- KBA-BC-004: Supporting (propuesto).

## Fuera de los BC
GitLab y los repositorios de producto (mediciones, S2) son sistemas externos y se tratan en el context map (T03). Origen: [descubrimiento](../domain-discovery/domain-discovery.md).
