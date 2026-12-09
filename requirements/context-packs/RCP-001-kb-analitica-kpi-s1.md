---
type: RCP
id: "RCP-001"
title: "Requirements Context Pack — KB de KPI trazable, incremento S1"
description: "Evidencia trazable, vacíos, contradicciones y preguntas para requisitos del incremento S1 de la KB de analítica OKF (definiciones de KPI versionadas, árbol objetivo → KPI de solo lectura, gobierno por MR en git-flow y ejemplos verificables). Sin historias de usuario ni criterios de aceptación."
version: "0.1.2"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [requirements, kpi, okf, gobierno, kba]
product: "KBA"
pack: requirements-engineering
skill: af-evidence-context-designer
generated:
  by: "af-evidence-context-designer/1.1.0"
  at: "2026-12-08T22:00:00-05:00"
sources:
  - id: "IDE-RH"
    resource: "design/ideation/kb-analitica-okf-20261206/requirements-handoff.md"
    title: "Handoff a requirements engineering (KBA-SOL-006)"
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff de ideación"
  - id: "IDE-SC"
    resource: "design/ideation/kb-analitica-okf-20261206/solution-concepts.md"
    title: "Opciones S1–S4 y selección de S1 (KBA-SOL-004)"
  - id: "IDE-EP"
    resource: "design/ideation/kb-analitica-okf-20261206/experiment-plan.md"
    title: "Plan de experimentos E0–E4 y resultados E3/E4 (KBA-SOL-005)"
  - id: "BIZ-BCP"
    resource: "business/context-packs/BCP-001-kb-analitica-kpi.md"
    title: "Business Context Pack (aprobado en G6 de negocio)"
  - id: "BIZ-BO"
    resource: "business/objectives/BO-001-trazabilidad-objetivo-kpi.md"
    title: "Objetivo de negocio BO-001"
  - id: "BIZ-BR"
    resource: "business/rules/CTLG-BR.md"
    title: "Catálogo de reglas de negocio BR-001 a BR-011"
  - id: "BIZ-IMD"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información conceptual IMD-001 (G5 con condiciones)"
  - id: "BIZ-BSN"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario BSN-001: publicar un cambio de definición de KPI"
  - id: "RE-G0"
    resource: ".iap_kbm/requirements-engineering/runs/kb-analitica-okf-re-20261208/gates/G0/scope.md"
    title: "Alcance G0 de requirements engineering (aprobado por human:ianache)"
  - id: "EXP-E3"
    resource: "codebase/analitica-okf/results/e3.json"
    title: "Resultado E3 sobre datos sintéticos (merges locales)"
  - id: "EXP-E4"
    resource: "codebase/analitica-okf/results/e4.json"
    title: "Resultado E4 sobre datos sintéticos (errores sembrados)"
related:
  - "design/ideation/kb-analitica-okf-20261206/requirements-handoff.md"
  - "business/context-packs/BCP-001-kb-analitica-kpi.md"
  - "business/objectives/BO-001-trazabilidad-objetivo-kpi.md"
  - "business/rules/CTLG-BR.md"
  - "business/information-model/IMD-001-kpi-trazable.md"
  - "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
---

# Requirements Context Pack — KB de KPI trazable, incremento S1

> Contexto de requisitos. No contiene historias de usuario ni criterios de aceptación (T02 y T03). Ninguna hipótesis está validada: H1 y H2 no ejecutadas; H3 y H4 ejecutadas solo con datos sintéticos.

## Alcance y fuentes

**Alcance S1** ([IDE-SC], [IDE-HY]): componentes C01 (definiciones OKF por KPI), C02 (árbol objetivo → KPI, solo lectura), C05 (gobierno de cambios por MR en git-flow) y C10 (ejemplos verificables).

**Fuera de alcance:** S2 (mediciones desde GitLab a DuckDB), S3, S4, C03, C04, C07, C08, C09, C11 ([RE-G0], [IDE-HY]). Sin mediciones de KPI en S1 ([BIZ-BR], BR-010).

**Consumidor:** BI Analysts y Business Users ([IDE-RH]). Producto KBA.

**Fuentes de negocio ya gobernadas:** la línea base de negocio existe y está aprobada (G6 de `business-knowledge`, [BIZ-BCP]). Este RCP la cita por ID y no la redefine. Esto cierra el bloqueo G2 descrito en [RE-G0]: ya hay BR, IMD y TRM, pero G2 sigue siendo una decisión humana de requirements engineering.

