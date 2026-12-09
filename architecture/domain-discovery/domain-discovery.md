---
type: ACP
id: "KBA-ACP-001"
title: "Descubrimiento de dominios — KB de KPI trazable, incremento S1"
description: "Dominios y subdominios candidatos del incremento S1 (definiciones de KPI, gobierno de cambios, verificación y consulta), con evidencia, lenguaje ubicuo y vacíos."
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
product: "KBA"
pack: ddd-domain-design
skill: ddd-domain-discovery
tags: [ddd, domain-discovery, kba, s1]
generated:
  by: "ddd-domain-discovery/0.5.0"
  at: "2026-12-09T11:30:00-05:00"
sources:
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "DSP-001 — alcance S1 (scope_state DRAFT)"
  - id: "RCP-001"
    resource: "requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md"
    title: "Requirements Context Pack S1"
  - id: "IMD-001"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información conceptual"
  - id: "CTLG-BR"
    resource: "business/rules/CTLG-BR.md"
    title: "Catálogo de reglas BR-001 a BR-011 (draft)"
  - id: "CTLG-TRM"
    resource: "business/terms/CTLG-TRM.md"
    title: "Glosario TRM (draft)"
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario de publicación de un cambio de definición"
  - id: "DASP-KBA-S1"
    resource: "architecture/solutions/DASP-KBA-S1-solucion.md"
    title: "DASP — solución de arquitectura S1"
related: ["DSP-001", "RCP-001", "IMD-001", "BSN-001", "DASP-KBA-S1"]
---
# Descubrimiento de dominios — KB de KPI trazable, incremento S1

> Run `ddd-kb-analitica-s1-20261209`. Alcance: [DSP-001](../../requirements/scope-packs/DSP-001-kb-analitica-s1.md). No aprueba ningún gate; requiere revisión humana. Hechos, inferencias e hipótesis están marcados.

## 1. Fuentes y procedencia
| ID | Fuente | Estado declarado | Uso |
|---|---|---|---|
| DSP-001 | [DSP-001](../../requirements/scope-packs/DSP-001-kb-analitica-s1.md) | stable, `scope_state: DRAFT` | Alcance S1: 9 historias, 3 épicas, exclusiones |
| RCP-001 | [RCP-001](../../requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md) | stable | Evidencia, vacíos y preguntas |
| IMD-001 | [IMD-001](../../business/information-model/IMD-001-kpi-trazable.md) | stable (CONDITIONAL) | Conceptos, relaciones, ciclo de vida |
| CTLG-BR | [CTLG-BR](../../business/rules/CTLG-BR.md) | draft | Reglas BR-001 a BR-011 |
| CTLG-TRM | [CTLG-TRM](../../business/terms/CTLG-TRM.md) | draft | Glosario (lenguaje ubicuo) |
| BSN-001 | [BSN-001](../../business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md) | stable | Flujo de publicación |
| DASP-KBA-S1 | [KBA-DASP-S1-001](../solutions/DASP-KBA-S1-solucion.md) | stable | Componentes lógicos y decisiones pendientes |
| US-001..009 | [historias](../../requirements/context-packs/user-stories/) | draft | Comportamiento por historia |

Ausentes y no usados: SSP (no existe; el DSP no asigna Sprint), reconstrucción As-Is (greenfield) y glosario DDD propio (se usa el TRM de negocio). Las aprobaciones son declaraciones, no verificaciones. Las 11 fuentes en `draft` (CTLG-BR, CTLG-TRM y las historias) y el estado DRAFT del DSP son un riesgo aceptado en G0.

## 2. Lenguaje ubicuo
- **KPI:** indicador clave con objetivo y medición (TRM-001).
- **Definición de KPI:** documento OKF que describe un KPI; uno por KPI (TRM-004, R-02 de IMD-001).
- **Objetivo de negocio:** resultado que la organización quiere lograr (TRM-002).
- **Medición:** dato de origen de un KPI (TRM-003).
- **Repositorio central de definiciones:** único lugar de las definiciones (TRM-005, BR-001).
- **Repositorio de producto:** fuente de mediciones; no define KPI (TRM-006).
- **Patrocinador:** aprueba release y main (TRM-017).
- **BI Analyst / Business User:** consumidores (TRM-015, TRM-016).
- **Cambio de definición:** merge request que modifica una definición. No tiene término en el glosario (IM-Q4).
- **Estados de la definición:** EN_CAMBIO, EN_RELEASE, VIGENTE, RETIRADA (IMD-001 §7).
- **Valor de KPI:** resultado calculado; fuera de S1 (BR-010).

## 3. Dominios y subdominios

### D1 · Definición de KPI (catálogo trazable)
- **Qué hace:** mantiene cada KPI como una definición única que declara objetivo y medición, y su retirada con sustituto.
- **Fuentes:** BR-001, BR-003, BR-004, IMD-001 R-01..R-04, US-001, US-002, US-006.
- **Hechos:** un KPI se describe en una definición (R-02); la definición vive en el repositorio central (R-03); todo KPI declara objetivo y medición existentes (BR-003); un KPI retirado declara sustituto (BR-004).
- **Inferencias:** el objetivo agrupa varios KPI (R-01) y la medición alimenta uno solo (R-04); ambas sin confirmar (IM-Q2).

