---
type: IMP
id: "IMP-KBA-S1-001"
title: "Análisis de impacto funcional — KB de KPI trazable, incremento S1"
description: "Superficie de cambio del incremento S1 sobre artefactos gobernados existentes (ideación, negocio, requisitos y experimentos), con grado de certeza por impacto. No analiza código de producto: no existe código de producto para S1."
version: "0.1.1"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [requirements, impacto, kpi, kba]
product: "KBA"
pack: requirements-engineering
skill: af-functional-impact-mapper
generated:
  by: "af-functional-impact-mapper/0.4.0"
  at: "2026-12-08T23:45:00-05:00"
sources:
  - id: "RCP-001"
    resource: "requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md"
    title: "Requirements Context Pack S1 (stable)"
  - id: "RH"
    resource: "design/ideation/kb-analitica-okf-20261206/requirements-handoff.md"
    title: "Handoff a requirements engineering (stable)"
  - id: "EXP"
    resource: "design/ideation/kb-analitica-okf-20261206/experiment-plan.md"
    title: "Plan de experimentos E0–E4 (0.1.1)"
  - id: "HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff de ideación"
  - id: "IMD-001"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información IMD-001 (stable)"
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario BSN-001 (stable)"
  - id: "README-EXP"
    resource: "codebase/analitica-okf/README.md"
    title: "README de experimentos"
related: ["RCP-001", "RCP-001-US-001", "RCP-001-US-009", "BSN-001", "IMD-001"]
---

# Análisis de impacto funcional — KB de KPI trazable, S1

## Alcance del cambio
- Incremento S1: definiciones OKF por KPI (C01), árbol objetivo → KPI de solo lectura (C02), gobierno por MR en git-flow (C05) y ejemplos verificables (C10) ([RCP-001]).
- Escenario greenfield: no hay código de producto que analizar. El impacto recae sobre artefactos gobernados ya existentes y sobre las historias de RCP-001.
- Exclusiones: S2, S3, S4, C03, C04, C07, C08, C09 y C11, y las historias de horas (BR-005 a BR-008, BR-011) ([RCP-001], G-11).

## Superficie afectada

Certeza: **confirmado** = verificado en el repositorio; **inferido** = deducido de la estructura; **hipotético** = depende de una decisión pendiente.

