---
type: BCP
id: "BCP-001"
title: "Business Context Pack — KB de KPI trazable para analítica de datos"
description: "Problema, objetivo, alcance, restricciones, riesgos y preguntas abiertas para una base de conocimiento OKF que vincula objetivos de negocio, métricas y KPI. Basado en documentos de ideación; sin fuentes de negocio gobernadas todavía."
version: "0.1.1"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [business, bcp, kpi, okf]
product: "KBA"
pack: business-knowledge
skill: biz-context-objectives-analyst
generated:
  by: "biz-context-objectives-analyst/1.0.0"
  at: "2026-12-08T17:00:00-05:00"
sources:
  - id: "IDE-PF"
    resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    title: "Encuadre del problema (KBA-SOL-002)"
  - id: "IDE-HO"
    resource: "design/ideation/kb-analitica-okf-20261206/requirements-handoff.md"
    title: "Handoff a requirements engineering (KBA-SOL-006)"
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff de ideación"
  - id: "G0-NEG"
    resource: ".iap_kbm/business-knowledge/runs/kb-analitica-negocio-20261208/gates/G0/scope.md"
    title: "Alcance G0 de negocio (aprobado por human:ianache)"
related:
  - "business/objectives/BO-001-trazabilidad-objetivo-kpi.md"
---

# Business Context Pack — KB de KPI trazable para analítica de datos

> Contexto de negocio gobernado. No contiene requisitos, historias de usuario, ASR ni diseño. Ningún contenido está verificado hasta que lo valide su responsable.

## 1. Problema u oportunidad
- Fuente: [IDE-PF] describe el problema como hipótesis: objetivos de negocio, métricas y KPI no están vinculados de forma verificable; las definiciones cambian sin trazabilidad; la elección de gráfico depende del criterio de cada analista.
- Evidencia: **no medida**. No hay baseline ni entrevistas en las fuentes. Las hipótesis P1–P5 deben tratarse como supuestos.
- Quién se ve afectado (según [IDE-PF]): BI Analysts, Business Users, equipo BI.

## 2. Objetivos de negocio
| ID | Objetivo | KPI (línea base → meta) | Archivo |
|---|---|---|---|
| BO-001 | Vincular cada objetivo de negocio con sus métricas, KPI y mediciones de forma verificable | Porcentaje de KPI con objetivo y medición explícitos — línea base: Por definir · meta: Por definir | [BO-001](../objectives/BO-001-trazabilidad-objetivo-kpi.md) |

## 3. Alcance y exclusiones
- **Dentro:** definiciones de KPI como documentos OKF versionados en un repositorio Git central; trazabilidad objetivo → métrica → KPI → medición; gobierno de cambios por merge request en git-flow; ejemplos verificables de cada KPI. Dominios de referencia: Scrum y atención de soporte con SLA ([IDE-PF]).
- **Fuera:** fuentes de datos reales; mediciones de horas por colaborador (solo en la fase S2, no aprobada); visualización de tableros BI externos; requisitos de software (corresponden a requirements engineering).

## 4. Partes interesadas y capacidades impactadas
- Patrocinador: `human:ianache`, Jefe de Área de Desarrollo (declaración registrada en la ideación).
- Operador: `team:bi-analytics`, mantiene la KB; los cambios de definición son bajo demanda (declaración).
- Usuarios: BI Analysts y Business Users.
- Productores de medición: equipos de producto que registran trabajo en GitLab (un repositorio por producto).
- Pendiente de G2: los documentos `STK` y `BCAP` aún no existen en este pack; se registran como brecha.

## 5. Restricciones
| ID | Restricción | Fuente |
|---|---|---|
| BCON-01 | Formato OKF v0.3 con STD-OKF-001 v0.4.0-stable como gobierno | [IDE-HO] |
| BCON-02 | Sin fuentes de datos reales en el alcance actual | [G0-NEG] |
| BCON-03 | Visualización prevista en Node.js/JavaScript | [IDE-HO] |
| BCON-04 | Definiciones en un único repositorio Git central; repositorios de producto solo como fuente de mediciones | [IDE-HY] |
| BCON-05 | Ramas `release` y `main` solo aprobadas por `human:ianache` | [IDE-HY] |

## 6. Dependencias
- Convención de GitLab: labels `Task`, `User Story`, `Bug`; milestone = sprint; un repositorio por producto ([IDE-HY], declaración del patrocinador).
- Consulta de GitLab para horas por registro: no verificada (dependencia de la fase S2, fuera de alcance actual).

