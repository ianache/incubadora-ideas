---
type: C4
id: "KBA-C4-CTX-001"
title: "Vista C4 de contexto — KB de KPI trazable, incremento S1"
description: "Contexto del sistema de definiciones de KPI en un repositorio Git central, con sus actores, sistemas externos y relaciones. Separa hechos, inferencias, supuestos y desconocidos. No describe contenedores ni componentes internos."
version: "0.1.0"
status: stable
owner: "team:architecture"
classification: internal
tags: [architecture, c4, contexto, kpi, kba]
product: "KBA"
pack: architecture-design
skill: architecture-context-and-evidence-designer
generated:
  by: "architecture-context-and-evidence-designer/0.3.0"
  at: "2026-12-08T23:58:00-05:00"
sources:
  - id: "RCP-001"
    resource: "requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md"
    title: "Requirements Context Pack S1 (stable)"
  - id: "DSP-001"
    resource: "requirements/scope-packs/DSP-001-kb-analitica-s1.md"
    title: "Paquete de alcance DSP-001 (stable)"
  - id: "IMP-KBA-S1-001"
    resource: "requirements/impact-analysis/IMP-KBA-S1-001-analisis-impacto.md"
    title: "Análisis de impacto (stable)"
  - id: "BSN-001"
    resource: "business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md"
    title: "Escenario BSN-001 (stable)"
  - id: "IMD-001"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información IMD-001 (stable)"
related: ["RCP-001", "DSP-001", "IMP-KBA-S1-001", "BSN-001", "IMD-001"]
---

# Vista C4 de contexto — KB de KPI trazable, S1

## Alcance
Sistema: la base de conocimiento de KPI (definiciones OKF en un repositorio Git central) y su visor de solo lectura. Nivel C4 1 (contexto). Sin contenedores ni componentes.

## Actores
| Actor | Rol | Tipo de afirmación | Fuente |
|---|---|---|---|
| BI Analyst | Propone y consulta definiciones; abre merge requests a develop | Hecho | RCP-001 (EVD-01, EVD-02); DSP-001 |
| Business User | Consulta el árbol objetivo → KPI en el visor | Hecho | RCP-001; US-003 |
| Patrocinador (human:ianache) | Aprueba merge requests a release y main | Hecho (declaración); delegación pendiente | BR-002; RQ-05 / IM-Q7 |
| Equipos de producto | Productores de mediciones; no definen KPI | Hecho | BCP-001 §4 |

## Sistemas
| Sistema | Rol | Tipo | Fuente |
|---|---|---|---|
| KB de KPI (repositorio Git central) | Guarda definiciones versionadas; aplica git-flow | Sistema en alcance | RCP-001; BR-001 |
| Visor de solo lectura | Muestra el árbol objetivo → KPI; no calcula valores | Sistema en alcance (contenedor pendiente) | BR-010; US-003 |
| Repositorios GitLab de producto | Fuente de mediciones; fuera de S1 | Sistema externo | BCP-001; I-14 |

## Relaciones
- BI Analyst → KB: propone cambios por merge request a develop (hecho; BR-002).
- Patrocinador → KB: aprueba release y main (hecho; BR-002).
- Business User → Visor: consulta el árbol (hecho; US-003).
- Visor → KB: lee definiciones (inferencia; el visor se lee del repositorio, sin mecanismo confirmado).
- Equipos de producto → KB: sin relación en S1 (hecho; S1 no ingiere mediciones).

## Evidencia y clasificación
| Afirmación | Clasificación |
|---|---|
| El repositorio central es la única fuente de definiciones | Hecho (BR-001) |
| Solo el patrocinador aprueba release y main | Hecho declarado; no impuesto técnicamente (E3, README-EXP línea 41) |
| El visor lee desde el repositorio central | Inferencia (no hay contenedor definido) |
| Las mediciones de GitLab no entran en S1 | Hecho (RCP-001, G-11; I-14) |
| El mecanismo de delegación de la aprobación | Desconocido (RQ-05 / IM-Q7) |
| Qué ocurre con un MR cerrado sin aprobar | Desconocido (RQ-06 / IM-Q8) |
| Formato de la entrada en log.md | Desconocido (I-13) |
| Tecnología del visor: Node.js/JavaScript | Supuesto (restricción de G0 de requisitos; no hay decisión de arquitectura) |

## Riesgos, dependencias y preguntas abiertas
- Sin decisión sobre la delegación de la aprobación, el sistema depende de una sola persona (BRISK-02).
- La restricción de imponer la aprobación en el repositorio no está verificada; depende de la disciplina del equipo (I-02 de IMP-KBA-S1-001).
- Preguntas abiertas: RQ-05, RQ-06, I-13 y la tecnología del visor, que requiere una decisión de arquitectura.
