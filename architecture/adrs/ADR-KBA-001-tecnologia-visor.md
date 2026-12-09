---
type: ADR
id: "KBA-ADR-001"
title: "ADR — Tecnología y forma de despliegue del visor de solo lectura"
description: "Decisión pendiente sobre cómo se construye y publica el visor de solo lectura de S1. Estado Propuesto: no hay decisión humana registrada. Recomendación del agente: visor estático generado desde el repositorio."
version: "0.1.0"
status: stable
adr_status: Propuesto
owner: "team:architecture"
classification: internal
tags: [architecture, adr, visor, kba]
product: "KBA"
pack: architecture-design
skill: architecture-decision-governor
generated:
  by: "architecture-decision-governor/0.3.0"
  at: "2026-12-08T18:50:00-05:00"
sources:
  - id: "KBA-DASP-S1-001"
    resource: "architecture/solutions/DASP-KBA-S1-solucion.md"
    title: "DASP — Solución de arquitectura, S1 (stable)"
  - id: "KBA-ASR-002"
    resource: "architecture/asrs/ASR-KBA-002-localizacion-definicion.md"
    title: "ASR localización de la definición (stable)"
  - id: "KBA-ASR-003"
    resource: "architecture/asrs/ASR-KBA-003-integridad-sin-calculo.md"
    title: "ASR el visor no calcula valores de KPI (stable)"
  - id: "KBA-C4-CTX-001"
    resource: "architecture/views/c4/C4-KBA-S1-contexto.md"
    title: "Vista C4 de contexto (stable)"
related: ["KBA-DASP-S1-001", "KBA-ASR-002", "KBA-ASR-003", "KBA-C4-CTX-001"]
---

# ADR — Tecnología y despliegue del visor de solo lectura

- **Estado:** Propuesto
- **Fecha:** 2026-12-08
- **Decisor:** [PENDIENTE: persona responsable con nombre]
- **ASR relacionados:** KBA-ASR-002 (localización), KBA-ASR-003 (sin cálculo)
- **Depende de / Reemplaza a:** — / —

## Contexto y drivers

- Un visor de solo lectura muestra el árbol objetivo → KPI con definición, objetivo y medición enlazados. Fuente: KBA-DASP-S1-001, componente "Visor de solo lectura".
- El visor no calcula valores de KPI en S1. Fuente: KBA-ASR-003 y BR-010.
- Los analistas BI y los usuarios de negocio son los lectores. Fuente: KBA-C4-CTX-001.
- La tecnología Node.js/JavaScript es un supuesto del DASP, no una decisión. Fuente: KBA-DASP-S1-001 (ASSUMPTION).

## Escenarios de calidad afectados

| ID | Atributo | Fuente | Estímulo | Artefacto | Entorno | Respuesta | Medida | Prioridad |
|---|---|---|---|---|---|---|---|---|
| QA-01 | Integridad (no cálculo) | Business User | Abre el visor | Visor de solo lectura | Operación normal | Muestra definiciones, objetivos y mediciones sin valores calculados | 0 valores de KPI calculados (KBA-ASR-003) | Alta |
| QA-02 | Usabilidad (localización) | BI Analyst | Busca definición, objetivo y medición de un KPI | Visor con enlaces resueltos | Operación normal | Muestra los tres datos enlazados | Hipótesis H1: ≥ 80 % en < 2 min, no validada (KBA-ASR-002) | Alta |
| QA-03 | Costo de operación y mantenimiento | Equipo BI | Debe mantener el visor tras S1 | Pipeline del visor | Operación normal | Publicación y actualización del visor sin servidor propio | [PENDIENTE: arquitecto] | Media |

## Opciones consideradas

Las opciones y sus pros y contras son una reconstrucción del agente a partir del DASP y de los ASR. El decisor no registró el análisis de alternativas.

- **O1. Visor estático generado desde el repositorio** (Node.js/JavaScript, supuesto del DASP): un proceso de CI lee las definiciones OKF y publica páginas estáticas de solo lectura. Sin servidor de aplicación. Sin motor de cálculo.
- **O2. Aplicación web con servidor propio**: backend que lee el repositorio y sirve las páginas. Más superficie de operación. Sin ventaja demostrada para S1.
- **O3. Sin visor: el propio repositorio como visor** (navegación de Markdown en GitLab). No requiere construcción, pero no resuelve el árbol objetivo → KPI ni la localización de QA-02 sin trabajo adicional.
- **O4. No hacer nada**: equivale a O3 en S1.

## Decisión

No hay decisión registrada. Estado: Propuesto, pendiente de decisión humana.

