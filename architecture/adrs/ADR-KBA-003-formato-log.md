---
type: ADR
id: "KBA-ADR-003"
title: "ADR — Formato de la entrada en log.md por cambio publicado"
description: "Decisión pendiente sobre la estructura de la entrada de log.md por cambio publicado en main (I-13). Estado Propuesto: no hay decisión humana registrada. Recomendación del agente: entrada estructurada generada en el merge a main."
version: "0.1.0"
status: stable
adr_status: Propuesto
owner: "team:architecture"
classification: internal
tags: [architecture, adr, log, trazabilidad, kba]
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
  - id: "IMP-KBA-S1-001"
    resource: "requirements/impact-analysis/IMP-KBA-S1-001-analisis-impacto.md"
    title: "Análisis de impacto IMP-KBA-S1-001 (stable)"
  - id: "E3"
    resource: "codebase/analitica-okf/results/e3.json"
    title: "Resultado E3 (sintético, merges locales)"
related: ["KBA-ASR-001", "KBA-DASP-S1-001", "KBA-ADR-002"]
---

# ADR — Formato de la entrada en log.md

- **Estado:** Propuesto
- **Fecha:** 2026-12-08
- **Decisor:** [PENDIENTE: persona responsable con nombre]
- **ASR relacionados:** KBA-ASR-001 (integridad y trazabilidad del gobierno)
- **Depende de / Reemplaza a:** KBA-ADR-002 (imposición de la aprobación, de la que depende quién firma la entrada) / —

## Contexto y drivers

- El DASP incluye un registro `log.md` con la historia de cambios publicados. Fuente: KBA-DASP-S1-001, componente "Registro log.md".
- El formato de la entrada no está definido. Fuente: IMP-KBA-S1-001, impacto I-13 (UNKNOWN).
- E3 registró una entrada de log en pruebas con merges locales. Fuente: codebase/analitica-okf/results/e3.json (FACT sintético).
- Cada cambio en main debe tener validación y aprobación registradas. Fuente: KBA-ASR-001.

## Escenarios de calidad afectados

| ID | Atributo | Fuente | Estímulo | Artefacto | Entorno | Respuesta | Medida | Prioridad |
|---|---|---|---|---|---|---|---|---|
| QA-01 | Trazabilidad | Patrocinador | Revisa qué cambió en la KB y quién lo aprobó | log.md | Operación normal | Encuentra cada cambio publicado con su aprobador | [PENDIENTE: arquitecto] | Alta |
| QA-02 | Legibilidad | BI Analyst | Consulta la historia de un KPI | log.md | Operación normal | Identifica el cambio y su motivo sin abrir el MR | [PENDIENTE: arquitecto] | Media |
| QA-03 | Integridad | Equipo BI | Se publica un cambio en main | log.md | Operación normal | Existe una entrada por cada cambio publicado | 100 % de cambios en main con entrada (propuesta del agente, no validada) | Alta |

## Opciones consideradas

Las opciones y sus pros y contras son una reconstrucción del agente a partir del DASP y de IMP-KBA-S1-001. El decisor no registró el análisis de alternativas.

- **O1. Entrada libre por commit**: el autor escribe una línea en log.md en cada MR.
- **O2. Entrada estructurada en el merge a main**: campos fijos (fecha, identificador del artefacto, versión, tipo de cambio, MR, aprobador), generada o validada en la comprobación del merge.
- **O3. Log derivado del historial de Git** (`git log`) sin archivo mantenido a mano.
- **O4. No hacer nada**: no hay log.md en S1.

## Decisión

No hay decisión registrada. Estado: Propuesto, pendiente de decisión humana.

Recomendación del agente (no es decisión): O2, porque es la única opción que cumple QA-01 (aprobador visible) y QA-03 (una entrada por cambio publicado) sin depender de la memoria del autor. Su coste es un paso de validación en el merge a main, que depende de KBA-ADR-002.

