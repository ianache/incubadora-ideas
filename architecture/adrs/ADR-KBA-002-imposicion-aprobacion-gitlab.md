---
type: ADR
id: "KBA-ADR-002"
title: "ADR — Imposición técnica de la aprobación de release y main en GitLab"
description: "Decisión pendiente sobre cómo se impone la aprobación de cambios en release y main, y la validación como condición del merge. Estado Propuesto: no hay decisión humana registrada. Recomendación del agente: reglas de protección de ramas más validación obligatoria."
version: "0.1.1"
status: draft
adr_status: Propuesto
owner: "team:architecture"
classification: internal
tags: [architecture, adr, gobierno, gitlab, kba]
product: "KBA"
pack: architecture-design
skill: architecture-decision-governor
generated:
  by: "architecture-decision-governor/0.3.0"
  at: "2026-12-08T18:50:00-05:00"
sources:
  - id: "KBA-ASR-001"
    resource: "architecture/asrs/ASR-KBA-001-integridad-gobierno.md"
    title: "ASR integridad del gobierno (stable)"
  - id: "KBA-DASP-S1-001"
    resource: "architecture/solutions/DASP-KBA-S1-solucion.md"
    title: "DASP — Solución de arquitectura, S1 (stable)"
  - id: "E3"
    resource: "codebase/analitica-okf/results/e3.json"
    title: "Resultado E3 (sintético, merges locales)"
related: ["KBA-ASR-001", "KBA-DASP-S1-001", "BR-002"]
---

# ADR — Imposición de la aprobación en GitLab

- **Estado:** Propuesto
- **Fecha:** 2026-12-08
- **Decisor:** [PENDIENTE: persona responsable con nombre]
- **ASR relacionados:** KBA-ASR-001 (integridad del gobierno)
- **Depende de / Reemplaza a:** — / —

## Contexto y drivers

- Ningún cambio de definición llega a main sin validación y aprobación registradas. Fuente: KBA-ASR-001.
- Los cambios entran por merge request a develop, con git-flow; release y main requieren aprobación del patrocinador. Fuente: BR-002; KBA-ASR-001.
- E3 registra que la regla de aprobación no se impone técnicamente hoy. Fuente: codebase/analitica-okf/results/e3.json; KBA-ASR-001 (INFERENCE).
- Un único aprobador puede ser cuello de botella. Fuente: KBA-ASR-001, riesgos.

## Escenarios de calidad afectados

| ID | Atributo | Fuente | Estímulo | Artefacto | Entorno | Respuesta | Medida | Prioridad |
|---|---|---|---|---|---|---|---|---|
| QA-01 | Integridad del gobierno | BI Analyst | Propone un cambio de definición por MR a develop | Rama main | Operación normal con git-flow | El cambio llega a main solo tras validación y aprobación de release y main | 100 % de cambios en main con validación pasada y aprobación registrada (KBA-ASR-001) | Alta |
| QA-02 | Delegación de la aprobación | Patrocinador | Delega la aprobación de release o main | Reglas de aprobación | Operación normal | La delegación queda registrada y no rompe QA-01 | Fuera de S1: sin delegación (decisión de human:ianache, 2026-12-09, RQ-05 / IM-Q7) | Media |
| QA-03 | Disponibilidad del aprobador | Equipo BI | Único aprobador no disponible | Flujo de release | Operación normal | El cambio espera o se escala sin saltarse la aprobación | [PENDIENTE: arquitecto] | Media |

## Opciones consideradas

Las opciones y sus pros y contras son una reconstrucción del agente a partir del DASP y del ASR. El decisor no registró el análisis de alternativas.

- **O1. Protección de ramas con aprobaciones requeridas en release y main, más validación obligatoria** como comprobación requerida del MR.
- **O2. Validación en CI sin bloqueo** (comprobación informativa) y aprobación por disciplina del equipo.
- **O3. Sin imposición técnica** (estado actual según E3).
- **O4. No hacer nada**: equivale a O3.

## Decisión

No hay decisión registrada. Estado: Propuesto, pendiente de decisión humana.

Recomendación del agente (no es decisión): O1, porque es la única opción que hace verificable QA-01 por configuración del repositorio. Su disponibilidad depende del plan de GitLab en uso (VP-01), no verificado.

## Representación visual

