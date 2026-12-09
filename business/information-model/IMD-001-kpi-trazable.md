---
type: IMD
id: "IMD-001"
title: "Modelo de información conceptual de la KB de KPI trazable"
description: "Conceptos de negocio, relaciones y ciclo de vida de definiciones de KPI, objetivos, mediciones, repositorios GitLab, issues, milestones y horas registradas, para el incremento S1."
version: "0.1.1"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [business, imd, kpi]
product: "KBA"
pack: business-knowledge
skill: biz-information-model-designer
generated:
  by: "biz-information-model-designer/1.0.0"
  at: "2026-12-08T20:00:00-05:00"
sources:
  - id: "TRM-GLOSARIO"
    resource: "business/terms/CTLG-TRM.md"
    title: "Glosario TRM (G3 aprobado)"
  - id: "BR-CAT"
    resource: "business/rules/CTLG-BR.md"
    title: "Reglas de negocio BR (G4 aprobado)"
  - id: "BCAP-001"
    resource: "business/capabilities/BCAP-001-gestion-definiciones-kpi.md"
    title: "Capacidad de gestión de definiciones de KPI"
  - id: "BCAP-002"
    resource: "business/capabilities/BCAP-002-planificacion-y-registro-gitlab.md"
    title: "Capacidad de planificación y registro en GitLab"
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff de ideación"
  - id: "IDE-SC"
    resource: "design/ideation/kb-analitica-okf-20261206/solution-concepts.md"
    title: "Conceptos de solución (S1 seleccionada)"
related:
  - "business/terms/CTLG-TRM.md"
  - "business/rules/CTLG-BR.md"
---

# IMD-001 — Modelo de información conceptual de la KB de KPI trazable

> **Qué es y qué no es:** es un modelo **conceptual**. Muestra qué conceptos de negocio existen y cómo se relacionan. **No** es un modelo de datos: no define tablas, atributos técnicos, identificadores ni persistencia (eso corresponde a `data-modeling-database-design`).
>
> **Procedencia:** glosario TRM, reglas BR, capacidades BCAP y handoff de ideación. En los diagramas, las relaciones marcadas **(inf.)** son inferencias. El detalle de cada relación está en la sección 5.

## 1. Vista general

El modelo tiene dos bloques. El primero, **gobierno de definiciones**, cubre cómo se definen y cambian los KPI en el repositorio central. El segundo, **medición y registro**, cubre de dónde salen los datos de trabajo (issues, labels, milestones y horas) en los repositorios de producto. Ambos se unen por el concepto *Medición*, que alimenta un KPI en la fase posterior a S1. En el incremento S1 no se calculan valores de KPI (BR-010).

## 2. Diagrama — Gobierno de definiciones

```mermaid
erDiagram
    OBJETIVO_NEGOCIO ||--o{ KPI : "se mide con (inf.)"
    KPI ||--|| DEFINICION_KPI : "se describe en"
    DEFINICION_KPI }o--|| REPO_CENTRAL : "vive en"
    KPI }o--o{ BI_ANALYST : "es consultado por"
    KPI }o--o{ BUSINESS_USER : "es consultado por (inf.)"
    EQUIPO_BI ||--o{ CAMBIO_DEFINICION : "propone"
    PATROCINADOR ||--o{ CAMBIO_DEFINICION : "aprueba"
    CAMBIO_DEFINICION }o--|| DEFINICION_KPI : "modifica"
```

**Conceptos derivados** (se calculan, no se registran):
- *Valor de KPI*: se calcula combinando una definición de KPI con mediciones de los repositorios de producto. Fuera de S1 (BR-010). Fuente: [IDE-SC].

## 3. Diagrama — Medición y registro de trabajo

```mermaid
erDiagram
    REPO_PRODUCTO ||--o{ ISSUE : "contiene"
    ISSUE }o--|| TIPO_ISSUE : "se clasifica por (UNKNOWN: cardinalidad)"
    ISSUE }o--o| MILESTONE : "pertenece a (UNKNOWN)"
    ISSUE ||--o{ HORAS_REGISTRADAS : "recibe"
    COLABORADOR ||--o{ HORAS_REGISTRADAS : "registra"
    REPO_PRODUCTO ||--o{ MEDICION : "es fuente de"
    MEDICION }o--|| KPI : "alimenta (inf.)"
```

**Conceptos derivados:**
- *Esfuerzo por equipo*: suma de horas registradas agregadas por equipo. Es el agregado por defecto de C09; el desglose por colaborador requiere decisión humana. Fuente: [BCAP-002], [IDE-SC].

