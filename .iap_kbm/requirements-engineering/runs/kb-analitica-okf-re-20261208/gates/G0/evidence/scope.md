# G0 — Alcance y fuentes para requisitos (borrador, pendiente de aprobación humana)

Run: kb-analitica-okf-re-20261208 · Escenario: greenfield · Orchestrator: af-requirements-orchestrator 0.9.0

## Objetivo
Transformar el handoff de ideación (S1: definiciones KPI versionadas, visor de solo lectura, gobierno por MR, ejemplos verificables) en requisitos trazables para requirements engineering: RCP, historias, criterios de aceptación, impacto y paquete de handoff.

## Producto y owner
- Producto: KBA (`product: "KBA"`).
- Owner propuesto: `team:bi-analytics`. Patrocinador: `human:ianache` (declaración).

## Entrada principal
- `design/ideation/kb-analitica-okf-20261206/requirements-handoff.md` (KBA-SOL-006, stable por promoción de G6 de ideación).
- `design/ideation/kb-analitica-okf-20261206/handoff.yaml` (contrato de handoff: hipótesis H1–H4, preguntas abiertas, restricciones, decisiones humanas).
- Documentos de soporte de ideación: `opportunity-map.md`, `problem-framing.md`, `concept-portfolio.md`, `solution-concepts.md`, `experiment-plan.md`.
- Evidencia sintética de experimentos: `codebase/analitica-okf/results/e3.json` y `e4.json`.

## Alcance propuesto (incremento S1)
- Incluido: C01 (definiciones OKF por KPI), C02 (árbol objetivo → KPI, solo lectura), C05 (gobierno de cambios por MR en git-flow), C10 (ejemplos verificables).
- Excluido: S2 (mediciones desde GitLab a DuckDB), S3, S4, C03, C04, C07, C08, C09, C11.
- Dominios de referencia: Scrum (ejemplo) y atención de soporte con SLA (segundo dominio).

## Fuentes autorizadas
- Documentos del repo listados arriba.
- `codebase/analitica-okf/` (datos sintéticos).
- Convención de GitLab descrita por el owner: labels `Task`, `User Story`, `Bug`; milestone = sprint; un repositorio por producto; horas con `/spend xhym [yyyy-mm-dd]` en comentarios.

## Fuentes no autorizadas o no disponibles
- Sin conexión a GitLab ni lectura de issues reales.
- Sin datos reales de negocio (heredado de G0 de ideación).
- `raw_content/` no se usa.

## Línea base de negocio (G2) — bloqueo conocido
- No existen reglas de negocio (`BR`), modelo de información (`IMD`) ni glosario (`TRM`) en `./business/`.
- El handoff de ideación no sustituye al handoff G6 de `business-knowledge`.
- Opciones para decidir humanamente en G2: (a) ejecutar primero `business-knowledge` sobre el mismo alcance; (b) continuar sin línea base con decisión humana explícita y riesgo registrado.

## Preguntas abiertas para el humano
- ¿Confirmas el alcance S1 y el owner?
- ¿Qué opción de G2 se elige: (a) o (b)?
- ¿Hay fuentes adicionales autorizadas (p. ej., acceso de solo lectura a un repo GitLab de producto)?

## Límites
- Solo requisitos y documentación. Sin publicación automática, sin merge, sin aprobación de gates por el agente.
- Las identidades en YAML son declaraciones, no autenticación.
