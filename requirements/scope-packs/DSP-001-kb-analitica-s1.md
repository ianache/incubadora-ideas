---
type: DSP
id: "DSP-001"
title: "DSP-001 — KB de KPI trazable, incremento S1"
description: "Paquete de alcance candidato para el incremento S1 (definiciones OKF, árbol objetivo → KPI de solo lectura, gobierno por MR y ejemplos verificables). Delimita 9 historias, 3 épicas y sus exclusiones; no asigna Sprint."
version: "0.1.2"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [requirements, dsp, kpi, kba]
product: "KBA"
pack: requirements-engineering
skill: af-requirements-pack-publisher
scope_state: READY_FOR_SPRINT_SELECTION
generated:
  by: "af-requirements-pack-publisher/1.5.0"
  at: "2026-12-08T23:55:00-05:00"
sources:
  - id: "rcp-001"
    resource: requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md
    title: "Requirements Context Pack S1 (stable)"
  - id: "imp-001"
    resource: requirements/impact-analysis/IMP-KBA-S1-001-analisis-impacto.md
    title: "Análisis de impacto IMP-KBA-S1-001 (stable)"
  - id: "bcp-001"
    resource: business/context-packs/BCP-001-kb-analitica-kpi.md
    title: "Business Context Pack BCP-001 (stable, G6 de negocio)"
related: ["RCP-001", "IMP-KBA-S1-001", "BCP-001", "RCP-001-EPC-001", "RCP-001-EPC-002", "RCP-001-EPC-003"]
---

# DSP-001 — KB de KPI trazable, incremento S1

> Paquete de alcance **candidato** (Development Scope Pack). No es una fuente de verdad de negocio: el contexto está en el RCP y el comportamiento en cada User Story. No asigna Sprint; eso lo hace el SSP.

## Alcance e identidad
- **ID:** `DSP-001`
- **Producto:** KBA
- **Estado del alcance:** `DRAFT` → `READY_FOR_SPRINT_SELECTION` solo con aprobación humana.
- **Sprint:** sin SSP todavía.
- **Responsable de negocio:** human:ianache (patrocinador).

## Objetivo
Entregar definiciones de KPI versionadas en un repositorio central, con árbol objetivo → KPI de solo lectura, gobierno de cambios por merge request y ejemplos verificables, sin cálculo de valores de KPI (BR-010).

## RCP de origen
| ID | Documento | Estado | Ruta |
|---|---|---|---|
| RCP-001 | Requirements Context Pack S1 | stable | requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md |

## Historias incluidas
| ID | Historia | Actor | Plataforma | Prioridad | Preparación (DoR) | Validación PO | Criterios |
|---|---|---|---|---|---|---|---|
| RCP-001-US-001 | Consultar la definición de un KPI | BI Analyst | N/A (OKF) | Por definir | Parcial: campos de la definición sin definir | Pendiente | 3 |
| RCP-001-US-002 | Ver objetivo y medición vinculados a un KPI | BI Analyst | N/A (OKF) | Por definir | Parcial: IM-Q2 resuelta el 2026-12-09 (historia por actualizar) | Pendiente | 3 |
| RCP-001-US-003 | Explorar el árbol objetivo → KPI en solo lectura | Business User | N/A (OKF) | Por definir | Parcial: "en meta" sin BOQ-03; H2 no ejecutada | Pendiente | 3 |
| RCP-001-US-004 | Proponer un cambio por MR a develop | BI Analyst | N/A (git) | Por definir | Parcial: H3 solo local (RQ-03 decidida) | Pendiente | 3 |
| RCP-001-US-005 | Aprobar el paso de develop a release y a main | Patrocinador | N/A (git) | Por definir | **Bloqueada**: mecanismo que impide la aprobación por otros usuarios (CA-3); RQ-05 / IM-Q7 e IM-Q8 / RQ-06 resueltas el 2026-12-09 | Pendiente | 4 |
| RCP-001-US-006 | Retirar un KPI con sustituto | BI Analyst | N/A (OKF) | Por definir | Parcial: consultas a KPI retirado sin definir | Pendiente | 3 |
| RCP-001-US-007 | Registrar cada cambio en log.md | BI Analyst | N/A (git) | Por definir | **Bloqueada**: formato de log.md (G-05, I-13) | Pendiente | 3 |
| RCP-001-US-008 | Verificar que los ejemplos reproducen su valor | BI Analyst | N/A (OKF) | Por definir | Parcial: canal de reporte; H4 solo sintética | Pendiente | 3 |
| RCP-001-US-009 | Detectar enlaces rotos a objetivo y medición | BI Analyst | N/A (OKF) | Por definir | Parcial: H4 solo sintética | Pendiente | 3 |