**Conceptos externos:** *Issue*, *Milestone* y *Tipo de issue* viven en GitLab, en el repositorio de cada producto.

## 4. Conceptos

| Concepto | Nombre en diagrama | Qué es | Bloque | Glosario | Fuente | Horizonte |
|---|---|---|---|---|---|---|
| KPI | KPI | Indicador clave de rendimiento, con objetivo y medición | Gobierno | [TRM-001](../terms/TRM-001-kpi.md) | BR-003, [BCAP-001] | H1 |
| Objetivo de negocio | OBJETIVO_NEGOCIO | Resultado que la organización quiere lograr | Gobierno | [TRM-002](../terms/TRM-002-objetivo-de-negocio.md) | [BO-001] | H1 |
| Definición de KPI | DEFINICION_KPI | Documento que describe un KPI en el repositorio central | Gobierno | [TRM-004](../terms/TRM-004-definicion-de-kpi.md) | [IDE-SC] | H1 |
| Repositorio central | REPO_CENTRAL | Repositorio Git de todas las definiciones | Gobierno | [TRM-005](../terms/TRM-005-repositorio-central-de-definiciones.md) | BR-001 | H1 |
| Cambio de definición | CAMBIO_DEFINICION | Merge request que modifica una definición | Gobierno | [TRM-020](../terms/TRM-020-cambio-de-definicion.md) | BR-002 | H1 |
| Equipo BI | EQUIPO_BI | Operador que mantiene la KB | Gobierno | Sin término (actor de [STK-002]) | [STK-002] | H1 |
| Patrocinador | PATROCINADOR | Aprueba objetivos y releases | Gobierno | [TRM-017](../terms/TRM-017-patrocinador.md) | BR-002 | H1 |
| BI Analyst | BI_ANALYST | Define, consume y construye KPI | Gobierno | [TRM-015](../terms/TRM-015-bi-analyst.md) | [STK-003] | H1 |
| Business User | BUSINESS_USER | Consume indicadores para decidir | Gobierno | [TRM-016](../terms/TRM-016-business-user.md) | [STK-004] | H1 |
| Repositorio de producto | REPO_PRODUCTO | Repositorio GitLab de un producto; fuente de mediciones | Medición | [TRM-006](../terms/TRM-006-repositorio-de-producto.md) | BR-001, [BCAP-002] | H1 |
| Medición | MEDICION | Dato de origen de un KPI | Medición | [TRM-003](../terms/TRM-003-medicion.md) | BR-003 | H1 |
| Issue | ISSUE | Unidad de trabajo en GitLab | Medición | Sin término (pregunta IM-Q1) | [BCAP-002] | H1 |
| Tipo de issue | TIPO_ISSUE | Label que clasifica un issue: Task, User Story o Bug | Medición | [TRM-007](../terms/TRM-007-label-task.md), [TRM-008](../terms/TRM-008-label-user-story.md), [TRM-009](../terms/TRM-009-label-bug.md) | BR-007 | H1 |
| Milestone | MILESTONE | Sprint de GitLab | Medición | [TRM-010](../terms/TRM-010-milestone-sprint.md) | BR-008 | H1 |
| Horas registradas | HORAS_REGISTRADAS | Horas imputadas a un issue con /spend | Medición | [TRM-012](../terms/TRM-012-horas-registradas.md) | BR-005, BR-006 | H1 |
| Colaborador | COLABORADOR | Persona que registra horas | Medición | Sin término (pregunta IM-Q5) | [IDE-PF] | H1 |
| Valor de KPI | — (derivado) | Resultado numérico de un KPI | Medición | Sin término | [IDE-SC] | Fuera de H1 |

## 5. Relaciones

Clasificación: **FACT** (lo dice la fuente), **INFERENCE** (deducción razonada desde fuentes citadas), **UNKNOWN** (necesario pero sin respaldo) y **RETIRADA** (ya no aplica, con motivo).

