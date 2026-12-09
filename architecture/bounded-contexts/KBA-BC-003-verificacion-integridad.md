---
type: BC
id: "KBA-BC-003"
title: "Bounded Context — Verificación de Integridad"
description: "Contexto Supporting que verifica ejemplos y enlaces de las definiciones y emite un informe de verificación."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
product: "KBA"
bounded_context_id: "KBA-BC-003"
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
  - id: "BR-003"
    resource: "business/rules/BR-003.md"
    title: "Regla BR-003"
  - id: "BR-010"
    resource: "business/rules/BR-010.md"
    title: "Regla BR-010"
  - id: "US-008"
    resource: "requirements/context-packs/user-stories/RCP-001-US-008.md"
    title: "US-008 Verificar ejemplos"
  - id: "US-009"
    resource: "requirements/context-packs/user-stories/RCP-001-US-009.md"
    title: "US-009 Detectar enlaces rotos"
  - id: "DASP-KBA-S1"
    resource: "architecture/solutions/DASP-KBA-S1-solucion.md"
    title: "DASP — solución de arquitectura S1"
  - id: "RCP-001"
    resource: "requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md"
    title: "Requirements Context Pack S1"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "DSP-001 — alcance S1"
related: ["KBA-BC-001", "KBA-BC-002"]
---
# Bounded Context — Verificación de Integridad

> Propuesta de frontera para revisión humana (G1). Subdominio D3 del [descubrimiento](../domain-discovery/domain-discovery.md), Supporting. Es una decisión humana abierta si se mantiene separado o se integra en [KBA-BC-002](KBA-BC-002-gobierno-cambios-definiciones.md).

## Responsabilidades y límites
**Dentro:** verificar que cada ejemplo de una definición reproduce su valor esperado ([US-008](../../requirements/context-packs/user-stories/RCP-001-US-008.md)) y que los enlaces a objetivo y medición resuelven ([US-009](../../requirements/context-packs/user-stories/RCP-001-US-009.md), [BR-003](../../business/rules/BR-003.md)), y emitir un informe de verificación.

**Fuera:** corregir definiciones, aprobar o rechazar cambios (lo decide [KBA-BC-002](KBA-BC-002-gobierno-cambios-definiciones.md)) y calcular valores de KPI ([BR-010](../../business/rules/BR-010.md)). El ejemplo se verifica contra datos sintéticos, no contra datos reales.

## Lenguaje ubicuo
- **Ejemplo** y **Coincide**: el valor calculado es igual al esperado con tolerancia absoluta de 1e-6 (decisión de human:ianache, 2026-12-09, según [US-008](../../requirements/context-packs/user-stories/RCP-001-US-008.md)).
- **Hallazgo:** diferencia o enlace roto detectado. Sin TRM.
- **Conjunto de control:** entrada sin errores sembrados que no debe producir hallazgos.
- Fórmulas soportadas por el validador de prueba: media, suma, mediana, porcentaje en plazo y ratio.

## Reglas e invariantes
- [BR-003](../../business/rules/BR-003.md): objetivo y medición declarados deben resolver a documentos existentes.
- Un conjunto de control no produce falsos positivos ([US-008](../../requirements/context-packs/user-stories/RCP-001-US-008.md) CA-3).

## Agregados, entidades y valores
Previstos para T04: agregado `InformeDeVerificacion`; valor `HallazgoDeVerificacion`.

## Eventos de dominio
Previsto para T05: `VerificacionDeIntegridadRegistrada`.

## Relaciones con otros contextos
Se definen en el context map (T03). Hipótesis: lee definiciones de [KBA-BC-001](KBA-BC-001-catalogo-definiciones-kpi.md) sin modificarlas y suministra su veredicto a [KBA-BC-002](KBA-BC-002-gobierno-cambios-definiciones.md).

## Preguntas abiertas
1. ¿Cuál es el canal de reporte del hallazgo? ([DSP-001](../../requirements/scope-packs/DSP-001-kb-analitica-s1.md), US-008 parcial).
2. ¿Se mantiene separado de [KBA-BC-002](KBA-BC-002-gobierno-cambios-definiciones.md)?
3. Evidencia H4 solo sintética: 15 de 15 errores sembrados, sembrados por el mismo equipo que diseñó el validador ([RCP-001](../../requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md) EVD-10).

## Trazabilidad
Origen: [descubrimiento](../domain-discovery/domain-discovery.md) D3. Fuentes: [US-008](../../requirements/context-packs/user-stories/RCP-001-US-008.md), [US-009](../../requirements/context-packs/user-stories/RCP-001-US-009.md), [BR-003](../../business/rules/BR-003.md), [DASP](../solutions/DASP-KBA-S1-solucion.md).
