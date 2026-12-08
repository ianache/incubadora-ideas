---
type: ASR
id: "KBA-ASR-001"
title: "ASR — Integridad del gobierno de cambios de definiciones de KPI"
description: "Escenario de calidad: ningún cambio de definición llega a main sin validación y aprobación registradas. Medida propuesta, basada en E3 y E4 sobre datos sintéticos."
version: "0.1.0"
status: stable
owner: "team:architecture"
classification: internal
tags: [architecture, asr, gobierno, calidad]
product: "KBA"
pack: architecture-design
skill: architecture-asr-and-solution-designer
generated:
  by: "architecture-asr-and-solution-designer/0.3.0"
  at: "2026-12-09T00:10:00-05:00"
sources:
  - id: "BR-002"
    resource: "business/rules/BR-002.md"
    title: "Cambios de definición por merge request en git-flow"
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario BSN-001 (stable)"
  - id: "E3"
    resource: "codebase/analitica-okf/results/e3.json"
    title: "Resultado E3 (sintético, merges locales)"
  - id: "E4"
    resource: "codebase/analitica-okf/results/e4.json"
    title: "Resultado E4 (sintético, errores sembrados)"
related: ["KBA-C4-CTX-001", "BR-002", "BSN-001"]
---

# ASR — Integridad del gobierno de cambios

## Estímulo
Un BI Analyst propone un cambio de definición por merge request a develop.

## Entorno
Operación normal del repositorio central, con git-flow y validador de ejemplos.

## Respuesta
El cambio pasa validación de ejemplos y enlaces, y solo llega a main tras aprobación de release y main por el patrocinador.

## Medida
- 100 % de los cambios en main con validación pasada y aprobación registrada.
- Hoy: 3 de 3 cambios de prueba completan el flujo con merges locales (E3, FACT sintético).
- Hoy: 15 de 15 errores sembrados detectados por el validador (E4, FACT sintético).

## Estado y clasificación
- **FACT (sintético):** E3 y E4 se ejecutaron sobre datos sintéticos y con merges locales.
- **INFERENCE:** la imposición técnica de la aprobación no está verificada; E3 registra que la regla no se impone (README-EXP, línea 41).
- **UNKNOWN:** delegación de aprobación (RQ-05 / IM-Q7); MR cerrado sin aprobar (RQ-06 / IM-Q8).
- **Propuesta:** la medida del 100 % requiere verificación con MR reales de GitLab; no está validada.

## Riesgos y preguntas abiertas
- Un único aprobador (BRISK-02) puede ser cuello de botella.
- Sin protección de ramas en GitLab, la medida depende de la disciplina del equipo.
