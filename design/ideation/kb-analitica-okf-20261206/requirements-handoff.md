---
type: SOL
ideation_stage: handoff
id: "KBA-SOL-006"
title: "Handoff a requirements engineering: KB de KPI, incremento S1"
description: "Propuesta SOL en borrador que transfiere el concepto S1 (definiciones OKF versionadas, visor de solo lectura, gobierno por MR, ejemplos verificables) a requirements engineering, con hipótesis no ejecutadas, preguntas abiertas y decisiones humanas declaradas. No contiene historias de usuario ni reglas de negocio validadas."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [ideation, innovation, kpi, okf, handoff]
product: "KBA"
pack: solution-ideation
skill: innovation-requirements-handoff
generated:
  by: "innovation-requirements-handoff/0.1.0"
  at: "2026-12-08T16:00:00-05:00"
sources:
  - resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    note: "Contrato de handoff YAML con hipótesis, preguntas, restricciones y decisiones humanas."
  - resource: "design/ideation/kb-analitica-okf-20261206/solution-concepts.md"
    note: "Opciones S1–S4 y selección de S1 (G4 aprobado con condiciones)."
  - resource: "design/ideation/kb-analitica-okf-20261206/experiment-plan.md"
    note: "Plan de experimentos E0–E4, todos not-tested (G5 aprobado con condiciones)."
related:
  - "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
  - "design/ideation/kb-analitica-okf-20261206/solution-concepts.md"
  - "design/ideation/kb-analitica-okf-20261206/experiment-plan.md"
---
# Handoff a requirements engineering

## Justificación de creación original y fuentes
Este documento resume el trabajo de ideación de T01 a T05 para transferirlo a `requirements-engineering`. No aporta conceptos nuevos. Todas las fuentes están en `handoff.yaml` y en los documentos de `design/ideation/kb-analitica-okf-20261206/`.

## Contexto y problema
- Problema (P1–P5, G2): objetivos, métricas y KPI sin vínculo verificable; definiciones que cambian sin trazabilidad; elección de gráfico sin regla; esfuerzo por horas sin semántica probada.
- Hipótesis de problema **no medidas**: no hay baseline (E0 pendiente).
- Alcance: OKF v0.3 con STD-OKF-001 v0.4.0-stable como gobierno; sin fuentes reales; visor en Node.js/JavaScript; audiencia BI Analysts y Business Users.

## Concepto seleccionado y propuesta de valor
- **S1 (selección humana en G4):** definiciones de KPI como documentos OKF versionados en un repositorio Git central, con visor de solo lectura del árbol objetivo → métrica → KPI → medición, gobierno de cambios por MR y ejemplos verificables.
- Componentes: C01, C02, C05, C10.
- Beneficiarios: BI Analysts (localizar definición y objetivo) y Business Users (saber a qué objetivo responde un indicador).
- Diferenciador: una definición única y versionada; las mediciones de los repos de producto quedan fuera del incremento.

## Opciones no seleccionadas y motivos
- **S2** (S1 con mediciones desde GitLab a DuckDB): no seleccionada en este incremento; requiere revisar la restricción de acceso y verificar la consulta de GitLab.
- **S3** (fichas sin tablero con dominio SLA): no incluida; depende de aceptación de fichas en lugar de tableros.
- **S4** (solo definiciones): línea base; no resuelve P3.
- **C06** (definiciones en repos de producto): descartada por decisión humana; sustituida por el repo central.
- **Base central de KPI** (mediciones): descartada; el repo central guarda definiciones, no mediciones.

## Supuestos, incertidumbres y riesgos
- **Ninguna hipótesis está validada.** H1–H4 están en `not-tested`; `experiment_results` está vacío.
- Umbrales y tamaños de muestra de E1–E4 son propuestas de diseño.
- Muestras pequeñas: los resultados serán orientativos.
- Riesgo de gobierno: el único aprobador de `release` y `main` es `human:ianache`; no hay revisión de pares en esas ramas.
- Riesgo de dominio: S1 no ingiere datos; no prueba la genericidad con datos reales.
- Requisitos no especificados: accesibilidad del visor, seguridad del repo central y del visor, operación del MR y del `log.md`. Quedan para requirements engineering.

## Hipótesis para requirements engineering
| ID | Hipótesis | Estado | Experimento |
|---|---|---|---|
| H1 | ≥80 % localiza definición, objetivo y medición en <2 min | not-tested | E1 (requiere E0) |
| H2 | ≥4 de 5 Business Users identifican el objetivo en el visor | not-tested | E2 |
| H3 | 3 de 3 cambios de prueba completan el flujo de ramas | not-tested | E3 |
| H4 | 100 % de errores sembrados detectados por ejemplos | not-tested | E4 |

Los requisitos que dependan de H1–H4 deben tratarse como **no validados** hasta que existan resultados ejecutados.

## Preguntas abiertas para requirements engineering
- Confirmar umbrales y tamaños de muestra de E1–E4.
- Reclutar participantes para E0–E2 con consentimiento.
- Elegir el repositorio de prueba para E3.
- Definir el criterio para pasar de S1 a S2 y la restricción de acceso a DuckDB.
- Verificar la combinación de valor negativo y fecha en `/spend`, si se elige S2.

## Restricciones
- Sin fuentes de datos reales (G0).
- Visualización en Node.js/JavaScript (G0).
- Repositorio Git central de definiciones; repos de producto solo como fuentes de medición.
- Git-flow: `develop` abierto a colaboradores; `release` y `main` solo `human:ianache`.
- Sin mediciones de KPI en S1.

## Decisiones humanas declaradas
- G1, G2, G3, G5: aprobados con condiciones (ver `handoff.yaml`).
- G4: aprobado con condiciones; selección de S1.
- G6: aprobado con condiciones por `human:ianache` (declaración, no autenticada). Condiciones en `gates/G6/decision-note.md` del run.
- Todas las identidades son declaraciones, no autenticación.

## Evidencias y decisiones
- No se declara ninguna validación con usuarios ni con datos.
- No hay User Stories ni Business Rules validadas en este handoff. El receptor reconstruye el Requirement Context Pack.
- G6 aprobado con condiciones por `human:ianache`. Este documento no aprueba por sí mismo nada que requirements engineering no haya revisado.

## Handoff y trazabilidad
- Trazabilidad: G0 → O1–O5 (G1) → P1–P5 (G2) → C01–C11 (G3) → S1–S4 (G4) → H1–H4 y E0–E4 (G5) → este handoff (G6).
- Destino: `af-requirements-orchestrator`, según `handoff.yaml`. Su `af-evidence-context-designer` construye el RCP.
- Este handoff no afirma que requirements engineering haya aceptado nada.
