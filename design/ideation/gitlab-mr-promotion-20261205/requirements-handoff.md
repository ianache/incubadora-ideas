---
type: SOL
id: SOL-GLMR-RH-001
title: Handoff a requirements engineering para la promoción de MR en la KB (GitLab CE 14.0.0)
description: Paquete de entrada para requirements engineering con el concepto seleccionado, supuestos y experimentos pendientes, límites, riesgos, preguntas abiertas y criterios de entrada al Requirements Context Pack. Regenerado desde cero a partir de los documentos de G0–G5. No contiene historias de usuario ni reglas de negocio validadas.
version: 0.3.0
status: stable
owner: human:kb-owner
classification: internal
tags: [gitlab, ci, promocion, gobierno, kb, handoff, requirements, g6]
ideation_stage: handoff
generated:
  by: innovation-requirements-handoff/0.4.0
  at: 2026-12-05T17:30:00-05:00
sources:
  - resource: design/ideation/gitlab-mr-promotion-20261205/problem-framing.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/opportunity-map.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/concept-portfolio.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/solution-concepts.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/experiment-plan.md
  - resource: .iap_kbm/solution-ideation/runs/gitlab-mr-promotion-20261205/gates/G0/scope.md
  - resource: .iap_kbm/solution-ideation/runs/gitlab-mr-promotion-20261205/ledger.yaml
related: [SOL-GLMR-PF-001, SOL-GLMR-OM-001, SOL-GLMR-CP-001, SOL-GLMR-SC-001, SOL-GLMR-EP-001]
---

# Handoff a requirements engineering (G6)

## Estado del paquete
- **Borrador.** Ningún requisito, historia de usuario ni regla de negocio está validado.
- Experimentos E1–E7 (`experiment-plan.md`): **no ejecutados**.
- Gates G0–G5 con aprobación registrada. Las aprobaciones son **declaraciones** del owner: el run indica `actor_authenticated_by_script: false` en cada decisión.

## Cumplimiento del contrato de entrada
| Entrada | Estado |
|---|---|
| Escenario | Evolution (flujo existente de promoción sobre la KB) |
| Objetivo y restricciones | Cubiertos (G0, `problem-framing.md`) |
| Usuarios y actores | Cubiertos; grupos verificados por el owner |
| Evidencias y fuentes | Declaraciones humanas e inspección del repositorio. Sin fuentes externas (fuera de alcance de G0) |
| Baseline | Parcial: volumen y merge medios; tasa de errores de formato sin medir |
| Gates precedentes | G0–G5 aprobados; los supuestos declarados se listan abajo |

## Mapa de conceptos clave

```mermaid
flowchart LR
    P["Problema: cambios KB sin validar, aprobaciones por carpeta no nativas en CE 14.0.0"] --> O["Oportunidad: gate por API + promocion escalonada"]
    O --> C["Concepto seleccionado: C1 C2 C4 C5 C11 C12"]
    C --> G["Gobierno: 2 aprobaciones por carpeta tocada, autor excluido"]
    C --> S["Seguridad: PAT separado por tipo de job"]
    G --> H["Hipotesis S-A a S-G"]
    S --> H
    H --> E["Experimentos E1 a E7: not-tested"]
    E --> R["Requisitos a derivar por requirements engineering"]
    C -. "backlog" .-> B["C3 C6 C7 C8 C9 C10"]
```

## Opportunity brief
- **Problema:** un cambio en la KB OKF puede llegar a `develop` o `main` sin validar formato, IDs o referencias. CE 14.0.0 no permite exigir aprobaciones por carpeta de forma nativa. Un MR podría modificar sus propias reglas. `main` no tiene trazabilidad de publicaciones.
- **Actores:** owner de la KB (`human:kb-owner`); autores de cambios; aprobadores por carpeta (`kb/af`, `kb/arq`, `kb/dev`, `kb/qa`); `kb/admins`; responsable de la plantilla central.
- **Volumen y restricciones:** 50 colaboradores; hasta 10 MR cada 30 min hacia `develop`; ~40 % hacia `main`; merge medio ≈30 min; GitLab CE 14.0.0; PAT con acceso completo a la API.
- **Criterios de éxito aceptados:** (1) 0 MR inválidos en ramas; (2) 0 fusiones sin aprobaciones; (3) p95 de validación ≤ 10 min; (4) falsos positivos ≤ 5 %; (5) 100 % de publicaciones trazables; (6) 0 auto-modificaciones de reglas; (7) merge ≤ +15 min p50.

## Concepto seleccionado (propuesta; pendiente de decisión final en G6)
Combinación de **C1** (gate de aprobación por API que lee `ci/approvers.yml` de la rama destino), **C2** (promoción escalonada), **C4** (snapshot inmutable con etiqueta manual), **C5** (auditoría nocturna), **C11** (separación de credenciales) y **C12** (exclusión del autor).