## Registro de evidencia

| EVD | Afirmación | Clasificación | Fuente | Confianza | Owner |
|---|---|---|---|---|---|
| EVD-01 | Las definiciones de KPI se mantienen como documentos OKF versionados en un repositorio Git central | hecho (decisión humana) | [IDE-SC], [IDE-HY] | alta | human:ianache |
| EVD-02 | Los cambios de definición entran por merge request a develop; release y main los aprueba solo human:ianache | hecho (decisión humana) | [BIZ-BR] BR-002, [IDE-HY] | alta | human:ianache |
| EVD-03 | Un KPI declara objetivo y medición existentes | hecho | [BIZ-BR] BR-003 | alta | team:bi-analytics |
| EVD-04 | Un KPI retirado declara un sustituto existente | hecho | [BIZ-BR] BR-004 | alta | team:bi-analytics |
| EVD-05 | S1 no calcula valores de KPI | hecho | [BIZ-BR] BR-010 | alta | team:bi-analytics |
| EVD-06 | Los equipos de producto son fuente de mediciones; no definen KPI | hecho | [BIZ-BCP] §4 | media | human:ianache |
| EVD-07 | H1 (≥80 % localiza definición, objetivo y medición en <2 min) | hipótesis, not-tested | [IDE-RH], [IDE-EP] E1 | — | team:bi-analytics |
| EVD-08 | H2 (≥4 de 5 Business Users identifican el objetivo en el visor) | hipótesis, not-tested | [IDE-RH], [IDE-EP] E2 | — | team:bi-analytics |
| EVD-09 | H3 (3 de 3 cambios de prueba completan develop → release → main) | ejecutada, sintética | [EXP-E3]: 3/3 completados | media (merges locales, sin MR de GitLab ni aprobación real) | team:bi-analytics |
| EVD-10 | H4 (100 % de errores sembrados detectados por ejemplos) | ejecutada, sintética | [EXP-E4]: 15/15 detectados, control sin falsos positivos | media (errores sembrados por el mismo equipo que diseñó el validador) | team:bi-analytics |
| EVD-11 | Lead time, velocidad, defectos escapados, ratio de compromiso y cumplimiento SLA son KPI de ejemplo | supuesto de dominio | [BIZ-IMD], [IDE-EP] | baja | team:bi-analytics |
| EVD-12 | Las métricas Scrum se calculan por repositorio de producto | decisión humana | [BIZ-BR] BR-009, [IDE-RH] | media | human:ianache |

## Vacíos, contradicciones y preguntas

### Contradicciones entre fuentes

- **C-01 · Estado de los experimentos.** [IDE-HY] declara `experiment_results: []` y H3 y H4 como `not-tested`. [IDE-EP] registra E3 y E4 como `executed (sintético)` con H3 y H4 cumplidas. Tratamiento: el RCP usa el resultado sintético como evidencia de viabilidad técnica, no como validación con usuarios. El handoff de ideación debe actualizarse antes de que cualquier requisito dependa de H3 o H4.
- **C-02 · Visor de solo lectura frente a "sin cálculo".** C02 es un árbol de solo lectura y BR-010 prohíbe calcular valores de KPI en S1. No hay conflicto real, pero los requisitos del visor deben mostrar la definición y los ejemplos, nunca un valor calculado.
- **C-03 · Aprobador único.** BR-002 y [IDE-HY] establecen que solo human:ianache aprueba release y main. BRISK-02 lo identifica como cuello de botella. Resuelto el 2026-12-09 por human:ianache: sin delegación en S1; el cuello de botella se acepta.

### Vacíos sin resolver