### D2 · Gobierno de cambios de definiciones
- **Qué hace:** controla cómo una definición pasa de propuesta a vigente: MR a develop, aprobación a release y a main, y registro del cambio.
- **Fuentes:** BR-002, BSN-001, IMD-001 §7, US-004, US-005, US-007, ADR-KBA-002 y ADR-KBA-003.
- **Hechos:** develop abierto a colaboradores; release y main solo con aprobación del patrocinador (BR-002); transiciones T-DEFINICION-01..04.
- **Inferencias:** MR cerrado sin aprobar descarta el cambio (T-DEFINICION-05).
- **Hipótesis:** imposición técnica por protección de ramas (ADR-KBA-002 en estado Propuesto).

### D3 · Verificación de integridad de la KB
- **Qué hace:** comprueba que los ejemplos reproducen su valor y que los enlaces a objetivo y medición resuelven.
- **Fuentes:** BR-003, DASP (validador), US-008, US-009, RCP-001 EVD-10.
- **Hechos:** prototipo sintético con 15 de 15 errores sembrados detectados (E4).
- **Inferencias:** actúa como condición previa del MR a develop (DSP-001, dependencias).

### D4 · Consulta y navegación (visor de solo lectura)
- **Qué hace:** muestra definiciones y el árbol objetivo → KPI, sin calcular valores.
- **Fuentes:** BR-010, US-001, US-002, US-003, KBA-ASR-002, KBA-ASR-003.
- **Hechos:** solo lectura y sin cálculo (BR-010).
- **Inferencias:** es un modelo de lectura derivado de D1, sin reglas propias.
- **Hipótesis:** H1 y H2 sin ejecutar.

### D5 · Medición y registro de trabajo en GitLab (fuera de S1)
- **Qué hace:** issues, labels, milestones y horas (/spend) de los repositorios de producto.
- **Fuentes:** BR-005 a BR-009, BR-011, IMD-001 §3, DSP-001 (trabajo excluido).
- **Hechos:** pertenece a S2 y se excluye de S1. Se cita solo como frontera: la Medición de D1 proviene de aquí.

## 4. Clasificación propuesta (no decidida)
| Dominio | Clase propuesta | Criterio de inferencia |
|---|---|---|
| D1 Definición de KPI | Core | Es el diferenciador del producto (BO-001, trazabilidad objetivo → KPI) |
| D2 Gobierno de cambios | Core (alternativa: Supporting) | Concentra reglas propias (BR-002, BR-004) y la decisión humana del patrocinador |
| D3 Verificación | Supporting | Protege la integridad de D1; no es diferenciador |
| D4 Consulta y navegación | Supporting | Modelo de lectura sin reglas propias |
| D5 Medición GitLab | Generic / externo | Lo posee GitLab; fuera de S1 |

Requiere decisión humana. La clasificación es inferencia, no hecho.

## 5. Contradicciones y vacíos
- **V1 (IM-Q2):** cardinalidad KPI–objetivo y KPI–medición. Afecta a D1 y a D4.
- **V2 (IM-Q8, RQ-06):** MR cerrado sin aprobar. Afecta a D2.
- **V3 (IM-Q7, RQ-05):** delegación de la aprobación. Afecta a D2.
- **V4 (IM-Q4):** "Cambio de definición" no tiene término. Afecta a D2.
- **V5 (I-13):** formato de `log.md`. Afecta a D2 (US-007).
- **V6 (G-01, BOQ-03):** línea base y meta de KPI; "en meta" no está definido. Afecta a D4 (US-003).
- **V7 (C-01):** el handoff de ideación declara H3 y H4 como no probadas; el plan de experimentos las da por ejecutadas con datos sintéticos. Afecta a D2 y D3.
- **V8:** US-005 y US-007 están bloqueadas en el DSP-001.
- **V9:** las reglas BR-001 a BR-004 no registran condiciones, estados ni excepciones en sus documentos.

## 6. Preguntas abiertas para revisión humana
1. ¿Un KPI tiene una o varias mediciones, y un objetivo puede tener varios KPI? (IM-Q2)
2. ¿Qué ocurre con un MR cerrado sin aprobar? (RQ-06)
3. ¿Puede el patrocinador delegar la aprobación de release y main? (RQ-05)
4. ¿Se denomina "Cambio de definición" y se añade al glosario? (IM-Q4)
5. ¿Se acepta la clasificación de D2 como Core o se prefiere Supporting?
6. ¿La verificación (D3) forma parte del dominio de gobierno o se mantiene separada?

## 7. Trazabilidad hacia el siguiente paso
T02 debe decidir los límites de contexto. Hipótesis de partida:

- D1 y D4 podrían compartir lenguaje (la Definición y su consulta), con D4 como modelo de lectura.
- D2 tiene un lenguaje propio (cambio, aprobación, estado de publicación) y podría ser un contexto separado.
- D3 consume D1 sin modificarlo.
- D5 queda como sistema externo en el context map (T03).

Un bounded context no equivale a un microservicio; esa decisión es posterior.