Reglas de gobierno confirmadas por el owner:
- 2 aprobaciones por cada carpeta tocada, del grupo que la gobierna. Una persona puede contar para varias carpetas si pertenece a sus grupos.
- `business` y `requirements` → `kb/af`; `architecture` → `kb/arq`; `design` → `kb/arq` **o** `kb/dev`; `testing` → `kb/qa`.
- El autor del MR no cuenta como aprobador.

## Alternativas no seleccionadas (backlog)
- **C3** CODEOWNERS con aprobación obligatoria: descartado (requiere EE).
- **C6** validación por cambios (`rules:changes`): posterior, cuando la KB crezca.
- **C7** bot externo de estados: descartado (infraestructura adicional).
- **C8** commits firmados: opcional.
- **C9** hooks locales espejo: bajo coste; no es control.
- **C10** cola de integración en `develop`: a revisar con datos de pico.

## Hipótesis y supuestos pendientes de validación
| ID | Supuesto | Experimento | Estado |
|---|---|---|---|
| S-A | La API de approvals de 14.0.0 cuenta aprobaciones y resuelve grupos heredados | E1 | not-tested |
| S-B | `workflow:rules`, `default:` e `interruptible` funcionan en 14.0.0 | E2 | not-tested |
| S-C | 2 aprobaciones por carpeta y exclusión del autor en MR multi-carpeta | E3 | not-tested |
| S-D | El PAT completo no es accesible desde pipelines de MR | E4 | not-tested |
| S-E | p95 ≤ 10 min con 10 MR en 30 min | E5 | not-tested (datos sintéticos) |
| S-F | La mediana del merge actual es comparable a la media de ≈30 min | E6 | not-tested |
| S-G | Falsos positivos ≤ 5 % | E7 | not-tested (requiere contenido real) |

## Límites conocidos
1. Sin "required pipelines" de EE, un MR que borre el `include` de la plantilla podría eludir el gate. Residual aceptado; `nightly-audit` lo detecta después del merge.
2. Tras aprobar, hay que reintentar `approval-gate` manualmente.
3. `approvers.yml` de ejemplo y `approval_gate.py` no reflejan todavía las reglas confirmadas. Deben actualizarse antes de E3.
4. Sin contenido real de la KB en el repositorio: `business/`, `requirements/`, `architecture/`, `testing/` y `design/` no existen aquí.
5. Sin proyecto de pruebas CE 14.0.0.

## Riesgos
- **Alto:** un PAT con acceso completo expuesto a MR permitiría cambiar aprobaciones. Mitigado con C11; pendiente de E4.
- **Alto:** si S-A o S-B fallan en 14.0.0, el diseño cambia antes de implementar.
- **Alto:** las aprobaciones de gate no están autenticadas. Si requirements engineering las usa como evidencia de decisión, debe tratarlas como declaraciones.
- **Medio:** fricción por reintentos manuales y falsos positivos.
- **Medio:** validez limitada de E5 y E7 con datos sintéticos.

## Preguntas abiertas para requirements engineering
1. Cuentas compartidas: un aprobador válido puede aprobar un cambio que él mismo ha propiciado si la cuenta es compartida. ¿Qué política aplica?
2. Contenido inicial de las cinco carpetas KB para probar validación y aprobaciones.
3. Criterio de falso positivo: quién decide y con qué muestra.
4. Frecuencia y responsable de la revisión de `nightly-audit`.
5. Ubicación real de las carpetas KB (raíz o bajo `kb/`) y valor de `KB_ROOTS`.

## Criterios de entrada al Requirements Context Pack
- G0–G5 aprobados (cumplido según el registro del run).
- E1–E4 ejecutados con resultado registrado, o aceptados como supuesto explícito por el owner.
- `approvers.yml` y `approval_gate.py` actualizados a las reglas confirmadas.
- Preguntas abiertas 1–5 respondidas o declaradas como supuestos.

## Lo que requirements engineering no debe tomar como dado
- Ninguna historia de usuario ni regla de negocio de este paquete está validada. Deben derivarse con evidencia propia.
- Los umbrales de éxito son los aceptados por el owner, no medidos.
- La compatibilidad de 14.0.0 no está verificada.
- Las aprobaciones de gate son declaraciones no autenticadas.

## Trazabilidad
Oportunidad (`SOL-GLMR-OM-001`) → problema (`SOL-GLMR-PF-001`) → conceptos C1–C12 (`SOL-GLMR-CP-001`) → diseño (`SOL-GLMR-SC-001`) → experimentos (`SOL-GLMR-EP-001`) → handoff (este documento).
