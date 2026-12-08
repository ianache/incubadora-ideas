---
type: BCP
id: "BCP-001"
title: "Business Context Pack — KB de KPI trazable para analítica de datos"
description: "Problema, objetivo, alcance, restricciones, riesgos y preguntas abiertas para una base de conocimiento OKF que vincula objetivos de negocio, métricas y KPI. Basado en documentos de ideación; sin fuentes de negocio gobernadas todavía."
version: "0.1.0"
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
| BRISK-02 | Un único aprobador de `release` y `main` crea un cuello de botella y un punto único de decisión | Por definir / Por definir | Decisión humana sobre delegación | [IDE-HY] |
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
| BOQ-01 | ¿Qué objetivos de negocio concretos debe servir la KB, además de la trazabilidad en sí? | human:ianache | Alta |
| BOQ-02 | ¿Existe un documento de estrategia o planes del área que deba usarse como fuente gobernada? | human:ianache | Alta |
| BOQ-03 | ¿Cuál es la línea base y la meta de cada KPI? | team:bi-analytics | Media |
| BOQ-04 | ¿El SLA de soporte es un objetivo real del área o solo un ejemplo de dominio? | human:ianache | Media |

## 11. Preparación
- **Estado:** CONDITIONAL (`READY_WITH_OPEN_QUESTIONS`). El BCP es utilizable como base, pero las fuentes son documentos de ideación y declaraciones, no documentos de negocio gobernados.
- **Decisión humana requerida:** confirmar BOQ-01 y BOQ-02 antes de avanzar a G2 (`STK`, `BCAP`).