## Representación visual

```mermaid
sequenceDiagram
    participant E01 as "E01 Analista BI"
    participant E02 as "E02 Repositorio Git"
    participant E03 as "E03 Validador"
    participant E04 as "E04 Aprobador"
    participant E05 as "E05 Registro log.md"

    E01->>E02: "MR a develop"
    E02->>E03: "ejecuta validación"
    E03-->>E02: "resultado"
    E02->>E04: "solicita aprobación de release y main"
    E04-->>E02: "aprueba"
    E02->>E05: "escribe entrada en merge a main (VP-01)"
```

### Catálogo de elementos

| ID | Elemento | Descripción | ¿Punto de variación? | VP | Trazabilidad |
|---|---|---|---|---|---|
| E01 | Analista BI | Propone el cambio | No | — | KBA-ASR-001 |
| E02 | Repositorio Git | Gestiona MR y ramas | No | — | BR-002 |
| E03 | Validador | Comprueba ejemplos y enlaces antes del merge | No | — | KBA-DASP-S1-001 |
| E04 | Aprobador | Patrocinador o delegado | Sí | VP-02 | KBA-ADR-002 |
| E05 | Registro log.md | Historia de cambios publicados | Sí | VP-01 | I-13 |

### Puntos de variación

| ID | Dimensión de variación | Variantes | Momento de vinculación | Valor por defecto | Responsable | Relación ATAM |
|---|---|---|---|---|---|---|
| VP-01 | Momento de escritura de la entrada | Autor en el MR; automática en el merge a main | construcción | [PENDIENTE: arquitecto] | [PENDIENTE: arquitecto] | T-01 |
| VP-02 | Identidad del aprobador registrado | Patrocinador único; delegado designado | ejecución | Patrocinador único | [PENDIENTE: decisión RQ-05] | S-01 |

## Evaluación ATAM

| Tipo | ID | Descripción | Escenario | Atributos en conflicto | Mitigación o condición |
|---|---|---|---|---|---|
| Sensibilidad | S-01 | El aprobador registrado depende de RQ-05; cambiarlo no altera el formato | QA-01 | — | Resolver RQ-05 antes de fijar campos |
| Compromiso | T-01 | Entrada automática mejora QA-03 y añade un paso al merge | QA-03 | Trazabilidad vs. complejidad de CI | Empezar con entrada manual validada si CI no está lista |
| Riesgo | R-01 | Entrada manual (O1) puede omitirse y romper QA-03 | QA-03 | Trazabilidad vs. disciplina | Validar presencia de entrada en la comprobación del merge |
| No-riesgo | N-01 | El formato no altera los datos de KPI ni el cálculo | QA-01 | — | No aplica a KBA-ASR-003 |

## Consecuencias

- **Positivas:** trazabilidad de cada cambio publicado; cierra I-13 si se acepta.
- **Negativas y riesgos:** O2 añade un paso de validación; el formato de campos debe mantenerse en sincronía con el validador.
- **Impacto en pruebas:** verificar que cada cambio de prueba en main genera una entrada con todos los campos.

## Riesgos, dependencias y preguntas abiertas

- I-13: formato de la entrada. Quién decide: [PENDIENTE: arquitecto]. Cómo se confirma: aceptación de este ADR.
- Depende de KBA-ADR-002 para la identidad del aprobador.
- RQ-05 / IM-Q7: delegación del aprobador.
- QA-01, QA-02 y QA-03 sin medida validada: [PENDIENTE: arquitecto].

## Evidencia y procedencia

- FACT: el DASP incluye el componente log.md (KBA-DASP-S1-001).
- FACT (sintético): E3 registró una entrada de log en pruebas locales (codebase/analitica-okf/results/e3.json).
- UNKNOWN: formato de campos y preferencia del equipo (I-13).
- INFERENCE: O2 es la única opción que cumple QA-01 sin depender de la memoria del autor.
