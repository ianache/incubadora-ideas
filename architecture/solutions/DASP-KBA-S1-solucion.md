---
type: DASP
id: "KBA-DASP-S1-001"
title: "DASP — Solución de arquitectura para la KB de KPI, incremento S1"
description: "Solución de arquitectura del incremento S1: definiciones OKF en repositorio Git central, validador de ejemplos, visor de solo lectura y gobierno por MR. Describe qué se decide y qué queda pendiente de decisión (ADR)."
version: "0.1.1"
status: stable
owner: "team:architecture"
classification: internal
tags: [architecture, solucion, kpi, kba]
product: "KBA"
pack: architecture-design
skill: architecture-asr-and-solution-designer
generated:
  by: "architecture-asr-and-solution-designer/0.3.0"
  at: "2026-12-09T00:10:00-05:00"
sources:
  - id: "KBA-ASR-001"
    resource: "architecture/asrs/ASR-KBA-001-integridad-gobierno.md"
    title: "ASR integridad del gobierno"
  - id: "KBA-ASR-002"
    resource: "architecture/asrs/ASR-KBA-002-localizacion-definicion.md"
    title: "ASR localización de definición"
  - id: "KBA-ASR-003"
    resource: "architecture/asrs/ASR-KBA-003-integridad-sin-calculo.md"
    title: "ASR visor sin cálculo"
  - id: "KBA-C4-CTX-001"
    resource: "architecture/views/c4/C4-KBA-S1-contexto.md"
    title: "Vista C4 de contexto (stable)"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "Paquete de alcance DSP-001 (stable)"
related: ["KBA-ASR-001", "KBA-ASR-002", "KBA-ASR-003", "KBA-C4-CTX-001", "DSP-001"]
---

# DASP — Solución de arquitectura, S1

## Componentes lógicos
| Componente | Función | Estado | Fuente |
|---|---|---|---|
| Repositorio Git central | Guarda definiciones OKF versionadas | FACT | BR-001 |
| Validador de ejemplos y enlaces | Verifica fórmulas y enlaces a objetivo y medición | FACT (prototipo sintético) | codebase/analitica-okf/tools/okf_check.py; E4 |
| Visor de solo lectura | Árbol objetivo → KPI, sin cálculo | Requisito; tecnología ASSUMPTION (Node.js/JavaScript) | BR-010; G0 de requisitos |
| Gobierno por MR (git-flow) | Develop abierto; release y main con aprobación | Requisito; imposición técnica UNKNOWN | BR-002; E3 |
| Registro log.md | Historia de cambios publicados | Requisito; formato UNKNOWN | E3 (entrada_log); I-13 |

## Diagrama de la solución

```mermaid
flowchart LR
    subgraph AUTORES["Autores de KPI (equipo BI)"]
        A1["Edición de definiciones OKF en rama feature"]
    end

    subgraph GIT["Repositorio Git central (GitLab)"]
        F["Rama feature"]
        D["Rama develop (abierta)"]
        R["Rama release (aprobación)"]
        M["Rama main (aprobación)"]
        LOG["log.md (historia de cambios)"]
    end

    V{"Validador de ejemplos y enlaces (prototipo sintético)"}
    AP["Aprobación humana en MR (imposición UNKNOWN)"]
    VIS["Visor de solo lectura (tecnología ASSUMPTION)"]

    subgraph LECT["Lectores (analistas BI y usuarios de negocio)"]
        U["Consulta de definiciones de KPI y su árbol objetivo-KPI"]
    end

    A1 -->|"commit y MR"| F
    F -->|"MR hacia develop"| V
    V -->|"pasa"| D
    V -->|"no pasa: corregir"| A1
    D -->|"MR de release"| AP
    AP -->|"aprobado"| R
    R -->|"MR a main"| AP
    AP -->|"aprobado"| M
    M --> LOG
    M -->|"lectura, sin cálculo"| VIS
    VIS --> U
```

Los estados de cada componente (FACT, ASSUMPTION, UNKNOWN) están en la tabla de componentes; las decisiones pendientes, en la sección siguiente.

## Respuesta a los ASR
- KBA-ASR-001 (integridad del gobierno): validador en el flujo de MR y aprobación en release y main. Medida no validada con GitLab real.
- KBA-ASR-002 (localización): visor con enlaces resueltos. Hipótesis H1 sin ejecutar.
- KBA-ASR-003 (sin cálculo): el visor no tiene ningún componente de cálculo de KPI.

## Decisiones pendientes (requieren ADR)
- Tecnología del visor (Node.js/JavaScript, supuesto).
- Mecanismo de imposición de la aprobación en GitLab (protección de ramas o no).
- Formato de la entrada en log.md (I-13).
- Delegación de la aprobación (RQ-05 / IM-Q7).
- Tratamiento de un MR cerrado sin aprobar (RQ-06 / IM-Q8).

## Alternativas
No se han evaluado alternativas formales en este DASP. Las opciones de S2 y S3 quedan fuera de alcance según DSP-001.

## Riesgos
- La imposición del gobierno depende de la configuración de GitLab, no verificada.
- Las medidas de localización son hipótesis.
