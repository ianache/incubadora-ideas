---
type: ASR
id: "KBA-ASR-002"
title: "ASR — Localización de la definición, objetivo y medición de un KPI"
description: "Escenario de calidad: un BI Analyst localiza definición, objetivo y medición de un KPI en poco tiempo. La medida es una hipótesis (H1) no validada."
version: "0.1.0"
status: stable
owner: "team:architecture"
classification: internal
tags: [architecture, asr, usabilidad, calidad]
product: "KBA"
pack: architecture-design
skill: architecture-asr-and-solution-designer
generated:
  by: "architecture-asr-and-solution-designer/0.3.0"
  at: "2026-12-09T00:10:00-05:00"
sources:
  - id: "EXP"
    resource: "design/ideation/kb-analitica-okf-20261206/experiment-plan.md"
    title: "Plan de experimentos E0–E4 (0.1.1)"
  - id: "US-001"
    resource: "requirements/context-packs/user-stories/RCP-001-US-001.md"
    title: "User Story US-001 (stable)"
related: ["KBA-C4-CTX-001", "RCP-001-US-001", "RCP-001-US-002"]
---

# ASR — Localización de la definición de un KPI

## Estímulo
Un BI Analyst necesita definición, objetivo y medición de un KPI.

## Entorno
Repositorio central con definiciones OKF y visor de solo lectura.

## Respuesta
El sistema muestra la definición con sus enlaces a objetivo y medición resueltos.

## Medida (propuesta, no validada)
- Al menos el 80 % de los BI Analysts localiza los tres datos en menos de 2 minutos.
- Requiere E0 (línea base de búsqueda sin el sistema) antes de medir E1.

## Estado y clasificación
- **HYPOTHESIS (H1):** no ejecutada. E0 y E1 no tienen participantes (RQ-02).
- **ASSUMPTION:** el umbral del 80 % y los 2 minutos son propuestas de diseño confirmadas por human:ianache (RQ-01, 2026-12-08).
- **UNKNOWN:** línea base real de búsqueda.

## Riesgos y preguntas abiertas
- Muestra pequeña (5 personas): resultado orientativo.
- Sin línea base, no se puede afirmar mejora frente al estado actual.
