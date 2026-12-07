---
type: SOL
id: SOL-GLMR-RH-001
title: Handoff a requirements engineering para la promoción de MR en la KB (GitLab CE 14.0.0)
description: Paquete de entrada para requirements engineering con el concepto seleccionado, hipótesis y experimentos pendientes, límites, riesgos, preguntas abiertas y criterios de entrada al Requirements Context Pack. No contiene historias de usuario ni reglas de negocio validadas.
version: 0.1.0
status: draft
owner: human:kb-owner
classification: internal
tags: [gitlab, ci, promocion, gobierno, kb, handoff, requirements, g6]
ideation_stage: handoff
generated:
  by: innovation-requirements-handoff/0.4.0
  at: 2026-12-05T16:30:00-05:00
sources:
  - resource: design/ideation/gitlab-mr-promotion-20261205/problem-framing.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/opportunity-map.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/concept-portfolio.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/solution-concepts.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/experiment-plan.md
  - resource: .iap_kbm/solution-ideation/runs/gitlab-mr-promotion-20261205/gates/G0/scope.md
related: [SOL-GLMR-PF-001, SOL-GLMR-OM-001, SOL-GLMR-CP-001, SOL-GLMR-SC-001, SOL-GLMR-EP-001]
---

# Handoff a requirements engineering (G6)

## Estado del paquete
- **Borrador.** Ningún requisito, historia de usuario ni regla de negocio está validado.
- Experimentos E1–E7 (`experiment-plan.md`): **no ejecutados**.
- Gates aprobados por el owner: G0, G1, G2, G3, G4 y G5 (aprobaciones registradas como declaración, sin autenticación).

## Opportunity brief
- **Problema:** un cambio en la KB OKF puede llegar a `develop` o `main` sin validar formato, IDs o referencias; no hay forma nativa en CE 14.0.0 de exigir aprobaciones por carpeta; un MR podría modificar sus propias reglas; `main` no tiene trazabilidad de publicaciones.
- **Actores:** owner de la KB (`human:kb-owner`); autor de cambios; aprobadores por carpeta (`kb/af`, `kb/arq`, `kb/dev`, `kb/qa`); `kb/admins`; operador de la plantilla central.
- **Volumen y restricciones:** hasta 10 MR cada 30 min hacia `develop`; ~40 % hacia `main`; merge medio ≈30 min; GitLab CE 14.0.0; PAT con acceso completo a la API.
- **Criterios de éxito aceptados por el owner:** (1) 0 MR inválidos fusionados; (2) 0 fusiones sin aprobaciones; (3) validación p95 ≤ 10 min; (4) falsos positivos ≤ 5 %; (5) 100 % de publicaciones trazables; (6) 0 auto-modificaciones de reglas; (7) merge ≤ +15 min p50.

## Concepto seleccionado (propuesta, pendiente de decisión final)
Combinación de **C1** (gate de aprobación por API leyendo `ci/approvers.yml` de la rama destino), **C2** (promoción escalonada), **C4** (snapshot inmutable con etiqueta manual), **C5** (auditoría nocturna), **C11** (separación de credenciales) y **C12** (exclusión del autor).

Reglas de gobierno confirmadas por el owner:
- 2 aprobaciones por cada carpeta tocada, del grupo que la gobierna; una persona puede contar para varias carpetas si pertenece a sus grupos.
- `design` lo aprueba `kb/arq` o `kb/dev` (cualquiera).
- Testing → `kb/qa`; `business` y `requirements` → `kb/af`; `architecture` → `kb/arq`.
- El autor del MR no cuenta como aprobador.

## Alternativas no seleccionadas (backlog)
- **C3** CODEOWNERS con aprobación obligatoria: descartado (requiere EE).
- **C6** validación por cambios (`rules:changes`): posterior, cuando la KB crezca.
- **C7** bot externo de estados: descartado (infraestructura adicional).
- **C8** commits firmados: opcional.
- **C9** hooks locales espejo: bajo coste, no es control; opcional.
- **C10** cola de integración en `develop`: a revisar con datos de pico.

## Hipótesis y supuestos pendientes de validación
| ID | Supuesto | Experimento | Estado |
|---|---|---|---|
| S-A | API de approvals de 14.0.0 cuenta aprobaciones y resuelve grupos heredados | E1 | not-tested |
| S-B | `workflow:rules`, `default:` e `interruptible` funcionan en 14.0.0 | E2 | not-tested |
| S-C | 2 aprobaciones por carpeta y exclusión del autor en MR multi-carpeta | E3 | not-tested |
| S-D | El PAT completo no es accesible desde pipelines de MR | E4 | not-tested |
| S-E | p95 ≤ 10 min con 10 MR/30 min | E5 | not-tested (datos sintéticos) |
| S-F | Mediana del merge actual comparable a la media de ≈30 min | E6 | not-tested |
| S-G | Falsos positivos ≤ 5 % | E7 | not-tested (requiere contenido real) |

## Límites conocidos
1. En CE sin "required pipelines", un MR que borre el `include` de la plantilla podría eludir el gate. Residual aceptado; `nightly-audit` lo detecta después del merge.
2. Tras aprobar, hay que reintentar `approval-gate` manualmente.
3. `approvers.yml` de ejemplo y `approval_gate.py` no reflejan todavía las reglas confirmadas; deben actualizarse antes de E3.
4. Sin contenido real de la KB en el repositorio (`business/`, `requirements/`, `architecture/`, `testing/`, `design/` no existen aquí).
5. Sin proyecto de pruebas CE 14.0.0 creado.

## Riesgos
- **Alto:** un PAT con acceso completo expuesto a MR permitiría cambiar aprobaciones (mitigado con C11, pendiente de E4).
- **Alto:** si S-A o S-B fallan en 14.0.0, el diseño cambia antes de implementar.
- **Medio:** fricción por reintentos manuales y falsos positivos.
- **Medio:** validez limitada de E5 y E7 con datos sintéticos.

## Preguntas abiertas para requirements engineering
1. Política de cuentas compartidas: un aprobador válido puede aprobar un cambio que él mismo ha propiciado si la cuenta es compartida.
2. Contenido inicial de las cinco carpetas KB para poder probar validación y aprobaciones.
3. Criterio de falso positivo: quién lo decide y con qué muestra.
4. Frecuencia y responsable de la revisión de `nightly-audit`.
5. Ubicación real de las carpetas KB (raíz o bajo `kb/`) y valor de `KB_ROOTS`.

## Criterios de entrada al Requirements Context Pack
- Gates G0–G5 aprobados (cumplido, según registro del run).
- E1–E4 ejecutados con resultado registrado, o aceptados como supuesto explícito por el owner.
- `approvers.yml` y `approval_gate.py` actualizados a las reglas confirmadas.
- Preguntas abiertas 1–5 respondidas o declaradas como supuestos.

## Lo que requirements engineering no debe tomar como dado
- Ninguna historia de usuario ni regla de negocio de esta lista está validada. Deben derivarse de este paquete con evidencia propia.
- Los umbrales de éxito son los aceptados por el owner, no medidos.
- La compatibilidad de 14.0.0 no está verificada.

## Trazabilidad
Oportunidad (`SOL-GLMR-OM-001`) → problema (`SOL-GLMR-PF-001`) → conceptos C1–C12 (`SOL-GLMR-CP-001`) → diseño (`SOL-GLMR-SC-001`) → experimentos (`SOL-GLMR-EP-001`) → handoff (este documento).