Recomendación del agente (no es decisión): O1, porque no incluye servidor de aplicación ni motor de cálculo, cumple QA-01 por construcción y mantiene QA-02 con el árbol enlazado. La validez de O1 depende de confirmar con el equipo BI que Node.js/JavaScript es aceptable (VP-01).

## Representación visual

```mermaid
flowchart LR
    E01["E01 Repositorio Git<br/>definiciones OKF (fuente de verdad)"]
    E02["E02 Pipeline CI<br/>validador y generador"]
    E03["E03 Visor estático publicado<br/>solo lectura, sin cálculo"]
    E04["E04 Analista BI<br/>lector"]
    E05["E05 Business User<br/>lector"]
    VP01{{"VP-01 Tecnología del generador"}}
    VP02{{"VP-02 Destino de publicación"}}

    E04 -->|"consulta"| E03
    E05 -->|"consulta"| E03
    E01 -->|"lee definiciones"| E02
    E02 -->|"genera páginas"| E03
    VP01 -.-> E02
    VP02 -.-> E03

    classDef vp fill:#fff4cc,stroke:#b38f00,stroke-dasharray: 4 2;
    class VP01,VP02 vp;
```

### Catálogo de elementos

| ID | Elemento | Descripción | ¿Punto de variación? | VP | Trazabilidad |
|---|---|---|---|---|---|
| E01 | Repositorio Git | Guarda definiciones OKF versionadas; fuente de verdad | No | — | KBA-DASP-S1-001 |
| E02 | Pipeline CI | Valida y genera el visor desde el repositorio | Sí | VP-01 | KBA-DASP-S1-001; QA-01 |
| E03 | Visor estático publicado | Árbol objetivo → KPI, sin cálculo | Sí | VP-02 | KBA-ASR-002; KBA-ASR-003 |
| E04 | Analista BI | Lector principal | No | — | KBA-C4-CTX-001 |
| E05 | Business User | Lector de definiciones | No | — | KBA-C4-CTX-001 |

### Puntos de variación

| ID | Dimensión de variación | Variantes | Momento de vinculación | Valor por defecto | Responsable | Relación ATAM |
|---|---|---|---|---|---|---|
| VP-01 | Tecnología del generador | Node.js/JavaScript; otra tecnología de generación estática | construcción | Node.js/JavaScript (supuesto) | [PENDIENTE: arquitecto] | T-01; R-01 |
| VP-02 | Destino de publicación | Páginas de GitLab; servidor interno del equipo | despliegue | [PENDIENTE: arquitecto] | [PENDIENTE: arquitecto] | QA-03 |

## Evaluación ATAM

| Tipo | ID | Descripción | Escenario | Atributos en conflicto | Mitigación o condición |
|---|---|---|---|---|---|
| Sensibilidad | S-01 | La elección de tecnología no afecta a la integridad (sin cálculo) si el generador solo lee y escribe páginas | QA-01 | — | Verificar en E4 que el generador no incorpora cálculo |
| Compromiso | T-01 | O1 reduce superficie de operación (sin servidor) a costa de un paso de construcción en CI | QA-03 | Costo de operación vs. complejidad de pipeline | Medir tiempo de publicación cuando exista el primer despliegue |
| Riesgo | R-01 | El stack Node.js/JavaScript es un supuesto no confirmado con el equipo BI | QA-03 | Adopción vs. preferencia del equipo | Confirmar con el equipo BI antes de fijar VP-01 |
| No-riesgo | N-01 | Ninguna opción incluye motor de cálculo de KPI | QA-01 | — | Cumple QA-01 por diseño de las cuatro opciones |

## Consecuencias

- **Positivas:** sin servidor de aplicación en O1; el cumplimiento de QA-01 es verificable por inspección de la salida.
- **Negativas y riesgos:** O1 depende de un pipeline de construcción; la tecnología elegida no está confirmada.
- **Impacto en pruebas:** verificar la ausencia de cálculo en la salida generada (QA-01); la medida de QA-02 requiere E0 y E1.

## Riesgos, dependencias y preguntas abiertas

- Decisión humana pendiente sobre VP-01 y VP-02. Quién decide: [PENDIENTE: arquitecto]. Cómo se confirma: registro de decisión con `approve-gate` de G3 o ADR posterior en estado Aceptado.
- QA-03 sin medida: [PENDIENTE: arquitecto].
- La medida de QA-02 es hipótesis (KBA-ASR-002); depende de E0.

## Evidencia y procedencia

- FACT: el DASP declara el visor de solo lectura sin cálculo (KBA-DASP-S1-001; BR-010).
- ASSUMPTION: Node.js/JavaScript como tecnología (KBA-DASP-S1-001).
- INFERENCE: O1 cumple QA-01 por construcción; no verificado con código.
- UNKNOWN: preferencia de tecnología del equipo BI; medida de QA-03.