## 7. Riesgos de negocio
| ID | Riesgo | Probabilidad / impacto | Tratamiento | Fuente |
|---|---|---|---|---|
| BRISK-01 | Los objetivos de negocio no están documentados por el área; la KB se construye sobre hipótesis | Por definir / Por definir | Confirmar objetivos con el patrocinador antes de generar KPI | [IDE-PF] |
| BRISK-02 | Un único aprobador de `release` y `main` crea un cuello de botella y un punto único de decisión | Por definir / Por definir | Sin delegación en S1: riesgo aceptado (decisión de human:ianache, 2026-12-09) | [IDE-HY] |
| BRISK-03 | Si se elige la fase S2, las horas por colaborador son datos personales sensibles | Por definir / Por definir | Restricción de acceso antes de cualquier uso compartido | [IDE-HY] |

## 8. Supuestos
| ID | Supuesto | Cómo validarlo |
|---|---|---|
| BAS-01 | Los BI Analysts pueden mantener documentos OKF sin herramientas específicas | Prueba con E1 (pendiente) |
| BAS-02 | Las métricas Scrum son comparables entre equipos | Revisión de definiciones con los equipos de producto |
| BAS-03 | Existe un área de negocio con objetivos definidos más allá del patrocinador | Entrevista o documento del área |

## 9. Conflictos entre fuentes
- No se detectan conflictos entre las fuentes de ideación.
- Pendiente: la fuente de objetivos de negocio es una declaración del patrocinador, no un documento de estrategia del área. No se reconcilia en silencio.

## 10. Preguntas abiertas
| ID | Pregunta | Responsable | Prioridad |
|---|---|---|---|
| BOQ-01 | Resuelta: la KB es trazabilidad instrumental; no sirve objetivos de negocio adicionales. | human:ianache | — |
| BOQ-02 | Resuelta: no existe documento de estrategia o planes del área que pueda usarse como fuente gobernada. | human:ianache | — |
| BOQ-03 | ¿Cuál es la línea base y la meta de cada KPI? | team:bi-analytics | Media |
| BOQ-04 | Resuelta: el SLA de soporte es solo un ejemplo de dominio, no un objetivo del área. | human:ianache | — |

## 11. Preparación
- **Estado:** CONDITIONAL. Tras las respuestas humanas de BOQ-01, BOQ-02 y BOQ-04, el único pendiente de negocio es BOQ-03 (línea base y meta de los KPI). Las fuentes siguen siendo documentos de ideación y declaraciones del patrocinador, porque no existe documento de estrategia gobernado.
- **Decisiones humanas registradas:**
  - La KB es trazabilidad instrumental; BO-001 es su único objetivo.
  - No hay documento de estrategia o planes del área como fuente gobernada.
  - El SLA de soporte es un ejemplo de dominio, no un objetivo del área. Por tanto, no debe tratarse como compromiso de negocio.

## 12. Handoff y readiness

### 12.1 Alcance y versión
- **Run:** kb-analitica-negocio-20261208 · **Producto:** KBA · **Pathmap:** 1.0.0 · **Estándar:** STD-OKF-001 v0.4.0-stable

### 12.2 Inventario de entregables

| Tipo | ID | Ruta | Estado |
|---|---|---|---|
| BO | BO-001 | business/objectives/BO-001-trazabilidad-objetivo-kpi.md | stable |
| STK | STK-001 a STK-005 | business/stakeholders/ | stable |
| BCAP | BCAP-001, BCAP-002 | business/capabilities/ | stable |
| TRM | TRM-001 a TRM-020 y CTLG-TRM | business/terms/ | TRM stable; CTLG draft |
| BR | BR-001 a BR-011 y CTLG-BR | business/rules/ | BR stable; CTLG draft |
| IMD | IMD-001 | business/information-model/IMD-001-kpi-trazable.md | stable (G5 con condiciones) |
| BSN | BSN-001 | business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md | stable (G5 con condiciones) |
| BCP | BCP-001 | business/context-packs/BCP-001-kb-analitica-kpi.md | draft |

### 12.3 Matriz de trazabilidad BO → BCAP → BR → TRM → IMD