- **G-01 · Línea base y meta de KPI (BOQ-03).** BO-001 tiene la métrica "Porcentaje de KPI con objetivo y medición explícitos" sin línea base ni meta. Owner: team:bi-analytics.
- **G-02 · Cardinalidades (IM-Q2).** R-01, R-04 y R-16 de [BIZ-IMD] son inferencias sobre KPI–objetivo y KPI–medición. **Resuelto el 2026-12-09 (human:ianache):** 1 objetivo y 1 medición por KPI; un objetivo agrupa N KPI.
- **G-03 · Labels y milestone (IM-Q3).** R-07 y R-08 de [BIZ-IMD] están en desconocido. Afecta a la convención GitLab, aunque S1 no ingiere issues.
- **G-04 · Cierre sin aprobar (IM-Q8).** T-DEFINICION-05 de [BIZ-IMD] es una inferencia: no hay regla de descarte para un merge request cerrado sin aprobar. BSN-001 lo marca como vacío. **Resuelto el 2026-12-09 (human:ianache):** el cierre sin aprobar es terminal; el cambio se descarta y la definición vigente no cambia.
- **G-05 · Requisitos no especificados en ideación.** Accesibilidad del visor, seguridad del repositorio central y del visor, operación del MR y del `log.md` ([IDE-RH], "Supuestos, incertidumbres y riesgos").
- **G-06 · Umbrales de E1 a E4.** Confirmados por human:ianache el 2026-12-08 como criterio de paso (RQ-01). Los umbrales de E1 a E4 son propuestas de diseño confirmadas, no validadas con datos reales.
- **G-07 · Participantes para E0 a E2.** Sin reclutar; requiere consentimiento ([IDE-RH]). E1 depende de E0 y E0 no tiene línea base.
- **G-08 · Repositorio de prueba para E3.** Pendiente de elegir ([IDE-RH]). E3 usó repositorio local.
- **G-09 · Criterio de cambio S1 → S2 y restricción de acceso a DuckDB.** Pendiente ([IDE-RH]). Las horas por colaborador son restringidas a human:ianache en el MVP ([BIZ-BCP] BRISK-03).
- **G-10 · Combinación de /spend negativo con fecha.** Sin verificar. No aplica a S1 sin DuckDB ([IDE-HY]).
- **G-11 · Gap de trazabilidad en negocio.** BR-011 no enlaza capacidad ni objetivo, y BR-005 a BR-008 enlazan BCAP-002 sin BO ([BIZ-BCP] §12.5, HUE-01 y HUE-02). Afecta a S2, no a S1.

### Preguntas abiertas

| ID | Pregunta | Owner | Bloquea |
|---|---|---|---|
| RQ-01 | ~~¿Qué umbrales y tamaños de muestra se confirman para E1 a E4?~~ **Cerrada 2026-12-08:** umbrales de E1 a E4 confirmados por human:ianache (criterio de paso). | human:ianache | — |
| RQ-02 | ¿Se reclutan participantes para E0 a E2? | human:ianache | H1 y H2 |
| RQ-03 | ~~¿Qué repositorio de prueba se usa para validar E3 con MR reales de GitLab?~~ **Cerrada 2026-12-08:** H3 se valida solo con merges locales; los MR reales de GitLab quedan fuera de S1. | human:ianache | — |
| RQ-04 | ¿Hay fuentes adicionales autorizadas, como acceso de solo lectura a un repositorio GitLab de producto? | human:ianache | — |
| RQ-05 | **Resuelta 2026-12-09: sin delegación en S1; human:ianache es el único aprobador.** ¿Puede el patrocinador delegar la aprobación de release y main (BRISK-02, IM-Q7)? | human:ianache | Gobierno de T02 |
| RQ-06 | **Resuelta 2026-12-09: terminal, se descarta.** ¿Qué ocurre con un MR cerrado sin aprobar (IM-Q8)? | human:ianache | Requisito de cierre |

## Trazabilidad

| Fuente | Elemento | Destino en este RCP |
|---|---|---|
| [IDE-SC] | S1 con C01, C02, C05, C10 | Alcance S1 |
| [IDE-RH] | H1 a H4 | EVD-07 a EVD-10 |
| [IDE-EP] | E3 y E4 ejecutados con datos sintéticos | EVD-09, EVD-10, C-01 |
| [BIZ-BR] | BR-001 a BR-004, BR-010 | EVD-01 a EVD-05 |
| [BIZ-BR] | BR-009 | EVD-12 |
| [BIZ-IMD] | IM-Q2, IM-Q3, IM-Q7, IM-Q8, T-DEFINICION-05 | G-02, G-03, RQ-05, G-04 |
| [BIZ-BCP] | BOQ-03, HUE-01 a HUE-04, BRISK-02 y BRISK-03 | G-01, G-11, RQ-05, G-09 |
| [BIZ-BSN] | Pasos 1 a 5 de publicación de un cambio | Flujo de gobierno que S1 debe soportar |
| [RE-G0] | Preguntas del alcance y bloqueo G2 | RQ-04, y G2 resuelto por BCP-001 |