Total: 9 historias, 28 criterios de aceptación. 7 historias elegibles para selección y 2 bloqueadas (US-005, US-007).

Épicas: RCP-001-EPC-001 (consulta y navegación: US-001 a 003), RCP-001-EPC-002 (gobierno por MR: US-004 a 007), RCP-001-EPC-003 (verificación con ejemplos: US-008 y 009).

## Trabajo excluido
| Trabajo | Historia | Motivo |
|---|---|---|
| Lectura de GitLab y horas por colaborador (S2) | — | Fuera de S1 (RCP-001, G-11; I-14) |
| Cálculo de valores de KPI | — | Prohibido en S1 (BR-010) |
| Registro de horas (BR-005 a BR-008, BR-011) | — | Pertenece a S2 y a BCAP-002 |
| Componentes C03, C04, C07, C08, C09, C11 | — | Fuera de S1 (RCP-001) |

## Trazabilidad por criterio
| Historia | Reglas BR | Evidencia de prueba | Estado |
|---|---|---|---|
| US-001 | BR-001, BR-003, BR-010 | Sin caso de prueba (TC no existe) | Pendiente |
| US-002 | BR-003 | Sin caso de prueba; IM-Q2 resuelta el 2026-12-09 | Pendiente |
| US-003 | BR-010, BO-001 | H2 no ejecutada (E2, requiere participantes) | Pendiente |
| US-004 | BR-001, BR-002, BSN-001 | E3 sintético (merges locales) | Parcial |
| US-005 | BR-002, BSN-001 | Ninguna; bloqueada | Bloqueada |
| US-006 | BR-002, BR-004 | E3 sintético (retirada) | Parcial |
| US-007 | BR-002 | E3 sintético (entrada_log, por palabra clave); formato indefinido | Bloqueada |
| US-008 | BR-010 | E4 sintético (15/15) | Parcial |
| US-009 | BR-003 | E4 sintético (casos objetivo y medición) | Parcial |

## Dependencias y restricciones
- Orden interno sugerido: US-001 → US-002 → US-003 (EPC-001); US-004 → US-006 (EPC-002); US-008 → US-009 (EPC-003).
- US-004 depende de US-008 y US-009 para verificar antes de abrir el MR.
- US-005 depende de US-004. US-007 depende de US-005.
- Restricciones: git-flow con develop abierto a colaboradores y release/main solo human:ianache (BR-002); sin fuentes de datos reales (G0); visor en Node.js/JavaScript (G0).

## Evidencia de QA y aceptación
- Ninguna historia tiene casos de prueba (TC) diseñados. La evidencia es sintética: E3 y E4 en `codebase/analitica-okf/results/`.
- Validación con usuarios: H1 y H2 no ejecutadas. H3 y H4 ejecutadas solo en sintético.
- Criterios que necesitan datos o decisiones fuera del paquete: US-005 (mecanismo de imposición; RQ-05 resuelta), US-007 (log.md), US-003 (BOQ-03).

