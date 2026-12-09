---
type: SOL
ideation_stage: experiment
id: "KBA-SOL-005"
title: "Plan de experimentos: validación de S1 (definiciones versionadas y visor de solo lectura)"
description: "Experimentos de bajo coste y falsables para el primer incremento S1 (C01, C02, C05, C10). Ningún experimento está ejecutado; todos están en estado not-tested. Sin datos reales ni resultados inventados."
version: "0.1.1"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [ideation, innovation, kpi, okf, experiment]
product: "KBA"
pack: solution-ideation
skill: innovation-experiment-designer
generated:
  by: "innovation-experiment-designer/0.1.0"
  at: "2026-12-08T15:00:00-05:00"
sources:
  - resource: "design/ideation/kb-analitica-okf-20261206/solution-concepts.md"
    note: "Opciones S1–S4 y selección de S1 (T04, G4 aprobado con condiciones)."
  - resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    note: "Problemas P1–P5 (T02, G2 aprobado con condiciones)."
  - resource: ".iap_kbm/solution-ideation/runs/kb-analitica-okf-20261206/gates/G4/decision-note.md"
    note: "Condiciones de G4 y alcance del incremento."
related:
  - "design/ideation/kb-analitica-okf-20261206/solution-concepts.md"
  - "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
---
# Plan de experimentos (S1)

## Justificación de creación original y fuentes
Diseño de validación para el incremento S1 de `solution-concepts.md`. E3 y E4 se ejecutaron en sintético (ver resultados por experimento); E0–E2 no se han ejecutado y H1–H2 siguen en **not-tested**. Las cifras de umbral fueron confirmadas por human:ianache el 2026-12-08 como criterio de paso (RQ-01).

## Alcance y restricciones
- Alcance: C01 (definiciones OKF), C02 (visor de árbol), C05 (gobierno por MR), C10 (ejemplos verificables). Excluidos: C03, C04, C07, C08, C09, C11 y DuckDB.
- Sin fuentes de datos reales (G0). Los ejemplos usan datos sintéticos o dominios ilustrativos (Scrum, SLA de soporte).
- Sin mediciones en S1: ningún experimento debe suponer valores numéricos de KPI.
- Participantes: BI Analysts y Business Users, con consentimiento informado. No se usan datos personales reales.

## Matriz deseabilidad / viabilidad / factibilidad (hipótesis)

| Dimensión | Pregunta | Estado | Evidencia que la cerraría |
|---|---|---|---|
| Deseabilidad | ¿Los BI Analysts necesitan encontrar definición y objetivo de un KPI sin preguntar? | Hipótesis (P1) | E1 y E0 |
| Deseabilidad | ¿Los Business Users entienden a qué objetivo responde un KPI en el visor? | Hipótesis | E2 |
| Viabilidad | ¿El equipo BI acepta gobernar cambios por MR en git-flow? | Hipótesis | E3 |
| Factibilidad | ¿Un ejemplo con valor esperado detecta errores en una definición? | Hipótesis | E4 |

## Experimentos

### E0. Línea base de búsqueda de definiciones (requisito previo)
- **Objetivo:** medir el punto de partida que E1 necesita para comparar.
- **Diseño:** cinco tareas de localización de definición de KPI en el estado actual (sin KB), cronometradas. Usa documentación existente o una hoja de definiciones ficticia equivalente.
- **Métrica:** tiempo hasta encontrar definición, objetivo y medición.
- **Umbral:** ninguno; sirve para fijar el valor de referencia de E1.
- **Muestra:** 5 BI Analysts. Razón: suficiente para un primer punto de referencia cualitativo, no para inferencia.
- **Coste:** bajo. **Ética:** consentimiento; sin datos reales.

