---
type: ASR
id: "KBA-ASR-003"
title: "ASR — El visor no calcula valores de KPI"
description: "Escenario de calidad: el visor de S1 no muestra valores calculados de KPI. Es una restricción de negocio, no una medida de rendimiento."
version: "0.1.0"
status: stable
owner: "team:architecture"
classification: internal
tags: [architecture, asr, restriccion, calidad]
product: "KBA"
pack: architecture-design
skill: architecture-asr-and-solution-designer
generated:
  by: "architecture-asr-and-solution-designer/0.3.0"
  at: "2026-12-09T00:10:00-05:00"
sources:
  - id: "BR-010"
    resource: "business/rules/BR-010.md"
    title: "S1 no calcula valores de KPI"
  - id: "US-003"
    resource: "requirements/context-packs/user-stories/RCP-001-US-003.md"
    title: "User Story US-003 (stable)"
related: ["KBA-C4-CTX-001", "BR-010", "RCP-001-US-003"]
---

# ASR — El visor no calcula valores de KPI

## Estímulo
Un Business User abre el visor de solo lectura.

## Respuesta
El visor muestra definiciones, objetivos y mediciones, sin valores calculados.

## Medida
- 0 valores de KPI calculados en el visor (verificable por inspección de la salida).

## Estado y clasificación
- **FACT:** BR-010 prohíbe el cálculo en S1.
- **UNKNOWN:** cómo se verifica automáticamente la ausencia de cálculo; no hay prueba definida.