| BO | BCAP | BR | TRM | IMD / BSN |
|---|---|---|---|---|
| BO-001 | BCAP-001 | BR-001 (repositorio central) | TRM-004, TRM-005, TRM-006 | IMD-001; BSN-001 pasos 1 a 5 |
| BO-001 | BCAP-001 | BR-002 (MR en git-flow) | TRM-004, TRM-005 | IMD-001 (T-DEFINICION-02); BSN-001 pasos 1, 3, 4 |
| BO-001 | BCAP-001 | BR-003 (objetivo y medición declarados) | TRM-001, TRM-002, TRM-003 | IMD-001; BSN-001 paso 2 |
| BO-001 | BCAP-001 | BR-004 (retirada con sustituto) | TRM-004 | IMD-001; BSN-001 paso 5 |
| BO-001 | BCAP-001 | BR-010 (S1 no calcula KPI) | TRM-001, TRM-003 | IMD-001 (alcance) |
| BO-001 | BCAP-002 (vínculo inferido) | BR-009 (métricas por repositorio) | TRM-006, TRM-011, TRM-013 | IMD-001 |
| — | BCAP-002 | BR-005 (horas con valor negativo) | TRM-012 | IMD-001 (sin BO) |
| — | BCAP-002 | BR-006 (horas con fecha futura) | TRM-012 | IMD-001 (sin BO) |
| — | BCAP-002 | BR-007 (clasificación por label) | TRM-007, TRM-008, TRM-009 | IMD-001 (sin BO) |
| — | BCAP-002 | BR-008 (US y Tasks comparten milestone) | TRM-007, TRM-008, TRM-010 | IMD-001 (sin BO) |
| — | ninguna | BR-011 (acceso a horas, condicional a S2) | TRM-012, TRM-017 | IMD-001 (sin BO ni BCAP) |

### 12.4 Comprobación de trazabilidad

- `check_pack.py --workspace .`: 0 errores, 0 avisos, 43 documentos.
- `validate.py` sobre BCP-001: ver evidencia de T06.
- **Verificado por lectura:** los IDs citados en BR-001 a BR-011, BSN-001 e IMD-001 existen en sus catálogos; los títulos de BR-001 a BR-011 coinciden con el uso en BSN-001.

### 12.5 Huecos detectados

| ID | Hueco | Efecto | Tratamiento propuesto |
|---|---|---|---|
| HUE-01 | BR-011 no enlaza BCAP ni BO | Regla de acceso a horas sin capacidad que la sustente | Decidir al entrar en S2; no bloquea S1 |
| HUE-02 | BR-005 a BR-008 enlazan BCAP-002 pero ningún BO | Reglas de horas y labels sin objetivo directo | Confirmar con el patrocinador si BCAP-002 alimenta BO-001 (vínculo hoy inferido) |
| HUE-03 | Sin escenario de registro de horas | BSN-001 cubre solo el cambio de definición | Modelar BSN-002 cuando se decida S2 |
| HUE-04 | BOQ-03: línea base y meta de los KPI | BO-001 sin medición de referencia | Responsable: team:bi-analytics |

### 12.6 Preguntas abiertas y owners

| ID | Pregunta | Responsable | Prioridad | Fuente |
|---|---|---|---|---|
| IM-Q7 / BSN-Q1 | **Resuelta 2026-12-09: sin delegación en S1; human:ianache es el único aprobador.** ¿Puede el patrocinador delegar la aprobación en release y main (BRISK-02)? | human:ianache | Alta | IMD-001, BSN-001 |
| IM-Q2 | **Resuelta 2026-12-09: 1 objetivo y 1 medición por KPI; un objetivo agrupa N KPI.** Cardinalidad KPI–objetivo y KPI–medición | human:ianache | Alta | IMD-001 |
| IM-Q3 | Label de tipo faltante o repetido, y milestone opcional | human:ianache | Alta | IMD-001 |
| IM-Q1, IM-Q5, IM-Q6 (IM-Q4 e IM-Q8 resueltas el 2026-12-09) | Preguntas de prioridad media o baja | human:ianache | Media | IMD-001 |
| BOQ-03 | Línea base y meta de cada KPI | team:bi-analytics | Media | BCP-001 §10 |

### 12.7 Consumidores

`requirements-engineering` (run kb-analitica-okf-re-20261208, G2 depende de este handoff), `ux-ui-design`, `architecture-design`, `ddd-domain-design`, `data-modeling-database-design`.

### 12.8 Preparación

- **Readiness:** CONDITIONAL
- **Motivo:** la trazabilidad y la validación técnica están completas. IM-Q7 e IM-Q2 se resolvieron el 2026-12-09. Quedan abiertas IM-Q3 (labels), BOQ-03 (línea base y meta) y los huecos HUE-01 a HUE-03.
- **Aprobación humana G6:** pendiente. No aprobada por el agente.
