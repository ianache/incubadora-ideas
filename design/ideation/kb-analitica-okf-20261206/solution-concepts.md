---
type: SOL
ideation_stage: concept
id: "KBA-SOL-004"
title: "Conceptos de solución: KB de KPI con repo central de definiciones y mediciones por repo"
description: "Cuatro opciones de solución comparables que agrupan C01–C11, con concept cards, storyboard, blueprint ligero, mapa de capacidades y comparación. No se selecciona ninguna; la selección es decisión humana en G4."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [ideation, innovation, kpi, okf, concept]
product: "KBA"
pack: solution-ideation
skill: solution-concept-architect
generated:
  by: "solution-concept-architect/0.1.0"
  at: "2026-12-08T14:00:00-05:00"
sources:
  - resource: "design/ideation/kb-analitica-okf-20261206/concept-portfolio.md"
    note: "Portafolio C01–C11 (T03, G3 aprobado con condiciones) y decisiones posteriores: repo central de definiciones, mediciones por repo, DuckDB local, git-flow."
  - resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    note: "Encuadre P1–P5 (T02, G2 aprobado con condiciones)."
  - resource: ".iap_kbm/solution-ideation/runs/kb-analitica-okf-20261206/gates/G3/decision-note.md"
    note: "Condiciones de G3."
related:
  - "design/ideation/kb-analitica-okf-20261206/concept-portfolio.md"
  - "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
---
# Conceptos de solución

## Justificación de creación original y fuentes
Las opciones agrupan conceptos del portafolio (C01–C11) de la misma `concept-portfolio.md`. No introducen conceptos nuevos. Todo lo que aquí se afirma sobre coste, riesgo y encaje es **hipótesis de diseño**, no medido.

## Contexto y problema
- Problema (P1–P5, G2): objetivos, métricas y KPI no vinculados de forma verificable; definiciones que cambian sin trazabilidad; elección de gráfico sin regla; horas de esfuerzo sin semántica probada.
- Restricciones vigentes: repo Git central de definiciones (OKF v0.3, git-flow `develop` → `release` → `main`, aprobación de `release` y `main` solo por `human:ianache`); repos GitLab de producto como fuentes de mediciones; DuckDB local en MVP (solo en laptop de `human:ianache`); Node.js/JavaScript para visualización; sin fuentes reales en este run.

## Opciones de solución

### S1. Definiciones versionadas y visor de solo lectura
Agrupa **C01, C02, C05, C10**.
- Definiciones KPI como documentos OKF en el repo central, con `index.md` y `log.md`.
- Gobierno de cambios por MR en git-flow (C05).
- Ejemplos verificables de cada KPI en integración continua (C10).
- Visor Node.js de solo lectura que muestra el árbol objetivo → métrica → KPI → medición (C02).
- No ingiere mediciones: el KPI se describe, no se calcula.

### S2. S1 más mediciones desde GitLab
Agrupa **S1 + C07, C09, C11**.
- Proceso periódico que extrae horas de cada repo a DuckDB local (C11).
- Mapeo declarativo de labels y milestones a métricas Scrum (C07).
- Esfuerzo agregado por equipo por defecto; desglose individual solo por decisión humana (C09).
- El KPI se calcula combinando una definición del repo central con mediciones por repo.

### S3. Fichas de KPI sin tablero, con dominio de soporte
Agrupa **C03, C04, C08, C10**.
- La ficha de KPI se renderiza desde el documento, sin construir tableros (C04).
- Cada KPI declara su naturaleza y solo admite los gráficos de esa naturaleza (C03).
- Prueba el modelo con el dominio de soporte con SLA (C08).
- No incluye extracción de mediciones; el dominio SLA se describe sin fuente real.

### S4. Mínimo: solo definiciones
Agrupa **C01, C05**.
- Documentos OKF y gobierno de cambios en el repo central, sin aplicación.
- Coste más bajo; no resuelve P3 (elección de gráfico) ni la visualización.
- Es la línea base para comparar las demás opciones.

## Concept cards

| Opción | Propuesta de valor | Beneficiario principal | Diferenciador | Riesgo principal |
|---|---|---|---|---|
| S1 | Cada KPI tiene definición, objetivo y versión trazables | BI Analyst | Definiciones únicas y versionadas | Sin mediciones, el KPI no tiene valor numérico |
| S2 | KPI calculados sobre mediciones reales por repo | BI Analyst y Business User | Medición por producto sin base central | Privacidad de horas por colaborador (DuckDB) |
| S3 | Ficha de KPI legible sin construir tableros | Business User | Visualización elegida por la naturaleza del indicador | Sin fuente de datos, solo se muestran ejemplos |
| S4 | Definiciones con gobierno, coste mínimo | Equipo BI | Sin software nuevo | No resuelve P3 ni visualización |

