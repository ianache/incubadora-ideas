---
type: SOL
ideation_stage: problem
id: "KBA-SOL-002"
title: "Encuadre del problema: KB de KPI trazable para analítica de datos"
description: "Problema, actores, trabajos a realizar (JTBD), proceso actual y baseline para una KB OKF v0.3 que vincula objetivos, métricas, KPI, mediciones y visualizaciones. Dos dominios de validación: Scrum y ciclo de soporte con SLA. Sin entrevistas ni datos medidos."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [ideation, innovation, kpi, okf, problem-framing]
product: "KBA"
pack: solution-ideation
skill: problem-framing-researcher
generated:
  by: "problem-framing-researcher/0.1.0"
  at: "2026-12-08T12:00:00-05:00"
sources:
  - resource: "design/ideation/kb-analitica-okf-20261206/opportunity-map.md"
    note: "Mapa de oportunidades T01 (G1 aprobado con condiciones por human:ilver)."
  - resource: ".iap_kbm/solution-ideation/runs/kb-analitica-okf-20261206/gates/G0/scope.md"
    note: "Alcance aprobado en G0 por human:ilver (declaración, no autenticada)."
  - resource: ".iap_kbm/solution-ideation/runs/kb-analitica-okf-20261206/gates/G1/decision-note.md"
    note: "Condiciones de G1 y decisiones humanas incorporadas (dominio, mantenimiento, convención GitLab)."
related:
  - "design/ideation/kb-analitica-okf-20261206/opportunity-map.md"
---
# Encuadre del problema

## Alcance de la evidencia
- Este encuadre se basa en el alcance de G0, el mapa de oportunidades T01 y las respuestas humanas registradas.
- **No hay entrevistas, encuestas, observación de usuarios ni datos medidos.** Todo lo marcado como "hipótesis" debe validarse antes de especificar requisitos.
- No se conecta ninguna fuente de datos real. Las métricas de baseline no existen todavía y se describe cómo obtenerlas.

## Problema (sin solución)
Los objetivos de negocio, las métricas que los miden y los KPI que los representan no están vinculados de forma explícita y verificable. Quien construye un tablero o informe no puede saber, sin preguntar a alguien, qué mide un KPI, de qué objetivo viene, qué medición lo alimenta ni qué tipo de gráfico corresponde.

Hipótesis derivada: esta falta de trazabilidad provoca definiciones de KPI inconsistentes entre tableros, tiempo de reconciliación entre analistas y uso de un gráfico inadecuado para el tipo de indicador. **Hipótesis, sin medición.**

## Actores y roles
| Actor | Rol | Qué necesita | Fuente |
|---|---|---|---|
| BI Analyst | Usuario principal: define, consume y construye KPI y visualizaciones | Definiciones trazables, reglas de visualización, validación de conformidad | G0 (audiencia) |
| Business User | Usuario de los tableros: decide con los indicadores | Indicadores comprensibles, objetivo vinculado, qué significa cada cifra | G0 (audiencia) |
| Equipo BI (`team:bi-analytics`) | Operador y responsable de mantenimiento de la KB | Gobierno de cambios, retirada de conceptos, control de conformidad | Respuesta humana (mantenimiento) |
| Equipo de producto / Scrum | Productor de datos de proceso en GitLab (issues, labels, milestones, horas) | Que sus datos se interpreten de forma consistente | Convención GitLab (respuesta humana) |
| Patrocinador / comprador | Define y aprueba objetivos de negocio | Objetivos y KPI aprobados | Jefe de Área de Desarrollo (ianache), declarado por el humano en G2 |

Separación: el usuario (BI Analyst, Business User) no es el comprador. El operador (equipo BI) mantiene la KB pero no define los objetivos de negocio. El patrocinador no está identificado y es un hueco de G2.

## Jobs-to-be-Done
1. **Cuando** un analista necesita un KPI para un tablero, **quiero** conocer su definición, objetivo, medición y visualización adecuada, **para** construirlo sin reconciliar definiciones con otras personas.
2. **Cuando** un responsable de negocio revisa un indicador, **quiero** saber a qué objetivo responde y si está en meta, **para** decidir sin pedir aclaraciones.
3. **Cuando** el equipo BI cambia una definición de KPI, **quiero** registrar el cambio y retirar la versión anterior con trazabilidad, **para** que los consumidores vean la versión vigente.
4. **Cuando** un equipo de producto registra su trabajo en GitLab, **quiero** que sus labels y milestones se interpreten de la misma forma en todos los productos, **para** comparar métricas Scrum sin ajustes manuales.

## Proceso actual (As-Is)
- **No existe material de analítica en el repositorio** (confirmado en G0). El estado actual es el de definiciones dispersas, supuesto no verificado en la organización.
- **Clasificación de issues en GitLab** (confirmada por el humano): `Task` (planificada, Sprint Planning, cubre una User Story), `User Story` (dentro de un sprint), `Bug` (defecto reportado). Sprint = Milestone. Un repositorio por producto.
- **Registro de horas**: los colaboradores registran horas con el comando rápido `/spend` en cada issue. La sintaxis exacta no está verificada (ver riesgos).
- **Cadencia de cambio**: las definiciones de KPI cambian bajo demanda (respuesta humana), sin revisión periódica.

