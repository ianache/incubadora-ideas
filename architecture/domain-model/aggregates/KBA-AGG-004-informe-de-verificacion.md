---
type: AGG
id: "KBA-AGG-004"
title: "Aggregate — InformeDeVerificacion"
description: "Resultado de verificar los ejemplos y los enlaces de una definición."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-003"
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
  - id: "BR-003"
    resource: "business/rules/BR-003.md"
    title: "Regla BR-003"
  - id: "US-008"
    resource: "requirements/context-packs/user-stories/RCP-001-US-008.md"
    title: "US-008 Verificar ejemplos"
  - id: "US-009"
    resource: "requirements/context-packs/user-stories/RCP-001-US-009.md"
    title: "US-009 Detectar enlaces rotos"
related: ["KBA-BC-003", "KBA-VO-007"]
---
# Aggregate — InformeDeVerificacion

> Propuesta de diseño para revisión humana (G2). Pertenece a [KBA-BC-003](../../bounded-contexts/KBA-BC-003-verificacion-integridad.md). Un aggregate no es una tabla ni un documento OKF concreto.

## Aggregate Root
`InformeDeVerificacion`, identificado por la definición verificada y la ejecución.

## Entities
No se identifican entidades internas; los hallazgos son valores.

## Value Objects
- [KBA-VO-007](../value-objects/KBA-VO-007-hallazgo-de-verificacion.md)

## Invariantes
- **INV-1:** el informe pasa solo si no tiene hallazgos.
- **INV-2:** un hallazgo de ejemplo contiene el KPI, el ejemplo, el valor calculado y el esperado ([US-008](../../../requirements/context-packs/user-stories/RCP-001-US-008.md) CA-1).
- **INV-3:** un ejemplo coincide cuando el valor calculado es igual al esperado con tolerancia absoluta 1e-6.
- **INV-4:** un conjunto de control sin errores no produce hallazgos ([US-008](../../../requirements/context-packs/user-stories/RCP-001-US-008.md) CA-3).

## Comandos
- `VerificarEjemplos`, `VerificarEnlaces`.

## Eventos emitidos
`VerificacionDeIntegridadRegistrada`. Se especifican en T05.

## Límites transaccionales
Una transacción por informe. El informe es inmutable una vez registrado.

## Notas de modelado
La verificación calcula valores solo sobre datos sintéticos del ejemplo, por lo que no contradice BR-010.

## Preguntas abiertas
1. Canal de reporte del hallazgo (US-008 parcial).
2. H4 solo validada con datos sintéticos.

## Trazabilidad
Fuentes: [US-008](../../../requirements/context-packs/user-stories/RCP-001-US-008.md), [US-009](../../../requirements/context-packs/user-stories/RCP-001-US-009.md), [BR-003](../../../business/rules/BR-003.md). Contexto: [KBA-BC-003](../../bounded-contexts/KBA-BC-003-verificacion-integridad.md).