| ID | Relación | Cardinalidad | Clasificación | Fuente | Pregunta |
|---|---|---|---|---|---|
| R-01 | Objetivo de negocio se mide con KPI | 1 : N | FACT (decisión de human:ianache, 2026-12-09: un objetivo agrupa N KPI) | BR-003, [BO-001] | — |
| R-02 | KPI se describe en Definición de KPI | 1 : 1 | FACT | [IDE-SC] (C01: un KPI por documento) | — |
| R-03 | Definición de KPI vive en Repositorio central | N : 1 | FACT | BR-001 | — |
| R-04 | KPI se alimenta de Medición | N : 1 | FACT (decisión de human:ianache, 2026-12-09: un KPI tiene una medición) | BR-003 | — |
| R-05 | Medición proviene de Repositorio de producto | N : 1 | FACT | BR-001 | — |
| R-06 | Repositorio de producto contiene Issue | 1 : N | FACT | [BCAP-002], [IDE-HY] (un repositorio por producto) | — |
| R-07 | Issue se clasifica por Tipo de issue | 1 : 1 | UNKNOWN (BR-007 no fija si puede faltar o repetirse el label) | BR-007 | IM-Q3 |
| R-08 | Issue pertenece a Milestone | N : 0..1 | UNKNOWN (BR-008 fija el milestone de US y Tasks, no la cardinalidad) | BR-008 | IM-Q3 |
| R-09 | Issue recibe Horas registradas | 1 : N | FACT | BR-005, BR-006 (documentación de /spend) | — |
| R-10 | Colaborador registra Horas registradas | 1 : N | FACT | [IDE-PF] | — |
| R-11 | KPI es consultado por BI Analyst | N : M | INFERENCE | [STK-003] | IM-Q6 |
| R-12 | KPI es consultado por Business User | N : M | INFERENCE | [STK-004] | IM-Q6 |
| R-13 | Equipo BI propone Cambio de definición | 1 : N | FACT | [STK-002], BR-002 | — |
| R-14 | Patrocinador aprueba Cambio de definición | 1 : N | FACT | BR-002 | — |
| R-15 | Cambio de definición modifica Definición de KPI | N : 1 | INFERENCE (un cambio actúa sobre una definición) | BR-002 | — (IM-Q4 resuelta: TRM-020) |
| R-16 | Medición alimenta KPI (inf.) | N : 1 | FACT (misma decisión que R-04, 2026-12-09) | [IDE-SC] | — |
| R-17 | KPI de ejemplo mide cumplimiento de SLA | N : 1 | UNKNOWN (SLA es solo ejemplo de dominio, BOQ-04) | [BCP-001] §10 | IM-Q5 |

## 6. Reglas que actúan sobre el modelo

| Regla | Sobre qué concepto | Qué impone |
|---|---|---|
| BR-001 | Repositorio central, Repositorio de producto | Definiciones solo en el repositorio central; los repositorios de producto solo son fuente de mediciones |
| BR-002 | Cambio de definición, Patrocinador | Cambios por merge request a develop; release y main solo con aprobación del patrocinador |
| BR-003 | KPI, Objetivo de negocio, Medición | Todo KPI declara objetivo y medición existentes |
| BR-004 | Definición de KPI | Un KPI retirado es deprecated y apunta a un sustituto existente |
| BR-005 | Horas registradas | Valor negativo resta sin bajar de cero |
| BR-006 | Horas registradas | No se registran horas con fecha futura |
| BR-007 | Tipo de issue, Issue | Clasificación por label de tipo |
| BR-008 | Issue, Milestone | US y Tasks comparten milestone |
| BR-009 | Medición, KPI | Métricas separadas por repositorio |
| BR-010 | Valor de KPI | En S1 no se calculan valores de KPI |

## 7. Diagrama de Estados

### Definición de KPI

Es el único concepto con ciclo de vida relevante para el negocio: el paso entre estados lo decide la aprobación del patrocinador, según BR-002 y BR-004.

```mermaid
stateDiagram-v2
    [*] --> EN_CAMBIO : MR abierto a develop
    EN_CAMBIO --> EN_RELEASE : MR aprobado en release
    EN_RELEASE --> VIGENTE : MR aprobado en main
    VIGENTE --> RETIRADA : retirada con sustituto
    RETIRADA --> [*] : fin del ciclo de vida
    EN_CAMBIO --> [*] : MR cerrado sin aprobar
```

**Estados**

| Estado | Nombre en diagrama | Descripción | Tipo | Fuente |
|---|---|---|---|---|
| En cambio | EN_CAMBIO | La definición tiene un cambio propuesto en develop | Intermedio | BR-002, [IDE-HY] |
| En release | EN_RELEASE | El cambio fue aprobado para release | Intermedio | BR-002 |
| Vigente | VIGENTE | La definición está publicada en main | Intermedio | BR-002 |
| Retirada | RETIRADA | La definición fue retirada y apunta a un sustituto | Final | BR-004 |