### E1. Localización de definición en documento OKF (C01)
- **Hipótesis falsable (H1):** al menos el 80 % de los BI Analysts localiza definición, objetivo y medición de un KPI en menos de 2 minutos usando un documento OKF.
- **Diseño:** prototipo: cinco documentos OKF de ejemplo (dominio Scrum y SLA). Tarea equivalente a E0.
- **Métrica:** porcentaje de tareas completadas en menos de 2 minutos; tiempo mediano.
- **Umbral de persistencia:** H1 se cumple. **Pivot:** si no se cumple, revisar la estructura del documento (no el gobierno).
- **Muestra:** 5 BI Analysts (mismos que E0, para comparar). Razón: diseño de comparación pareada.
- **Coste:** bajo. **Ética:** consentimiento; datos sintéticos.

### E2. Comprensión del árbol objetivo → KPI (C02)
- **Hipótesis falsable (H2):** al menos 4 de 5 Business Users identifican correctamente a qué objetivo responde un KPI señalado en el visor.
- **Diseño:** prototipo navegable (maqueta clicable o visor sobre los ejemplos de E1). Tres preguntas por KPI.
- **Métrica:** respuestas correctas sobre el total de preguntas.
- **Umbral:** H2 se cumple si al menos 4 de 5 participantes aciertan todas las preguntas. **Pivot:** si no, rediseñar la navegación antes de construir el visor.
- **Muestra:** 5 Business Users. Razón: prueba de usabilidad de bajo coste; no permite inferencia estadística.
- **Coste:** bajo a medio (maqueta). **Ética:** consentimiento; sin datos reales.

### E3. Gobierno de cambios por MR (C05)
- **Hipótesis falsable (H3):** el flujo `develop` → `release` → `main` con registro en `log.md` y `superseded_by` se ejecuta sin excepciones en tres cambios de prueba.
- **Diseño:** dry-run en un repositorio de prueba (no el repo central de producción): tres cambios de definición (alta, modificación, retirada) con MR, aprobación y entrada en `log.md`.
- **Métrica:** número de cambios que completan el flujo sin intervención fuera de proceso.
- **Umbral:** 3 de 3. **Pivot:** si falla, revisar las reglas de rama o la plantilla de `log.md`.
- **Muestra:** 3 cambios. Razón: prueba de proceso, no estadística.
- **Coste:** bajo. **Ética:** no aplica a personas; repositorio de prueba. **Decisión de acceso:** solo `human:ianache` aprueba `release` y `main`, también en el dry-run.

### E4. Ejemplos verificables detectan errores (C10)
- **Hipótesis falsable (H4):** un conjunto de ejemplos con valor esperado detecta el 100 % de los errores sembrados en 5 definiciones de prueba.
- **Diseño:** sembrar en cada definición un error típico (unidad incorrecta, objetivo cambiado, medición inexistente) y comprobar si los ejemplos lo detectan.
- **Métrica:** errores detectados sobre errores sembrados.
- **Umbral:** 100 %. **Pivot:** si no se detectan todos, añadir casos de borde a los ejemplos.
- **Muestra:** 5 definiciones × 3 errores = 15 casos. Razón: cobertura de tipos de error, no estadística.
- **Coste:** bajo. **Ética:** datos sintéticos.

## Matriz de decisión (pivot / persevere / stop)

| Experimento | Persevere | Pivot | Stop |
|---|---|---|---|
| E0 | Siempre; es referencia | — | — |
| E1 (H1) | ≥80 % en <2 min | Cambiar estructura del documento | Stop de C01 si no hay mejora frente a E0 |
| E2 (H2) | ≥4 de 5 aciertan | Rediseñar navegación | Stop de C02 si falla tras un pivot |
| E3 (H3) | 3 de 3 | Reglas de rama o `log.md` | Stop de C05 si el flujo no es viable |
| E4 (H4) | 100 % | Casos de borde | Stop de C10 si los ejemplos no detectan errores tras un pivot |

## Métricas y umbrales resumidos
- E1: porcentaje de tareas <2 min (≥80 %).
- E2: aciertos (≥4 de 5 participantes).
- E3: cambios sin excepción (3 de 3).
- E4: errores detectados (100 %).