## Métricas base (baseline)
**No hay baseline medido.** Ningún indicador de esta lista se ha calculado en este run. Para cerrar el hueco se necesita:
- Tiempo medio que tarda un analista en localizar la definición de un KPI (hipótesis: alto; sin medir).
- Número de definiciones distintas para un mismo KPI entre tableros o equipos (sin medir).
- Porcentaje de KPI con objetivo y medición explícitos (sin medir).
- Por dominio, muestra de issues de GitLab para estimar la cobertura de labels y milestones (sin medir).

## Problemas priorizados
| # | Problema | Tipo | Evidencia | Prioridad |
|---|---|---|---|---|
| P1 | Un KPI no declara su objetivo, su medición ni su visualización de forma verificable | Hipótesis | Ninguna medida; deducido del alcance G0 | Alta |
| P2 | Las definiciones de KPI cambian sin trazabilidad de versión | Hipótesis | Respuesta humana: cambios bajo demanda | Alta |
| P3 | La elección de visualización depende del criterio del analista, no de una regla explícita | Hipótesis | Alcance G0 (visualización acorde al indicador) | Media |
| P4 | Las métricas Scrum dependen de labels y milestones que pueden variar entre repos | Hecho parcial (convención existe) / hipótesis (variación real) | Convención GitLab confirmada | Media |
| P5 | Las métricas de horas dependen de `/spend` cuya semántica no está verificada | Hecho parcial / supuesto | Respuesta humana; sin verificar | Media |

## Jobs y dominios de validación
- **Scrum** (ejemplo ilustrativo, respuesta humana): series temporales de flujo (velocidad, lead time, cycle time, cumulative flow, defectos escapados). Forma de datos: flujo.
- **Ciclo de soporte con SLA** (segundo dominio, respuesta humana): indicadores de proporción y de objetivo frente a real (cumplimiento de SLA, tiempos de respuesta frente a objetivo). Forma de datos distinta a Scrum.
- El problema P1–P3 debe cubrirse igual en ambos dominios. Si el modelo solo funciona en uno, la genericidad no se ha demostrado.

## Restricciones
- Sin fuentes de datos reales en este run (G0).
- Stack de visualización: Node.js/JavaScript (G0).
- Formato: OKF v0.3 con STD-OKF-001 v0.4.0-stable como capa de gobierno (G0).
- La KB la mantiene el equipo BI; las definiciones cambian bajo demanda (respuesta humana).

## Supuestos (no verificados)
- Los BI Analysts pueden mantener documentos OKF sin herramientas específicas.
- Las métricas Scrum se calculan de forma comparable entre equipos. Las definiciones varían entre organizaciones.
- El patrocinador de negocio que aprueba objetivos es el Jefe de Área de Desarrollo (declaración humana, no verificada por el script).

## Alternativas y trade-offs de encuadre (sin elegir solución)
- **Encuadre A, centrado en el modelo de KPI**: el problema es la falta de trazabilidad objetivo → KPI. Prioriza P1 y P2.
- **Encuadre B, centrado en la visualización**: el problema es elegir el gráfico adecuado. Prioriza P3. Riesgo: deja sin resolver la trazabilidad.
- **Encuadre C, centrado en el gobierno de cambios**: el problema es la versión y retirada de definiciones. Prioriza P2 y la confianza de OKF v0.3. Riesgo: tratarlo como un problema documental, no de negocio.
- Decisión de encuadre: no se elige aquí. Se pasa a G3 con A como encuadre base y B y C como variantes a explorar, por ser el problema con más evidencia de partida (G0 y OKF v0.3).

## Consideraciones transversales
- **Seguridad y privacidad**: los datos de horas y de issues identifican a personas. Un tablero de Business User no debería exponer horas por colaborador sin decisión humana. Hipótesis de riesgo; no evaluada.
- **Accesibilidad**: las visualizaciones (color, leyenda) no están evaluadas.
- **Costes**: no evaluados.

## Riesgos
- El patrocinador es un rol único: si cambia, los objetivos de negocio deben reaprobarse.
- La convención GitLab puede no cubrir todas las excepciones reales (issues sin label, milestones reasignados).
- El segundo dominio puede sesgar la conclusión si su forma de datos coincide con la de Scrum en lo que importa.

## Preguntas abiertas
- ¿Se calculan las métricas Scrum por producto (un repo) o como agregado multi-repo?
- ¿Cuál es la sintaxis y semántica exacta de `/spend` (formatos de duración, fecha, valores negativos) en la versión de GitLab usada?

## Evidencias y decisiones
- No se declara ninguna entrevista, encuesta ni medición.
- Patrocinador: Jefe de Área de Desarrollo (ianache), declarado por el humano como decisión de G2.
- G2 aprobado con condiciones por `human:ianache` (declaración, no autenticada). Condiciones en `gates/G2/decision-note.md` del run. Este documento no aprueba nada por sí mismo.

## Handoff y trazabilidad
- Trazabilidad: G0 (alcance) → G1 (oportunidades O1–O5) → **G2 (este encuadre, P1–P5)** → T03 (`creative-concept-explorer`, G3: conceptos a partir de los encuadres A, B y C).
- Preguntas abiertas alimentan T03 y, en su caso, el handoff T06.
