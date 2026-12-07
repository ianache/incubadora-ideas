---
type: SOL
id: SOL-GLMR-PF-001
title: Promoción de MR feat/* -> develop -> main para la KB (problem framing)
description: Problema a resolver en la promoción de cambios de la KB OKF sobre GitLab CE 14.x con pipelines y jobs, separado de la solución. Incluye JTBD, actores, estado actual, baseline no medido y criterios de éxito pendientes de fijar por el owner.
version: 0.6.0
status: draft
owner: human:kb-owner
classification: internal
tags: [gitlab, ci, promocion, gobierno, kb, okf, g2]
ideation_stage: problem-framing
generated:
  by: problem-framing-researcher/0.4.0
  at: 2026-12-05T13:00:00-05:00
sources:
  - resource: .iap_kbm/solution-ideation/runs/gitlab-mr-promotion-20261205/gates/G0/scope.md
  - resource: .iap_kbm/solution-ideation/runs/gitlab-mr-promotion-20261205/gates/G1/gate-evidence.yaml
  - resource: design/ideation/gitlab-mr-promotion-20261205/opportunity-map.md
related: [SOL-GLMR-OM-001]
---

# Problema: promoción controlada de cambios en la KB

## Contexto (hechos declarados por el humano en G0)
- GitLab self-hosted, **Community Edition 14.0.0** (versión exacta confirmada por el owner).
- No existe pipeline de calidad hoy. Se diseñan todos los jobs.
- La KB está en formato OKF (perfil STD-OKF-001 v0.4.0-stable).
- Los aprobadores deben poder definirse **por carpeta**, con número de aprobaciones, en un archivo de control.
- Carpetas de referencia: business, requirements, architecture, testing, design (no existen aún en el repositorio; ver supuestos).

## Problema
1. Un cambio puede llegar a `develop` o `main` sin validación de frontmatter, IDs o referencias.
2. No hay forma nativa en CE de exigir aprobaciones distintas por carpeta (CODEOWNERS con aprobación obligatoria y approval rules multinivel son funciones de EE).
3. Sin un control del propio pipeline, un MR puede modificar las reglas que lo evalúan.
4. `main` debe contener solo contenido validado y aprobado; no hay trazabilidad de versiones publicadas.

## Actores y JTBD

| Actor | Identificador | Trabajo a realizar (JTBD) |
|---|---|---|
| Owner de la KB | `human:kb-owner` | Quiero que solo llegue a `main` contenido validado y aprobado, para poder confiar en la KB publicada. |
| Autor de cambios | Contribuidor que abre MR `feat/*` | Quiero saber de inmediato si mi cambio rompe el formato o las referencias, para corregirlo antes de la revisión humana. |
| Aprobador de carpeta | Grupo `kb/<carpeta>` (no confirmado) | Quiero aprobar solo los cambios de mi carpeta con el número de aprobaciones acordado, para responder de ese contenido. |
| Administrador de gobierno | Grupo `kb/admins` (no confirmado) | Quiero que las reglas de aprobación no puedan relajarse desde un MR, para que la auditoría sea fiable. |
| Operador de la plantilla | Responsable del repositorio de plantillas | Quiero cambiar la lógica de gobierno en un solo sitio, para evitar divergencias entre proyectos. |

**Distinción usuario / comprador / operador:** no aplica segmentación de mercado. El comprador es el owner de la KB; los operadores son los aprobadores y el responsable de la plantilla. No hay clientes externos ni segmentos de mercado en el alcance.

## Estado actual (As-Is)
- Flujo: `feat/*` → MR → `develop` → MR → `main`, en GitLab CE 14.x.
- Validación de calidad: inexistente. No hay `.gitlab-ci.yml` ni configuración de GitLab en el repositorio (verificado en G1, señal S8).
- Aprobaciones: no diferenciadas por carpeta; el mecanismo nativo de CODEOWNERS obligatorio no está disponible en CE.
- Publicación en `main`: sin etiqueta ni snapshot definidos.
- Contenido de la KB en el repositorio: ausente en las cinco carpetas de referencia (S7).

## Pains y gains

| Tipo | Descripción | Fuente |
|---|---|---|
| Pain | Errores de formato, IDs o referencias llegan a `develop` y `main`. | Declaración humana G0 y problema 1 |
| Pain | Aprobación por carpeta no se puede imponer con funciones nativas de CE. | Problema 2; S4 (no verificado en la instancia) |
| Pain | Un MR podría modificar las reglas que lo evalúan. | Problema 3 |
| Pain | No hay trazabilidad de versiones publicadas en `main`. | Problema 4 |
| Gain | Validación automática en cada MR antes de la revisión humana. | Objetivo de G0 |
| Gain | Reglas de aprobación auditables en el repositorio. | Restricción de G0 |
| Gain | Una sola plantilla de pipeline versionada para todos los proyectos KB. | Decisión humana G0, punto 5 |

## Baseline (medido por el owner)
- 50 colaboradores; 2 MR/hora (≈16 MR en una jornada de 8 h).
- Volumen hacia `develop`: hasta **10 MR cada 30 min** (ventana de referencia). ~**40 %** de esos MR se dirigen después a `main`.
- Tiempo de merge actual: **≈30 min de media por MR** (dato del owner). El criterio 7 usa p50; falta confirmar si la mediana es similar a la media.
- Tasa de errores de formato, incidencias de publicación: **no medidas**.

## Correspondencia carpeta → grupo (confirmada por el owner)
| Carpeta KB | Grupo aprobador | Regla |
|---|---|---|
| `business` | `kb/af` | Aprobación requerida |
| `requirements` | `kb/af` | Aprobación requerida |
| `architecture` | `kb/arq` | Aprobación requerida |
| `design` | `kb/arq` **o** `kb/dev` | Basta la aprobación de cualquiera de los dos grupos |
| `testing` | `kb/qa` | Aprobación requerida |
| (gobierno) | `kb/admins` | Administra `ci/approvers.yml` y `.gitlab-ci.yml`; no aprueba contenido |

Aprobaciones requeridas: **2 por carpeta** en `develop` y en `main` (confirmado por el owner).

## Criterios de éxito (aceptados por el owner)
1. Ningún MR con validación OKF fallida llega a `develop` ni a `main`. Umbral: **0** tras el periodo de rodaje. Medición: recuento semanal de MR fusionados con validación en rojo.
2. Ningún cambio se fusiona sin el número de aprobaciones de su carpeta. Umbral: **0**. Medición: auditoría semanal cruzando MR fusionados con el registro de aprobaciones.
3. Latencia del feedback de validación (MR abierto → resultado). Umbral: **p95 ≤ 10 min**. Medición: duración de los pipelines de MR.
4. Falsos positivos de validación. Umbral: **≤ 5 %** de los MR. Medición: revisión mensual de una muestra de fallos.
5. Publicaciones en `main` con etiqueta o snapshot trazable. Umbral: **100 %**. Medición: comparación de tags de `main` con los merges.
6. Ningún MR puede modificar sus propias reglas de aprobación. Umbral: **0**, verificado con un MR de control al desplegar y tras cada cambio en la plantilla.
7. Incremento del tiempo de merge frente al actual. Umbral: **≤ +15 min p50**. Pendiente de baseline de tiempo de merge.

## Supuestos, incertidumbres y riesgos
Supuestos aceptados por el owner en G1 (opción A, sin verificar):
- Sin señales externas; alcance limitado a fuentes internas.
- Carpetas KB ausentes en el repositorio; las reglas de aprobación no se prueban aún con contenido real.
- Versión GitLab 14.x.y y funciones de CE no verificadas en la instancia.
- Grupos `kb/business`, `kb/requirements`, `kb/architecture`, `kb/testing`, `kb/design` y `kb/admins` no confirmados.
- El job `tag-release` requiere ámbito `api`; `read_api` no basta.

Datos verificados por el owner tras G1:
- Instancia GitLab 14 (versión exacta `14.x.y` pendiente).
- Token (PAT) con acceso completo a la API.
- Grupos de aprobadores: `kb/af`, `kb/arq`, `kb/qa`, `kb/dev`, `kb/admins`.

Riesgos del problema:
- Un PAT con acceso completo expuesto a pipelines de MR permitiría modificar aprobaciones (contra el criterio 6). Mitigación propuesta: variables protegidas, enmascaradas y limitadas a ramas protegidas; token de mínimo privilegio para los jobs de validación.
- Un MR puede eliminar el `include` de la plantilla en su proyecto consumidor (residual aceptado en O2).
- Sin contenido real en las carpetas, la validación puede pasar en pruebas y fallar con la KB real.

## Fuera de alcance
- Cambios en la configuración real de GitLab o en la KB.
- Decidir qué contenido de negocio es correcto (responsabilidad de los aprobadores).

## Restricciones
- Solo funciones disponibles en CE 14.x.
- Las reglas de aprobación deben poder consultarse y auditarse en el repositorio.
- Un MR no debe poder relajar sus propias reglas.

## Preguntas abiertas (humano)
1. Soporte en 14.0.0 de `workflow:rules`, `default:` e `interruptible` (dentro de `default:`). No verificado: la consulta a la documentación 14.0 falló; comprobar en la propia instancia.
2. Mediana (p50) del tiempo de merge actual, para el criterio 7.
3. Estructura real de carpetas de la KB (`KB_ROOTS`) y si van en la raíz o bajo `kb/`.
4. Token: el PAT tiene acceso completo a la API. Debe almacenarse como variable protegida y enmascarada, sin acceso desde pipelines de MR; ver riesgo de la sección de supuestos.

## Handoff y trazabilidad
- Problema → oportunidades O1–O7 (`SOL-GLMR-OM-001`) → conceptos y diseño en las fases siguientes (G3/G4).
- Gate G2 pendiente de outcome técnico y de aprobación humana explícita.