| ID | Artefacto | Estado | Impacto | Certeza |
|---|---|---|---|---|
| I-01 | RCP-001 (stable), G-06 y preguntas RQ-01 y RQ-03 | stable | Dice que los umbrales y el repositorio de prueba están abiertos; las decisiones de RQ-01 y RQ-03 lo contradicen. Cambiarlo reabre G1 | confirmado. **Resuelto 2026-12-09** (RCP-001 0.1.1) |
| I-02 | requirements-handoff.md (stable), líneas 72 y 74 | stable | Preguntas abiertas de umbrales y repositorio de prueba ya decididas | confirmado. **Resuelto 2026-12-09** |
| I-03 | handoff.yaml (ideación), línea 39 y `experiment_results: []` | no gobernado por OKF | Repite la pregunta de umbrales y declara vacíos los resultados de E3 y E4, ejecutados en sintético | confirmado. **Resuelto 2026-12-09** |
| I-04 | experiment-plan.md, línea 32 | draft (0.1.1) | "Ningún resultado existe todavía" contradice E3 y E4 ejecutados. Contradicción C-01 | confirmado. **Resuelto 2026-12-09** |
| I-05 | US-004 y US-008 (stable desde G3) | stable | Cambios de DoR ya aplicados (0.1.1). Cualquier edición reabre G3 | confirmado |
| I-06 | US-005 (stable) | stable | Su CA-3 y CA-4 dependen de RQ-05 / IM-Q7 y de IM-Q8 / RQ-06. Si se delega la aprobación, cambian el actor de BSN-001 pasos 3 y 4 y el T-DEFINICION-02 de IMD-001. RQ-05 resuelta el 2026-12-09: sin delegación en S1, por lo que esos artefactos no cambian | confirmado (decisión humana); pendiente el mecanismo de imposición |
| I-07 | IMD-001 (stable), T-DEFINICION-05 y R-15 | stable | Las inferencias se aceptan o rechazan según RQ-06. Un descarte nuevo cambia el modelo. RQ-06 resuelta el 2026-12-09: el MR cerrado sin aprobar es terminal y se descarta | confirmado (decisión humana); efecto sobre IMD-001 no re-verificado |
| I-08 | BSN-001 (stable), pasos 3, 4 y EXC-03 | stable | Mismo efecto que I-06 e I-07 | confirmado (decisión humana); efecto no re-verificado |
| I-09 | BCP-001 (stable), BRISK-02 e IM-Q7 | stable | La delegación cambia el riesgo BRISK-02 y su estado | hipotético |
| I-10 | codebase/analitica-okf/experiments/e3_gobierno_mr.py y results/e3.json | código y resultados | Fuente de US-004, US-006 y US-007. Los merges son locales, sin MR de GitLab | confirmado |
| I-11 | codebase/analitica-okf/experiments/e4_ejemplos_verificables.py y results/e4.json | código y resultados | Fuente de US-008 y US-009 | confirmado |
| I-12 | codebase/analitica-okf/tools/okf_check.py | herramienta | Implementa las fórmulas de US-008. Su cobertura de fórmulas es la de E4 | confirmado |
| I-13 | Registro log.md de la KB de requisitos | no existe | US-007 depende de un log.md cuyo formato no está definido. La KB de experimentos sí tiene uno (codebase/analitica-okf/kb-central/log.md) | confirmado para la existencia; hipotético para el formato |
| I-14 | Lectura de GitLab y horas por colaborador (S2) | fuera de alcance | BR-005 a BR-008 y BR-011, BCAP-002 y DuckDB. Sin impacto en S1 | hipotético (depende de decidir S2) |

## Riesgos y dependencias
- **R-01:** reabrir G1 o G3 para corregir I-01, I-02 y I-05 bloquea las tareas dependientes hasta reaprobar.
- **R-02:** la contradicción I-04 deja la ideación con datos inconsistentes sobre H3 y H4 si no se corrige.
- **R-03:** US-005 y US-007 siguen bloqueadas (G4), por lo que S1 no tiene gobierno de aprobación completo hasta RQ-05, RQ-06 y el formato de log.md.
- **R-04:** I-12 y I-11 validan con datos sintéticos y errores sembrados por el mismo equipo. No prueban comportamiento con datos reales.

## Trazabilidad y decisiones
- Decisiones humanas aplicadas: RQ-01 (umbrales confirmados), RQ-03 (merges locales) ([kb-quality run KBQ-RCP-001-QR-2026-12-08]).
- Decisiones humanas aplicadas el 2026-12-09 (human:ianache, run KBQ-ACP-001-QR-2026-12-09): RQ-05 / IM-Q7 (sin delegación de la aprobación de release y main en S1), RQ-06 / IM-Q8 (MR cerrado sin aprobar es terminal y se descarta) e IM-Q2 (1 objetivo y 1 medición por KPI).
- Contradicciones I-01 a I-04: corregidas el 2026-12-09 en los documentos fuente (RCP-001 0.1.1, requirements-handoff.md, handoff.yaml, experiment-plan.md). Esta versión del IMP solo registra el estado; no se re-verificó el contenido de cada fuente.
- Pendientes: RQ-02 y RQ-04 ([kb-quality run]); I-13 (formato de log.md) y BOQ-03.
- Impactos aceptados para S1: I-10 y I-11 como evidencia; I-06 a I-08 con decisión humana aplicada; I-09 e I-14 quedan fuera del incremento hasta su decisión.
- Cambios de I-01 a I-04 aplicados el 2026-12-09 (ver arriba).
