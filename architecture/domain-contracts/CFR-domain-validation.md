---
type: CFR
id: "KBA-CFR-001"
title: "Revisión de conformidad DDD — KBA S1"
description: "Resultado de validar el contrato de dominio de S1: estructura, consistencia interna, hallazgos y propuesta para G3."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
product: "KBA"
pack: ddd-domain-design
skill: ddd-domain-contract-validator
tags: [ddd, conformance, review]
generated:
  by: "ddd-domain-contract-validator/0.5.0"
  at: "2026-12-09T12:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (draft)"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "DSP-001 — alcance S1"
---
# Revisión de conformidad DDD — KBA S1

> Run `ddd-kb-analitica-s1-20261209`. Revisión estructural y de consistencia interna. No sustituye la revisión semántica humana ni aprueba G3. Contrato: [domain-design-contract.yaml](domain-design-contract.yaml).

## Reglas evaluadas y evidencia
| Regla | Resultado | Evidencia |
|---|---|---|
| Cada AGG, VO y EVT pertenece a un BC existente | Cumple | 4 AGG, 7 VO y 6 EVT con `bounded_context_id` válido |
| Cada EVT tiene un AGG productor | Cumple | `related` de cada EVT incluye un AGG |
| Catálogos completos | Cumple | 4 AGG en el catálogo táctico; 6 EVT en el de eventos; 4 BC en el de contextos |
| IDs únicos | Cumple | 0 duplicados en 26 documentos |
| Enlaces internos resueltos | Cumple | 0 enlaces rotos |
| Relaciones con patrón y contextos válidos | Cumple | 6 relaciones: conformist, customer-supplier, anticorruption-layer y separate-ways; `workflow.py validate-contract` |
| Reglas de negocio cubiertas | Cumple en S1 | BR-001, BR-002, BR-003, BR-004 y BR-010 aparecen en los BC y AGG; BR-005 a BR-009 y BR-011 quedan fuera por pertenecer a S2 |
| Un BC no es un microservicio, un AGG no es una tabla, un EVT de dominio no es de integración | Cumple | `integration_contract_candidates` está vacío; ningún documento define servicios ni tablas |
| Formato OKF y rutas | Cumple | `okf_validate --level profile` y `validate_pathmap` sobre cada documento |

Referencias: [catálogo de BC](../bounded-contexts/bounded-contexts.md), [context map](../context-maps/context-map.md), [modelo táctico](../domain-model/tactical-model.md), [eventos](../domain-events/domain-events.md).

## Hallazgos, fitness y drift
- **H-1 (media):** `KBA-AGG-002` (`ObjetivoDeNegocio`) es un supuesto sin respaldo; probablemente es una referencia a la KB de negocio.
- **H-2 (media):** el estado del ciclo vive en `CambioDeDefinicion` y en IMD-001 vive en la definición. Es una divergencia deliberada con la fuente de negocio, pendiente de confirmar.
- **H-3 (media):** `EntradaDeLog` y la imposición de la aprobación en GitLab dependen de ADR-KBA-003 y ADR-KBA-002, ambos en estado Propuesto.
- **H-4 (baja):** `KBA-EVT-005` (`CambioCerradoSinAprobar`) es una inferencia (T-DEFINICION-05). La decisión HIL de Q-ACP-02 la respalda, pero no se ha aplicado a la KB (HIL 2 pendiente).
- **H-5 (baja):** los BC, AGG, VO y EVT individuales siguen en `draft` tras G1 y G2 porque el script de gates solo promueve los archivos declarados en el plan. Los de G1 y G2 con evidencia son los catálogos, el context map y el descubrimiento.
- **H-6 (baja):** no existe verificación de drift contra código: es greenfield y no hay implementación.
- Las decisiones HIL de IM-Q2, RQ-05, RQ-06, IM-Q4, D2 y D3 coinciden con lo modelado y no generan drift.

## Riesgos y propuesta de gate
- **Riesgos:** DSP-001 en DRAFT con 11 fuentes en draft (aceptado en G0); preguntas abiertas listadas en el contrato; el contrato valida estructura, no semántica.
- **Propuesta:** G3 READY con condiciones. Una persona debe decidir H-1, H-2 y H-3 antes de aprobar el contrato. No se declara el contrato `APPROVED`.
