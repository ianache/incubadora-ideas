---
type: SOL
id: SOL-GLMR-OM-001
title: Mapa de oportunidades y señales para la promoción de MR en la KB (G1)
description: Oportunidades, señales, restricciones e incertidumbres para gobernar feat/* -> develop -> main en GitLab CE 14.x, con procedencia de cada señal. No incluye datos de mercado ni de clientes.
version: 0.1.0
status: draft
owner: human:kb-owner
classification: internal
tags: [gitlab, ci, promocion, gobierno, kb, oportunidades, g1]
ideation_stage: opportunity
generated:
  by: innovation-opportunity-scout/0.4.0
  at: 2026-12-05T11:00:00-05:00
sources:
  - resource: .iap_kbm/solution-ideation/runs/gitlab-mr-promotion-20261205/gates/G0/scope.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/problem-framing.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/solution-concepts.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/artifacts/templates-repo/kb-promotion.gitlab-ci.yml
related: [SOL-GLMR-PF-001, SOL-GLMR-CP-001, SOL-GLMR-SC-001]
---

# Mapa de oportunidades y señales (G1)

## Alcance de la exploración
- Tipo: **evolución** de un flujo existente (promoción de MR sobre la KB), no producto nuevo.
- Fuentes permitidas por G0: documentos del propio run y del repositorio. **No** se consultó mercado, clientes ni telemetría: no hay fuentes de ese tipo en el alcance declarado.
- Escenario: `evolution`. El run `okf-personal-km-20261204` no se usa como fuente.

## Señales (con procedencia)

| ID | Señal | Procedencia | Confianza |
|---|---|---|---|
| S1 | GitLab self-hosted, Community Edition, versión 14.x | Declaración humana (G0, respuesta 1) | Alta en el dato declarado; versión exacta no verificada |
| S2 | No existen jobs de calidad hoy; hay que diseñar todo el pipeline | Declaración humana (G0, respuesta 2) | Alta |
| S3 | Aprobadores por carpeta, con número de aprobaciones en archivo de control | Declaración humana (G0, respuesta 3) y carpetas indicadas después: business, requirements, architecture, testing, design | Alta |
| S4 | En CE 14.x no hay CODEOWNERS con aprobación obligatoria ni approval rules multinivel (funciones de EE) | Conocimiento de producto; no verificado en la instancia | Media-alta: confirmar en la instancia |
| S5 | La plantilla central se importa con `include: project:` fijado a un tag | Decisión humana (G0, punto 5) y artefactos del run | Alta como decisión; no probada en GitLab |
| S6 | Cuenta de servicio disponible de forma permanente para los jobs | Declaración humana (posterior a la propuesta) | Alta como disponibilidad; permisos y ámbito no verificados |
| S7 | Las cinco carpetas de la KB **no existen** en `ea-bundles-skeleton` | Inspección del repositorio (2026-12-05) | Alta |
| S8 | En el repositorio no hay ninguna configuración de CI, ni de GitLab, ni documentación de promoción | Búsqueda de `gitlab`, `merge request`, `pipeline`, `approv`, `develop` en ficheros del repo | Alta; los hallazgos relacionados son de otro proyecto (visor de runs) |

## Oportunidades

| ID | Oportunidad | Señales | Valor esperado | Riesgo principal |
|---|---|---|---|---|
| O1 | Gate de aprobación por carpeta sin depender de EE | S1, S3, S4 | Cumplir S3 en CE con un job de API | Depende de la API de approvals de 14.x y del token |
| O2 | Plantilla central versionada, importada por todos los proyectos KB | S5, S6 | Un solo sitio para cambiar la lógica de gobierno | Un MR puede borrar el `include` del consumidor (residual aceptado) |
| O3 | Validación OKF en cada MR, con perfil de publicación en `main` | S2, S8 | Cierra el hueco de calidad de S2 | Coste de validación completa en cada MR si la KB crece |
| O4 | Trazabilidad de lo publicado (snapshot y etiqueta manual) | S2 | Versiones auditables de `main` | Etiqueta manual puede olvidarse |
| O5 | Control detectivo nocturno sobre `main` | S5 | Detecta cambios que eludieron el pipeline | Detecta tarde, no bloquea |
| O6 | Gobierno del propio control de aprobaciones (`ci/approvers.yml` y `.gitlab-ci.yml` con 2 administradores) | S3 | Evita relajar reglas desde un MR | Grupo `kb/admins` no confirmado |
| O7 | Crear primero las carpetas de la KB con contenido mínimo para probar el pipeline | S7 | Permite probar reglas y validación con datos reales | Hay que decidir el contenido inicial |

## Restricciones
- CE 14.x: sin CODEOWNERS con aprobación, sin approval rules multinivel, sin required pipelines (S4).
- La aprobación del gate la hace una persona; el pipeline sólo comprueba aprobaciones de MR.
- Un MR no puede relajar sus propias reglas: `approvers.yml` se lee de la rama destino.
- Default deny: fichero sin regla en `approvers.yml` => fallo.

## Incertidumbres (no resueltas, no se asumen como hechos)
1. Versión exacta 14.x.y y disponibilidad de `workflow:rules`, `default:`, `interruptible` y la API de approvals en esa instancia.
2. Si el ámbito `read_api` de la cuenta de servicio basta para todos los jobs; `tag-release` requiere `api` (ver README de la plantilla).
3. Si `kb/admins` existe y quién lo integra.
4. Nombres reales de los grupos `kb/business`, `kb/requirements`, `kb/architecture`, `kb/testing`, `kb/design`, y si las carpetas van en la raíz o bajo `kb/`.
5. Contenido inicial de las carpetas (S7): no hay ejemplos reales para probar validación ni aprobaciones.
6. Número de aprobaciones de `design/` (1 en develop y main), pendiente de confirmar.

## Hipótesis (no validadas)
- H1: un job de API puede obtener y contar aprobaciones de MR por grupo con fiabilidad suficiente en CE 14.x. Criterio de falsación: el job no consigue listar aprobaciones o miembros de grupos heredados en la instancia de prueba.
- H2: la validación OKF completa cabe en un tiempo de job razonable con la KB inicial. Criterio: duración superior al umbral que fije el equipo con el contenido real.

## Gaps declarados
- No hay señales externas (mercado, clientes, otras organizaciones). No se buscaron, porque el alcance de G0 no lo pidió y no aplican al problema interno.
- No hay contenido de la KB en el repositorio: las pruebas de aprobación y validación requieren datos (S7).

## Trazabilidad
oportunidad O1–O7 → problema (SOL-GLMR-PF-001) → conceptos C1–C10 (SOL-GLMR-CP-001) → diseño (SOL-GLMR-SC-001) → hipótesis H1–H2 → decisión humana pendiente (G1, luego G4).

## Preguntas abiertas para el humano
1. ¿Confirmas que el alcance de G1 es solo de procedencia interna (sin señales externas)?
2. ¿Creamos contenido mínimo en las cinco carpetas (O7) para probar el pipeline, o lo hace el equipo?
3. ¿Quién integra `kb/admins`?