## Entrega al equipo o proveedor
- Implementar el visor de solo lectura y las verificaciones de ejemplos en Node.js/JavaScript.
- Evidencia a entregar: salida del validador de ejemplos y registro de merges de prueba.
- Un cambio de alcance fuera de este paquete se eleva al patrocinador y se registra en "Cambios posteriores a la aprobación".

## Preguntas abiertas y bloqueos
| ID | Pregunta | Responsable | Prioridad |
|---|---|---|---|
| RQ-05 / IM-Q7 | Delegación de la aprobación de release y main | human:ianache | Resuelta 2026-12-09: sin delegación en S1 |
| RQ-06 / IM-Q8 | Regla para MR cerrado sin aprobar | human:ianache | Resuelta 2026-12-09: terminal, se descarta |
| RQ-02 | Reclutamiento de participantes para E0 a E2 | human:ianache | Media (H1 y H2) |
| RQ-04 | Fuentes adicionales autorizadas | human:ianache | Baja |
| I-13 | Formato de la entrada en log.md | team:bi-analytics | Alta (bloquea US-007) |
| IM-Q2 | Cardinalidad KPI–objetivo y KPI–medición | human:ianache | Resuelta 2026-12-09: 1 objetivo y 1 medición por KPI |
| BOQ-03 | Línea base y meta de KPI | team:bi-analytics | Media (US-003) |
| I-01 a I-04 | Contradicciones en documentos stable y en experiment-plan.md | team:bi-analytics | Resuelta 2026-12-09 en documentos fuente (RCP-001 0.1.1, requirements-handoff.md, handoff.yaml, experiment-plan.md); IMP-KBA-S1-001 actualizado a 0.1.1 |

## Preparación del paquete
- Resultado de gates: G1 aprobado con condiciones; G2 aprobado con condiciones (línea base de BCP-001); G3 aprobado con condiciones; G4 aprobado con condiciones (T03 NOT_READY, US-005 y US-007 bloqueadas); G5 aprobado con condiciones.
- Línea base de negocio: BCP-001 (stable, G6 de negocio). BO-001, BR-001 a BR-011, IMD-001 y BSN-001 citados por ID, no redefinidos.
- Riesgos aceptados por una persona: validación solo sintética (H3 y H4); decisiones de gobierno RQ-05 y RQ-06 resueltas el 2026-12-09; mecanismo de imposición pendiente.

## Definition of Ready
Para pasar a `READY_FOR_SPRINT_SELECTION`:
1. Aprobación humana de G6: registrada en el run (human:ianache, 2026-12-09).
2. US-005 y US-007 fuera del paquete, o desbloqueadas por el mecanismo de imposición (RQ-05 y RQ-06 resueltas) e I-13.
3. Corrección de las contradicciones I-01 a I-04: cumplido en los documentos fuente (2026-12-09). IMP-KBA-S1-001 actualizado a 0.1.1 (2026-12-09).
4. Historias en la forma Dado/Cuando/Entonces o aceptación explícita de la excepción.

## Definition of Done
- Visor de solo lectura en Node.js/JavaScript con árbol objetivo → KPI.
- Validador de ejemplos con 15 de 15 errores sembrados detectados y control sin falsos positivos.
- Merges de prueba con entrada en log.md (cuando se defina el formato).

## Cambios posteriores a la aprobación
- 2026-12-09: se resuelven IM-Q2, RQ-05 / IM-Q7 y RQ-06 / IM-Q8 por decisión de human:ianache (run KBQ-ACP-001-QR-2026-12-09). No cambia el alcance.

## Historial
| Fecha | Cambio |
|---|---|
| 2026-12-09 | 0.1.2: IMP-KBA-S1-001 actualizado a 0.1.1; se refleja la aprobación de G6 (status stable, scope_state READY_FOR_SPRINT_SELECTION). US-005 y US-007 siguen bloqueadas (I-13 y mecanismo de imposición). |
| 2026-12-08 | Versión inicial del DSP-001 (T05, sin aprobación humana). |