```mermaid
flowchart LR
    E01["E01 Rama feature<br/>cambio de definición"]
    E02["E02 Validador de ejemplos y enlaces<br/>comprobación requerida"]
    E03["E03 Rama develop"]
    E04{{"E04 Regla de aprobación<br/>release y main"}}
    E05["E05 Rama release"]
    E06["E06 Rama main"]
    E07["E07 Registro log.md"]
    E08["E08 Lista de aprobadores<br/>patrocinador o delegados"]
    VP01{{"VP-01 Plan de GitLab"}}
    VP02{{"VP-02 Delegación de aprobadores"}}

    E01 -->|"MR"| E02
    E02 -->|"pasa"| E03
    E02 -->|"no pasa"| E01
    E03 -->|"MR"| E04
    E04 -->|"aprobado"| E05
    E05 -->|"MR"| E04
    E04 -->|"aprobado"| E06
    E06 --> E07
    E08 -->|"aprueba"| E04
    VP01 -.-> E04
    VP02 -.-> E08

    classDef vp fill:#fff4cc,stroke:#b38f00,stroke-dasharray: 4 2;
    class VP01,VP02 vp;
```

### Catálogo de elementos

| ID | Elemento | Descripción | ¿Punto de variación? | VP | Trazabilidad |
|---|---|---|---|---|---|
| E01 | Rama feature | Contiene el cambio de definición | No | — | BR-002 |
| E02 | Validador de ejemplos y enlaces | Comprobación de validación previa al merge | No | — | KBA-DASP-S1-001; E4 |
| E03 | Rama develop | Integración abierta | No | — | BR-002 |
| E04 | Regla de aprobación en release y main | Impone la aprobación humana | Sí | VP-01 | QA-01 |
| E05 | Rama release | Paso intermedio con aprobación | No | — | BR-002 |
| E06 | Rama main | Estado publicado; único destino para el visor | No | — | KBA-ASR-001 |
| E07 | Registro log.md | Historia de cambios publicados | No | — | I-13; ADR-KBA-003 |
| E08 | Lista de aprobadores | Patrocinador o delegados que aprueban | Sí | VP-02 | QA-02; QA-03 |

### Puntos de variación

| ID | Dimensión de variación | Variantes | Momento de vinculación | Valor por defecto | Responsable | Relación ATAM |
|---|---|---|---|---|---|---|
| VP-01 | Capacidad de imposición del plan de GitLab | Reglas de protección y aprobaciones requeridas disponibles; solo comprobaciones informativas | despliegue | [PENDIENTE: arquitecto] | [PENDIENTE: arquitecto] | R-01 |
| VP-02 | Lista de aprobadores para release y main | Patrocinador único; delegación a aprobadores designados | ejecución | Patrocinador único (BRISK-02) | Patrocinador único en S1 (decisión de human:ianache, 2026-12-09, RQ-05) | S-01; T-01 |

## Evaluación ATAM

| Tipo | ID | Descripción | Escenario | Atributos en conflicto | Mitigación o condición |
|---|---|---|---|---|---|
| Sensibilidad | S-01 | La lista de aprobadores afecta a la disponibilidad del flujo, no a la integridad | QA-03 | Disponibilidad vs. control | RQ-05 resuelta el 2026-12-09: sin delegación en S1; VP-02 queda con patrocinador único |
| Compromiso | T-01 | Aprobación requerida mejora QA-01 y reduce la velocidad de publicación | QA-01; QA-03 | Integridad vs. velocidad | Aceptar la espera de aprobación como coste de S1 |
| Riesgo | R-01 | Sin plan que soporte reglas de aprobación, QA-01 queda sin imposición técnica | QA-01 | Integridad vs. disciplina | Confirmar el plan de GitLab antes de fijar VP-01 |
| No-riesgo | N-01 | El validador previo al merge se evaluó en E4 con 15 de 15 errores sembrados detectados | QA-01 | — | Evidencia sintética; no sustituye a MR reales |

## Consecuencias

- **Positivas:** QA-01 verificable por configuración de GitLab; la validación queda como condición del merge.
- **Negativas y riesgos:** la aprobación única es un cuello de botella; la delegación depende de RQ-05.
- **Impacto en pruebas:** verificar con MR reales en GitLab que el merge a main queda bloqueado sin aprobación.

## Riesgos, dependencias y preguntas abiertas

- RQ-05 / IM-Q7: delegación de la aprobación de release y main. Resuelta el 2026-12-09: sin delegación en S1. Decide human:ianache; registrada en la KB de calidad (run KBQ-ACP-001-QR-2026-12-09).
- RQ-06 / IM-Q8: resuelta el 2026-12-09: un MR cerrado sin aprobar es terminal y se descarta.
- Disponibilidad de reglas de aprobación en el plan de GitLab: UNKNOWN.

## Evidencia y procedencia

- FACT: BR-002 y KBA-ASR-001 definen el flujo de MR y la aprobación.
- FACT (sintético): E3 registra que la regla no se impone; E4 detecta 15 de 15 errores sembrados.
- INFERENCE: O1 es la única opción que hace verificable QA-01 por configuración.
- UNKNOWN: plan de GitLab y delegación de aprobadores.
