---
type: SOL
id: SOL-GLMR-CP-001
title: Portfolio de conceptos para la promoción de MR en GitLab CE
description: Alternativas divergentes para validar, aprobar y promocionar cambios de la KB entre feat/*, develop y main en GitLab CE 14.x.
version: 0.1.0
status: draft
owner: human:kb-owner
classification: internal
tags: [gitlab, ci, promocion, gobierno, kb, alternativas]
ideation_stage: creative-concepts
generated:
  by: solution-ideation/0.4.0
  at: 2026-12-05T10:30:00-05:00
sources:
  - resource: design/ideation/gitlab-mr-promotion-20261205/problem-framing.md
---

# Portfolio de conceptos (10 alternativas)

Todas las ideas se registran aunque se descarten; ver [[SOL-GLMR-SC-001]] para la comparación.

| ID | Concepto | Idea central | Eje de diversidad |
|---|---|---|---|
| C1 | Gate de aprobación por API | Job que lee `ci/approvers.yml` de la rama destino y consulta aprobaciones de MR por ruta | Enforcement |
| C2 | Promoción escalonada | feat→develop con validación ligera; develop→main con auditoría completa y perfil de publicación | Flujo |
| C3 | CODEOWNERS + approvals de EE | Usar CODEOWNERS y approval rules nativas | Enforcement nativo |
| C4 | Release por snapshot | `main` solo recibe contenido que pasó validación; artefacto `kb-<sha>.tar.gz` y etiqueta manual | Trazabilidad |
| C5 | Auditoría nocturna detectiva | Pipeline programado sobre `main` que revalida y reporta | Control detectivo |
| C6 | Pipelines por cambio | `rules:changes` para ejecutar solo validaciones afectadas | Rendimiento |
| C7 | Bot de estado externo | Servicio externo que publica un commit status "approvals" por carpeta | Infraestructura |
| C8 | Commits firmados | Verificar firma GPG/SSH de commits antes de aceptar | Identidad |
| C9 | Hooks locales espejo | `pre-commit` que replica los jobs de CI | Shift-left |
| C10 | Rama de integración con cola | Cola de MR sobre `develop` con rebase obligatorio antes de merge | Concurrencia |

## Notas por concepto
- **C1** es la pieza central: cubre el requisito de aprobadores por carpeta sin EE. Límite: la aprobación se evalúa al ejecutar el job; tras aprobar hay que reintentar el job.
- **C2** separa coste y rigor: no exigir el perfil de publicación en cada feature, sí en `main`.
- **C3** es válida en EE; descartada en CE 14.x.
- **C4** aporta trazabilidad de lo publicado, pero el tag debe ser manual para mantener la decisión humana.
- **C5** no sustituye al gate; detecta cambios que hayan eludido el pipeline de MR.
- **C6** reduce tiempo, pero una KB pequeña lo hace poco relevante; se puede añadir después.
- **C7** exige infraestructura adicional y otro punto de fallo; no se recomienda para esta fase.
- **C8** mejora identidad, pero depende de gestión de claves en todos los autores; opcional.
- **C9** mejora feedback local, no es control: un commit sin hook pasa igual.
- **C10** resuelve conflictos entre features; útil cuando haya concurrencia real.
