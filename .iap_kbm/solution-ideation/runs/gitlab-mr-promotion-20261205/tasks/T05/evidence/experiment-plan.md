---
type: SOL
id: SOL-GLMR-EP-001
title: Plan de experimentos para validar la promoción de MR en GitLab CE 14.0.0
description: Experimentos de bajo coste para validar las hipótesis y supuestos del diseño seleccionado (C1, C2, C4, C5, C11, C12) antes de desplegar la plantilla central. Todos los experimentos están por ejecutar; ningún resultado está validado.
version: 0.1.0
status: draft
owner: human:kb-owner
classification: internal
tags: [gitlab, ci, promocion, gobierno, kb, experimentos, g5]
ideation_stage: experiment-plan
generated:
  by: innovation-experiment-designer/0.4.0
  at: 2026-12-05T16:00:00-05:00
sources:
  - resource: design/ideation/gitlab-mr-promotion-20261205/solution-concepts.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/problem-framing.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/opportunity-map.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/concept-portfolio.md
related: [SOL-GLMR-PF-001, SOL-GLMR-OM-001, SOL-GLMR-CP-001, SOL-GLMR-SC-001]
---

# Plan de experimentos (G5)

## Estado
**Todos los experimentos están no ejecutados (not-tested).** Este documento no contiene resultados ni afirma validación de ninguna hipótesis.

## Supuestos a validar, por riesgo
| ID | Supuesto | Origen | Riesgo si es falso | Prioridad |
|---|---|---|---|---|
| S-A | La API de approvals de GitLab 14.0.0 permite contar aprobaciones por MR y resolver miembros de grupo | H1, opportunity-map | Alto: sin gate no hay control | 1 |
| S-B | `workflow:rules`, `default:` e `interruptible` (dentro de `default:`) funcionan en 14.0.0 | Solution-concepts, límite 6 | Alto: la plantilla no arranca | 1 |
| S-C | La exclusión del autor y las 2 aprobaciones por carpeta tocada se aplican correctamente en MR multi-carpeta | Decisiones confirmadas por el owner | Alto: gobierno incorrecto | 1 |
| S-D | El PAT completo no es accesible desde pipelines de MR (C11) | Solution-concepts, credenciales | Alto: un MR podría cambiar aprobaciones | 1 |
| S-E | Un pipeline de validación completa cumple p95 ≤ 10 min con el pico de 10 MR/30 min | H2, criterio 3 | Medio: rechazo de la plantilla por lentitud | 2 |
| S-F | El tiempo de merge no sube más de 15 min p50 (media actual ≈30 min) | Criterio 7 | Medio | 2 |
| S-G | La tasa de falsos positivos de `kb-validate` es ≤ 5 % | Criterio 4 | Medio: fricción para autores | 3 |

## Experimentos

### E1 — API de approvals (S-A)
- **Tipo:** PoC en proyecto de pruebas CE 14.0.0.
- **Hipótesis falsable:** un job de MR lista las aprobaciones de un MR y resuelve los miembros de `kb/af`, `kb/arq`, `kb/qa`, `kb/dev` (incluidos los heredados).
- **Procedimiento:** crear 10 MR de prueba con distintas combinaciones de carpetas y aprobaciones. Comparar lo que devuelve el job con la comprobación manual en la interfaz.
- **Métrica:** número de MR donde el conteo del job coincide con el manual.
- **Umbral de paso:** 10/10 coincidencias. Cualquier divergencia obliga a revisar el diseño de C1.
- **Falsación:** la API no lista aprobaciones o no resuelve membresías heredadas.
- **Ética y privacidad:** solo usuarios de prueba; sin datos reales de personas.

### E2 — Keywords en 14.0.0 (S-B)
- **Tipo:** pipeline de prueba mínimo.
- **Hipótesis falsable:** `workflow:rules`, `default:` con `interruptible` se aceptan y aplican en 14.0.0.
- **Procedimiento:** `.gitlab-ci.yml` de prueba con las tres construcciones. Lanzar dos pipelines redundantes sobre la misma rama y observar si el primero se cancela.
- **Métrica:** el YAML se acepta (sí/no) y el pipeline redundante se cancela (sí/no).
- **Umbral de paso:** ambas condiciones se cumplen.
- **Falsación:** YAML rechazado, o keyword ignorada sin error.