## Storyboard (escenario de referencia: lead time de un producto Scrum)
1. El BI Analyst busca "lead time" en el visor (S1, S2) o en la ficha (S3).
2. El visor muestra la definición vigente, el objetivo al que responde y su visualización recomendada.
3. El analista pide el valor para el repo del producto X. En S2, el valor se calcula sobre la medición de ese repo en DuckDB; en S1 y S4 no hay valor.
4. El Business User consulta la misma ficha. Ve el objetivo y si está en meta.
5. Si la definición cambia, el equipo BI abre un MR en `develop`; `release` y `main` la aprueba `human:ianache`. El histórico queda en `log.md`.

## Service blueprint ligero

| Fase | Frontstage (usuario) | Backstage (equipo) | Soporte (sistemas) |
|---|---|---|---|
| Consulta de KPI | BI Analyst consulta la definición | — | Visor Node.js o ficha |
| Cálculo | BI Analyst pide valor por repo | — | DuckDB con mediciones (S2) |
| Extracción | — | Proceso periódico (S2) | API de GitLab, notas de `/spend` |
| Cambio de definición | — | MR en `develop`, aprobación en `release` y `main` | Repo Git central |
| Verificación | — | Ejemplos de C10 en integración continua | Repo central |

## Mapa de capacidades
- **Gestión de definiciones:** documentos OKF, `index.md`, `log.md`, `superseded_by`. Usada por S1, S2, S3, S4.
- **Gobierno de cambios:** git-flow con aprobación. Usada por S1, S2, S4.
- **Extracción de mediciones:** proceso periódico por repo a DuckDB. Solo S2.
- **Cálculo de KPI:** combina definición y medición. Solo S2.
- **Visualización:** visor de árbol (S1, S2) o fichas por naturaleza del indicador (S3).
- **Validación de ejemplos:** C10 en integración continua. S1, S2, S3.

## Comparación de opciones (hipótesis de diseño, no medidas)

| Criterio | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cubre P1 (trazabilidad objetivo–KPI) | Sí | Sí | Parcial | Parcial |
| Cubre P2 (versión de definiciones) | Sí | Sí | Sí | Sí |
| Cubre P3 (elección de gráfico) | No | No | Sí | No |
| Produce valores numéricos de KPI | No | Sí | No | No |
| Riesgo de privacidad | Bajo | Medio (horas por colaborador) | Bajo | Bajo |
| Coste de construcción | Bajo–medio | Medio–alto | Medio | Bajo |
| Prueba la genericidad (dos dominios) | Parcial | Sí | Sí (SLA) | No |
| Dependencia de fuentes reales | No | Sí | No | No |
| Reversibilidad | Alta | Media (DuckDB y extracción) | Alta | Alta |

## Alternativas descartadas en G4
- **S2 sin privacidad definida:** descartada como forma de avanzar sin la condición de G3 (acceso al DuckDB).
- **Visor completo con edición en la aplicación:** descartado; contradice el gobierno por MR en git-flow.

## Recomendación (no es selección)
Para un primer incremento, el skill sugiere **S1** y después **S2**. S1 entrega valor de gobierno y trazabilidad sin fuentes reales y con riesgo bajo. S2 solo tiene sentido si la condición de privacidad de G3 se mantiene para el MVP. La decisión es humana.

## Supuestos, incertidumbres y riesgos
- Ninguna opción está validada con usuarios ni con datos.
- Coste y reversibilidad son estimaciones cualitativas.
- S2 depende de qué consulta de GitLab devuelva el detalle de horas, no verificado.
- S3 depende de que el negocio acepte fichas en lugar de tableros.

## Selección humana (G4)
- **Opción seleccionada para el primer incremento: S1** (definiciones versionadas y visor de solo lectura), por `human:ianache`.
- S2, S3 y S4 quedan como opciones posteriores, no descartadas. S2 requerirá revisar la restricción de acceso a DuckDB y la consulta de GitLab antes de elegirla.
- Efecto: S1 no ingiere mediciones ni usa DuckDB, así que la condición de privacidad de horas no aplica a este incremento.
- Alcance que T05 debe experimentar: C01, C02, C05, C10 (definiciones OKF, visor de árbol, gobierno por MR, ejemplos verificables). C03, C04 y C08 quedan fuera de este incremento.

## Preguntas para el humano
- Ninguna pendiente para este incremento. Las preguntas sobre S2 se reabrirán si se elige después.

## Evidencias y decisiones
- No se declara ninguna validación con usuarios ni con datos.
- G4 aprobado con condiciones por `human:ianache`, tras seleccionar S1 (declaración, no autenticada). Condiciones en `gates/G4/decision-note.md` del run. Este documento no aprueba nada por sí mismo.

## Handoff y trazabilidad
- Trazabilidad: C01–C11 (G3) → S1–S4 (G4) → T05 (`innovation-experiment-designer`, G5: experimentos para la opción seleccionada).
- Preguntas abiertas alimentan T05.