**Transiciones (reglas ECA: Evento – Condición – Acción)**

| ID | Origen | Destino | Evento | Condición (constraints) | Acción | Clasificación | Fuente | Pregunta |
|---|---|---|---|---|---|---|---|---|
| T-DEFINICION-01 | [*] | EN_CAMBIO | Se abre un merge request a develop | Ninguna | Se registra el cambio pendiente | FACT | BR-002 | — |
| T-DEFINICION-02 | EN_CAMBIO | EN_RELEASE | Se aprueba el merge request a release | Aprobado por el patrocinador | Se incorpora a release | FACT | BR-002 | — (IM-Q7 resuelta: sin delegación en S1) |
| T-DEFINICION-03 | EN_RELEASE | VIGENTE | Se aprueba el merge request a main | Aprobado por el patrocinador | Se publica la definición | FACT | BR-002 | — |
| T-DEFINICION-04 | VIGENTE | RETIRADA | Se retira el KPI | Existe un documento sustituto (superseded_by) | Se marca deprecated | FACT | BR-004 | — |
| T-DEFINICION-05 | EN_CAMBIO | [*] | El merge request se cierra sin aprobar | Ninguna | Se descarta el cambio | FACT (decisión de human:ianache, 2026-12-09: el cierre sin aprobar es terminal) | BR-002 | — |

## 8. Preguntas abiertas del modelo

| ID | Pregunta | Afecta a | Responsable | Prioridad |
|---|---|---|---|---|
| IM-Q1 | ¿Cómo se define un *issue* en el glosario? No hay término propio | ISSUE | team:bi-analytics | Media |
| IM-Q2 | **Resuelta (2026-12-09, human:ianache): 1 objetivo y 1 medición por KPI; un objetivo agrupa N KPI.** ¿Un KPI tiene una o varias mediciones, y un objetivo puede tener varios KPI? | R-01, R-04, R-16 | human:ianache | Alta |
| IM-Q3 | ¿Puede faltar o repetirse el label de tipo, y puede un issue no tener milestone? | R-07, R-08 | team:bi-analytics | Alta |
| IM-Q4 | **Resuelta (2026-12-09, human:ianache): se crea el término TRM-020.** ¿Cómo se denomina y define un cambio de definición en el glosario? | CAMBIO_DEFINICION, R-15 | team:bi-analytics | Media |
| IM-Q5 | ¿Un colaborador es un actor de negocio o solo un identificador de horas? | COLABORADOR, R-10 | human:ianache | Media |
| IM-Q6 | ¿Quién consulta qué KPI? Las cardinalidades de consulta no están en las fuentes | R-11, R-12 | team:bi-analytics | Baja |
| IM-Q7 | **Resuelta (2026-12-09, human:ianache): sin delegación en S1; human:ianache es el único aprobador.** ¿Puede el patrocinador delegar la aprobación en release (BRISK-02)? | T-DEFINICION-02 | human:ianache | Alta |
| IM-Q8 | **Resuelta (2026-12-09, human:ianache): el cierre sin aprobar es terminal; el cambio se descarta y la definición vigente no cambia.** ¿Qué pasa con un merge request cerrado sin aprobar? | T-DEFINICION-05 | human:ianache | Media |

## 9. Historial de cambios del modelo

| Fecha | Cambio | Relaciones, conceptos o transiciones afectados | Fuente |
|---|---|---|---|
| 2026-12-08 | Alta inicial del modelo | Todos | Glosario G3, reglas G4, handoff de ideación |
| 2026-12-09 | Resueltas IM-Q2, IM-Q4, IM-Q7 e IM-Q8 por human:ianache | R-01, R-04, R-15, R-16, T-DEFINICION-02, T-DEFINICION-05, CAMBIO_DEFINICION | Run KBQ-ACP-001-QR-2026-12-09 |

## 10. Preparación y validación

- **Estado:** CONDITIONAL para pasar a `data-modeling-database-design`
- **Motivo:** hay relaciones inferidas y una pregunta de prioridad alta abierta (IM-Q3) que cambia cardinalidades; IM-Q2 e IM-Q7 se resolvieron el 2026-12-09.
- **Validación por bloque:**
  - [ ] Gobierno de definiciones — human:ianache — IM-Q2, IM-Q7 e IM-Q8 resueltas el 2026-12-09
  - [ ] Medición y registro — team:bi-analytics — responder IM-Q1, IM-Q3 y IM-Q5
- **Inferencias a aceptar o rechazar:** R-11, R-12 y R-15
