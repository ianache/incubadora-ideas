---
type: SOL
ideation_stage: opportunity
id: "KBA-SOL-001"
title: "Mapa de oportunidades: base de conocimiento de KPI para analítica de datos"
description: "Oportunidades y señales para una KB OKF v0.3 que vincula objetivos de negocio, métricas, KPI, mediciones y visualizaciones, con un ejemplo de dominio Scrum. Sin validación con usuarios."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [ideation, innovation, kpi, okf]
product: "KBA"
pack: solution-ideation
skill: innovation-opportunity-scout
generated:
  by: "innovation-opportunity-scout/0.4.0"
  at: "2026-12-06T21:59:17-05:00"
sources:
  - resource: "https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md"
    note: "OKF v0.3 (versión 0.3 confirmada en §12). Leído por subagente de fetch; no verificado de forma independiente."
  - resource: "https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3"
    note: "Anuncio de OKF v0.3 (18-nov-2026). Fuente secundaria para el alcance de la versión."
  - resource: ".iap_kbm/solution-ideation/runs/kb-analitica-okf-20261206/gates/G0/scope.md"
    note: "Alcance aprobado en G0 por human:ilver (declaración, no autenticada)."
related: []
---
# Mapa de oportunidades

## Alcance y método
- Escenario: greenfield. Gate de origen: G0 aprobado.
- Método: síntesis de la especificación OKF v0.3 y del alcance de G0. No hay entrevistas, encuestas ni datos de uso. Las oportunidades son hipótesis hasta que se validen.
- Fuera de alcance: fuentes de datos reales, dominios distintos de Scrum y herramientas BI de terceros.

## Clasificación de la evidencia
| Tipo | Contenido | Confianza |
|---|---|---|
| Hecho documental | OKF v0.3: `type` único campo obligatorio; confianza por eventos `verified` vigentes; `superseded_by`; enlaces y rutas con tres reglas; claves `x-` | Alta para el texto de la especificación; media para la lectura de la versión secundaria |
| Conocimiento general | Métricas Scrum habituales (velocidad, burndown, cumulative flow, lead time, cycle time, defectos escapados, ratio de compromiso) | Media. Práctica extendida, no verificada en esta sesión |
| Hipótesis | Un KPI genérico con trazabilidad completa reduce el tiempo de construcción de tableros | Baja. Sin medición |
| Extrapolación | Las apps Node/JS consumirán la KB directamente | Baja. Depende de decisiones de arquitectura |

## Señales y oportunidades

### O1. Modelo genérico de KPI trazable
Vincular objetivo de negocio → métrica → KPI → medición → visualización en documentos OKF, cada uno con `type` y referencias.
- Señal: OKF v0.3 define enlaces y rutas que permiten esa trazabilidad sin jerarquía impuesta.
- Riesgo: el modelo puede ser demasiado abstracto para un analista concreto.

### O2. Catálogo de visualización por naturaleza del indicador
Regla explícita de elección: tendencia (línea), proporción (barra apilada o donut con cautela), distribución (histograma o box plot), comparación (barra agrupada), objetivo vs. real (barra con marcador de meta) y flujo acumulado (área apilada, p. ej. cumulative flow).
- Señal: el alcance de G0 pide visualización acorde al indicador.
- Riesgo: la regla puede ser correcta en teoría y mala con datos reales; requiere prueba.

### O3. Apps web Node/JS generadas desde la KB
Leer la KB OKF y renderizar tableros personalizados para BI Analysts y Business Users.
- Señal: alcance G0 aprobado con Node/JS como stack.
- Riesgo: sin fuente de datos definida, la app solo puede mostrar datos de ejemplo.

### O4. Gobierno de calidad de la KB
Validar conformidad OKF v0.3 (frontmatter parseable, `type` presente, `index.md`/`log.md` correctos) y retirar conceptos con `status: deprecated` y `superseded_by`.
- Señal: OKF v0.3 define reglas de conformidad y de retirada explícitas.
- Riesgo: versión 0.3 reciente; antes de 1.0 puede haber cambios incompatibles (§12, §13).

### O5. Dominio Scrum como caso de validación
Usar métricas Scrum como ejemplo para probar el modelo genérico.
- Señal: G0 acepta Scrum como ejemplo ilustrativo.
- Convención de datos (confirmada por el humano): cada producto tiene un repositorio GitLab. Los issues se clasifican por label: `Task` = tarea planificada (Sprint Planning) que cubre una User Story; `User Story` = historia dentro de un sprint; `Bug` = defecto reportado sobre el producto. El sprint es el Milestone de GitLab. La US y sus Tasks comparten milestone.
- Implicación: las métricas Scrum se calculan sobre labels y milestones por repositorio. Un KPI por producto o un agregado multi-repo es una decisión pendiente para T02.
- Riesgo: un solo dominio puede sesgar el modelo. Se añade un segundo dominio (ver Respuestas humanas).

