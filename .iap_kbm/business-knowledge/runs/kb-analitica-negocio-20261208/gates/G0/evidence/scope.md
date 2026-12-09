# G0 — Alcance de la línea base de negocio (borrador, pendiente de aprobación humana)

Run: kb-analitica-negocio-20261208 · Escenario: greenfield · Orchestrator: biz-knowledge-orchestrator 0.8.0 · Requerido por: requirements-engineering (run kb-analitica-okf-re-20261208, G2 opción A).

## Objetivo
Construir la línea base de negocio para la KB de analítica de KPI (producto KBA): contexto y objetivos, actores y capacidades, glosario (TRM), reglas de negocio (BR), modelo de información (IMD) y escenarios (BSN), con handoff G6 para que requirements engineering lo use en su G2.

## Fuente principal
- `design/ideation/kb-analitica-okf-20261206/requirements-handoff.md` y `handoff.yaml` (S1).
- Documentos de ideación: `opportunity-map.md`, `problem-framing.md` (P1–P5, actores, JTBD), `concept-portfolio.md`, `solution-concepts.md`, `experiment-plan.md`.
- Decisiones humanas registradas: patrocinador `human:ianache` (Jefe de Área de Desarrollo); mantenimiento por equipo BI con cambios bajo demanda; repo Git central de definiciones con git-flow (`develop` abierto; `release` y `main` solo `human:ianache`); convención GitLab (Task, User Story, Bug; sprint = milestone; un repo por producto).
- Evidencia sintética: `codebase/analitica-okf/`.

## Alcance
- Dentro: definiciones de KPI (objetivo → métrica → KPI → medición), actores (BI Analyst, Business User, equipo BI, equipo de producto, patrocinador), glosario de términos (KPI, objetivo, medición, sprint, SLA, lead time, etc.), reglas de gobierno de cambios (MR en git-flow), reglas de visualización por naturaleza del indicador (O2) como regla de negocio candidata.
- Fuera: fuentes de datos reales, mediciones de horas reales, diseño de la aplicación, requisitos de software (eso es requirements engineering).

## Fuentes autorizadas
- Solo los documentos de la lista anterior y los datos sintéticos de `codebase/analitica-okf/`.
- Sin acceso a GitLab ni a sistemas de datos.
- `raw_content/` no se usa.

## Riesgos conocidos
- Los conceptos de negocio vienen de hipótesis y del encuadre de ideación; no hay entrevistas con usuarios ni con el patrocinador más allá de las declaraciones registradas.
- Sin validación con datos reales.

## Preguntas abiertas para el humano
- ¿Confirmas el alcance y las fuentes?
- ¿Hay reglas de negocio ya acordadas con el área (p. ej., SLA de soporte concretos) que deban entrar como fuente?

## Límites
- Sin publicación automática, sin merge, sin aprobación de gates por el agente. Las identidades son declaraciones, no autenticación.