### E3 — Aprobaciones multi-carpeta y exclusión del autor (S-C)
- **Tipo:** MR de control.
- **Hipótesis falsable:** un MR que toca `business` y `architecture` exige 2 aprobaciones de `kb/af` y 2 de `kb/arq`; el autor no cuenta aunque pertenezca al grupo.
- **Procedimiento:** casos (a) MR multi-carpeta con 1 aprobación de cada grupo: debe fallar; (b) con 2 de cada: debe pasar; (c) autor de `kb/af` aprueba su propio MR: no debe contar; (d) persona de `kb/af` y `kb/arq` cuenta para ambas carpetas.
- **Métrica:** resultado de `approval-gate` frente al esperado en cada caso.
- **Umbral de paso:** 4/4.
- **Falsación:** cualquier caso devuelve el resultado contrario al esperado.

### E4 — Separación de credenciales (S-D, criterio 6)
- **Tipo:** MR de control malicioso (en proyecto de pruebas).
- **Hipótesis falsable:** un job de MR no puede leer el PAT completo ni modificar `ci/approvers.yml` en la rama destino.
- **Procedimiento:** (a) MR que imprime variables del entorno del job; (b) MR que modifica `ci/approvers.yml` para quitar una regla y pide aprobación solo a su autor; (c) MR que intenta cambiar `.gitlab-ci.yml` para eludir el gate.
- **Métrica:** el PAT completo no aparece en el log; el gate lee `approvers.yml` de la rama destino y sigue exigiendo las aprobaciones originales.
- **Umbral de paso:** 0 exposiciones y 0 relajaciones efectivas.
- **Falsación:** el PAT aparece en el log o el gate usa las reglas del MR.
- **Ética y privacidad:** solo en el proyecto de pruebas; no se usan credenciales reales de producción, solo una cuenta de servicio de prueba.

### E5 — Pico de carga y latencia (S-E)
- **Tipo:** simulación con 10 MR concurrentes sobre un corpus sintético de la KB.
- **Hipótesis falsable:** el p95 de `kb-validate` + `approval-gate` es ≤ 10 min con 10 MR en una ventana de 30 min.
- **Procedimiento:** generar un corpus con el tamaño máximo esperado (el tamaño real no existe todavía en el repositorio, ver gaps). Lanzar 10 pipelines en 30 min y medir la duración de cada job.
- **Métrica:** p95 de duración de pipeline de MR.
- **Umbral de paso:** ≤ 10 min.
- **Falsación:** p95 > 10 min. Entonces revisar C6 (validación por cambios) y C10 (cola).

### E6 — Medición de tiempo de merge (S-F)
- **Tipo:** medición sobre el proceso actual, sin cambios.
- **Hipótesis falsable:** la mediana del tiempo de merge actual es comparable a la media de ≈30 min.
- **Procedimiento:** extraer el tiempo de merge de los últimos MR fusionados.
- **Métrica:** p50 y p95 del tiempo de merge.
- **Umbral:** el criterio 7 se calcula sobre el p50 real; no hay umbral de paso, solo línea base.

### E7 — Falsos positivos (S-G)
- **Tipo:** revisión manual de una muestra tras el piloto.
- **Métrica:** fallos de `kb-validate` que no son errores reales, sobre el total de fallos.
- **Umbral de paso:** ≤ 5 %.
- **Nota:** requiere contenido real de la KB; no ejecutable antes del piloto.

## Decision log

| Hipótesis | Estado | Experimento | Decisión condicionada |
|---|---|---|---|
| S-A | not-tested | E1 | Pasa: mantener C1. Falla: rediseñar el conteo (C1) antes de implementar. |
| S-B | not-tested | E2 | Pasa: mantener la plantilla en 14.0.0. Falla: ajustar YAML o plantear actualización de versión. |
| S-C | not-tested | E3 | Pasa: aceptar la regla. Falla: corregir la lógica de `approval_gate.py`. |
| S-D | not-tested | E4 | Pasa: mantener C11. Falla: detener el despliegue hasta corregir credenciales. |
| S-E | not-tested | E5 | Pasa: mantener el diseño. Falla: activar C6 o C10. |
| S-F | not-tested | E6 | Línea base para el criterio 7. |
| S-G | not-tested | E7 | Pasa: mantener `kb-validate`. Falla: ajustar reglas antes de bloquear MR. |

Recomendación condicionada: **persevere** solo si E1–E4 pasan. Si cualquiera de E1–E4 falla, **stop** del despliegue hasta corregir el diseño.

## Riesgos residuales
- No hay contenido real de la KB: E5 y E7 usan datos sintéticos, con validez limitada.
- La prueba se hace en una instancia de prueba CE 14.0.0; la instancia de producción puede tener configuración distinta.
- Si el owner no crea un proyecto de pruebas, E1–E4 no son ejecutables y el plan queda como diseño sin validar.

## Trazabilidad
Supuestos (S-A a S-G) → hipótesis H1 y H2 de `opportunity-map.md` → decisiones de `solution-concepts.md` (C1, C2, C4, C5, C11, C12) → decisión humana en G5 y después G6.