## Riesgos residuales
- Muestras pequeñas: los resultados orientan, no prueban.
- Sesgo de confirmación si el mismo equipo diseña y evalúa los experimentos.
- Los prototipos usan dominios ilustrativos; el resultado puede no transferirse a datos reales.
- El dry-run de E3 no prueba la adopción del equipo, solo el flujo.

## Ética y privacidad
- Consentimiento informado para todos los participantes.
- Sin datos personales reales ni horas por colaborador en ningún experimento.
- Ningún experimento toca el repositorio central de producción.

## Decision log

| Experimento | Estado | Resultado | Nota |
|---|---|---|---|
| E0 | not-tested | — | Requisito previo de E1 |
| E1 | not-tested | — | Depende de E0 |
| E2 | not-tested | — | Requiere maqueta |
| E3 | executed (sintético) | 3 de 3 cambios completan el flujo; H3 cumplida en repo local | Merges locales, sin MR de GitLab ni aprobación real. Código en `codebase/analitica-okf/experiments/e3_gobierno_mr.py` |
| E4 | executed (sintético) | 15 de 15 errores sembrados detectados; control sin falsos positivos; H4 cumplida | Errores sembrados por el mismo equipo que diseñó el validador. Código en `codebase/analitica-okf/experiments/e4_ejemplos_verificables.py` |

## Resultados ejecutados
### E3 — Gobierno de cambios por ramas (H3)
- **Ejecución:** repositorio git temporal con la KB de ejemplo; tres cambios (alta de KPI, modificación de descripción, retirada con `superseded_by`) llevados por `develop` → `release` → `main`.
- **Resultado:** 3 de 3 completados. Cada cambio deja entrada en `log.md` y el validador pasa en `main`.
- **Límites:** merges locales, no MR de GitLab. La aprobación de `release` y `main` por `human:ianache` queda en el mensaje del merge; no se impone. La comprobación de `log.md` es por palabra clave.
- **Lo que no prueba:** adopción por el equipo ni el funcionamiento real de MR en GitLab.

### E4 — Ejemplos verificables detectan errores (H4)
- **Ejecución:** 5 definiciones de ejemplo × 3 tipos de error sembrado (valor esperado en unidad incorrecta, objetivo roto, medición rota) = 15 casos; control sin errores.
- **Resultado:** 15 de 15 detectados (100 %). Control sin falsos positivos.
- **Límites:** los errores los siembra el mismo equipo que escribió el validador (sesgo de confirmación posible). Los errores son fáciles de detectar; no prueban errores sutiles.
- **Lo que no prueba:** que los ejemplos detecten errores reales en definiciones de negocio.

### Estado de H1–H4
- H3 y H4: cumplidas **en datos sintéticos y en repositorio local**. No validan el comportamiento con usuarios ni con datos reales.
- H1 y H2: sin ejecutar. Requieren participantes reales (ver `codebase/analitica-okf/protocolos-humanos.md`).

## Evidencias y decisiones
- Experimentos ejecutados: E3 y E4, sobre datos sintéticos. Sus resultados son orientativos y no sustituyen validación con usuarios.
- E0, E1 y E2 siguen pendientes de participantes.
- Los resultados de E3 y E4 no cambian el veredicto de G5, que ya está aprobado con condiciones.
- G5 aprobado con condiciones por `human:ianache` (declaración, no autenticada). Condiciones en `gates/G5/decision-note.md` del run. Este documento no aprueba nada por sí mismo.

## Handoff y trazabilidad
- Trazabilidad: S1 (G4) → H1–H4 (este plan) → T06 (`innovation-requirements-handoff`, G6), que solo recibirá resultados ejecutados o incertidumbre explícita.
- Preguntas abiertas: reclutar participantes. Umbrales confirmados por human:ianache el 2026-12-08 (RQ-01). Repositorio de prueba para E3: merges locales; los MR reales de GitLab quedan fuera de S1 (RQ-03).