## Restricciones
- Sin fuentes de datos reales (G0, punto 3).
- Stack de visualización: Node.js/JavaScript (G0, punto 5).
- Audiencia: BI Analysts y Business Users (G0, punto 4).
- Estándar: OKF v0.3 con STD-OKF-001 v0.4.0-stable como capa de gobierno.

## Supuestos y riesgos
- Supuesto: los BI Analysts pueden definir y mantener documentos OKF sin herramientas específicas. No verificado.
- Supuesto: las métricas Scrum citadas se calculan de forma comparable entre equipos. No verificado; las definiciones varían entre organizaciones.
- Riesgo: la versión 0.3 cambia la semántica de confianza. Hay que fijar `okf_version: "0.3"` en el `index.md` raíz.

## Respuestas humanas registradas
- **Fuente de datos para la segunda fase (fuera de alcance ahora):** horas reportadas en issues de GitLab.
  - Implicación: el dominio Scrum se alimenta de horas registradas en issues. Las métricas que dependen de horas (p. ej. esfuerzo real frente a estimado, compromiso por horas) quedan condicionadas a esa fuente.
  - Método de registro: los colaboradores registran horas invertidas con el comando rápido `/spend` en cada issue.
  - Implicación para el modelo: cada registro tiene autor, issue y duración. Permite agregar horas por colaborador, por issue y por periodo, y es la base de la medición de esfuerzo.
  - Sintaxis confirmada por el humano: `/spend xhym [yyyy-mm-dd]` (x horas, y minutos; p. ej. `4h30m`; fecha opcional para imputar a un día pasado). Se usa en la sección de comentarios del issue. Coincide con la documentación pública de GitLab (time tracking): valores negativos restan tiempo sin bajar de 0; fecha futura falla.
  - Pendiente de comprobar en la instancia: combinación de valor negativo con fecha, y versión y edición de GitLab. Acceso a la API de time tracking no verificado.
  - Sin cambio de alcance: no se conecta GitLab ni se leen issues en este run.

## Recomendación sobre un segundo dominio (pendiente de decisión humana)
- Recomendación: sí, añadir un segundo dominio para validar la genericidad. Un solo dominio no demuestra que el modelo sirva para otros indicadores.
- Criterio de elección: el segundo dominio debe tener una forma de datos distinta a Scrum. Scrum produce sobre todo series temporales de flujo (velocidad, lead time, cumulative flow). Conviene un dominio con indicadores de proporción y de objetivo frente a real, como un ciclo de soporte con SLA, o un embudo de ventas.
- Qué probar con él: que la cadena objetivo → métrica → KPI → medición → visualización funcione sin cambios en el modelo base, y que la regla de visualización por naturaleza del indicador (O2) cubra los tipos nuevos.
- Coste: un segundo caso de validación en T02 y T03. No cambia el alcance de G0.

- **Segundo dominio (resuelve pregunta abierta 1):** Scrum + ciclo de soporte con SLA. Decidido por el humano. Forma de datos distinta a Scrum (proporción y objetivo frente a real).
- **Mantenimiento de la KB (resuelve pregunta abierta 2):** equipo BI; las definiciones de KPI cambian bajo demanda, no con una cadencia fija. Decidido por el humano.

## Preguntas abiertas
- Ninguna pendiente de respuesta humana. Quedan como riesgos para T02: definición de KPI por producto frente a agregado multi-repo, y comprobación en la instancia GitLab de `/spend` con valor negativo y fecha.

## Evidencias y decisiones
- No se declara ninguna validación con usuarios ni con datos.
- Gate G1 aprobado con condiciones por `human:ilver` (declaración, no autenticada). Las condiciones de la revisión quedan como riesgos abiertos en `gates/G1/decision-note.md` del run. Este documento no aprueba nada por sí mismo.

## Handoff y trazabilidad
- Oportunidades O1 a O5 alimentan T02 (`problem-framing-researcher`, G2).
- Trazabilidad: G0 (alcance) → O1–O5 → T02 (problema) → T03 (conceptos) → T04 (arquitectura de concepto) → T05 (experimentos) → T06 (handoff).
