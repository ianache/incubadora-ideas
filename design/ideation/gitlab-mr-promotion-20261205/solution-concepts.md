---
type: SOL
id: SOL-GLMR-SC-001
title: Diseño propuesto de promoción de MR para la KB en GitLab CE 14.0.0
description: Comparación de conceptos (C1–C12) y diseño recomendado para la promoción de MR feat/* → develop → main en GitLab CE 14.0.0, con 2 aprobaciones por carpeta en ambas ramas, separación de credenciales y límites conocidos. Pendiente de selección humana (G4).
version: 0.3.0
status: draft
owner: human:kb-owner
classification: internal
tags: [gitlab, ci, promocion, gobierno, kb, aprobaciones, g4]
ideation_stage: solution-concepts
generated:
  by: solution-concept-architect/0.4.0
  at: 2026-12-05T15:00:00-05:00
sources:
  - resource: design/ideation/gitlab-mr-promotion-20261205/concept-portfolio.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/problem-framing.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/artifacts/templates-repo/kb-promotion.gitlab-ci.yml
  - resource: design/ideation/gitlab-mr-promotion-20261205/artifacts/consumer/.gitlab-ci.yml
related: [SOL-GLMR-PF-001, SOL-GLMR-OM-001, SOL-GLMR-CP-001]
---

# Diseño propuesto (pendiente de selección humana)

## Restricciones y criterios
- GitLab **CE 14.0.0**, sin funciones de EE (CODEOWNERS obligatorio, approval rules multinivel, required pipelines).
- Aprobaciones por carpeta: `business` y `requirements` → `kb/af`; `architecture` → `kb/arq`; `design` → `kb/arq` **o** `kb/dev`; `testing` → `kb/qa`; `kb/admins` gobierna. **2 aprobaciones por carpeta** en `develop` y `main`.
- Un MR no puede relajar sus propias reglas.
- Criterios de éxito aceptados (ver `problem-framing.md`): 0 MR inválidos en ramas; 0 fusiones sin aprobaciones; p95 de validación ≤ 10 min; falsos positivos ≤ 5 %; 100 % de publicaciones trazables; 0 auto-modificaciones de reglas; merge ≤ +15 min p50 (media actual ≈30 min).
- Volumen: hasta 10 MR/30 min hacia `develop`; ~40 % después hacia `main`.

## Comparación resumida

| Concepto | CE 14.0.0 | Aprobación por carpeta | Un MR no puede relajarla | Fricción | Decisión propuesta |
|---|---|---|---|---|---|
| C1 gate por API | Sí | Sí | Sí (lee rama destino) | Media (reintento) | **Seleccionado** |
| C2 promoción escalonada | Sí | Parcial | Sí | Baja | **Seleccionado** |
| C3 CODEOWNERS/EE | No | Sí | Sí | Baja | Descartado (EE) |
| C4 snapshot y tag manual | Sí | No | Sí | Baja | **Seleccionado** |
| C5 auditoría nocturna | Sí | No | Detectivo | Ninguna | **Seleccionado** |
| C6 rules:changes | Sí | No | No aplica | Ninguna | Opcional, posterior |
| C7 bot externo | Sí | Sí | Sí | Alta (infra) | Descartado |
| C8 commits firmados | Sí | No | No aplica | Alta | Opcional |
| C9 hooks locales | Sí | No | No | Baja | Opcional |
| C10 cola de integración | Parcial | No | No aplica | Alta | Pendiente de medir el pico |
| C11 separación de credenciales | Sí | No | Sí (limita el PAT) | Baja | **Seleccionado (obligatorio)** |
| C12 exclusión del autor | Sí | Sí | Sí | Baja | **Seleccionado (confirmado por el owner)** |

## Diseño recomendado

### Flujo
1. `feat/<nombre>` → `develop`: MR. Pipeline: `branch-policy`, `yaml-lint`, `kb-validate`, `approval-gate`.
2. `develop` → `main`: MR solo desde `develop`. Mismos jobs, `kb-validate` con perfil de publicación, y aprobaciones de la regla de `main`.
3. Tras merge en `main`: `kb-snapshot` genera el artefacto; `tag-release` es **manual**.
4. Cada noche: `nightly-audit` revalida `main` con perfil de publicación.

### Credenciales (C11)
- **Jobs de MR** (`branch-policy`, `yaml-lint`, `kb-validate`, `approval-gate`): token de **mínimo privilegio** (lectura de MR, aprobaciones y miembros de grupo). Se evita el PAT completo.
- **Jobs de publicación** (`kb-snapshot`, `tag-release`, `nightly-audit`): PAT completo, solo en variables **protegidas y enmascaradas**, disponibles únicamente en ramas protegidas (`main`, `develop`).
- Así un MR no puede leer el PAT completo ni usarlo para cambiar aprobaciones (criterio 6).
- Nota: `tag-release` requiere ámbito `api`, por lo que ese job sí necesita el PAT completo.

### Control de aprobaciones (`ci/approvers.yml`)
- Cada regla tiene `path`, `targets`, `approvals_required` y `approvers` (grupos `kb/*`).
- Se lee desde `origin/<target>`, no desde el MR.
- Prefijo más largo gana; fichero sin regla => fallo (fail closed).
- Las reglas de `ci/` y `.gitlab-ci.yml` exigen aprobación de `kb/admins`.
- `design` admite cualquiera de `kb/arq` o `kb/dev`; el resto, un único grupo.
- **Conteo en MR multi-carpeta (confirmado):** se exigen 2 aprobaciones por cada carpeta tocada, del grupo que la gobierna. Una misma persona puede contar para varias carpetas si pertenece a sus grupos.
- **Autor excluido (confirmado):** el autor del MR no cuenta como aprobador, aunque pertenezca al grupo exigido.

### Distribución por plantilla central (decisión humana, G0)
- La lógica de gobierno vive en `kb/ci-templates`, versionado con tags protegidos.
- Cada proyecto KB importa `kb-promotion.gitlab-ci.yml` con `include: project:` fijado a un tag.
- Los scripts se descargan por API desde el mismo tag antes de cada job (`.kb-gov/`).
- Cambiar la lógica exige MR en la plantilla, nuevo tag y actualización del `ref` en cada consumidor.

### Jobs
| Job | Etapa | Cuándo | Función | Credencial |
|---|---|---|---|---|
| branch-policy | guard | MR | Origen válido: `feat/*` → develop; solo develop → main | Mínimo privilegio |
| yaml-lint | lint | MR, develop, main | Valida `.gitlab-ci.yml` y `approvers.yml` | Mínimo privilegio |
| kb-validate | lint | MR, develop, main | Frontmatter OKF, IDs, referencias, secretos; `--publication` en main | Mínimo privilegio |
| approval-gate | approvals | MR | Aprobaciones por carpeta según `approvers.yml` de la rama destino | Mínimo privilegio |
| kb-snapshot | release | main | Artefacto `.tar.gz` con manifiesto | PAT protegido |
| tag-release | release | main, manual | Etiqueta `kb-<timestamp>` | PAT protegido (`api`) |
| nightly-audit | audit | programado en main | Revalidación con perfil de publicación | PAT protegido |

## Límites conocidos (riesgos aceptados si se elige este diseño)
1. **Bypass por edición del `.gitlab-ci.yml` del consumidor**: sin "required pipelines" de EE, un MR que borre la línea `include` y tenga aprobaciones suficientes podría eludir el gate. Mitigación: regla de `kb/admins` sobre ese fichero y `nightly-audit` lo detecta después del merge. Reduce el riesgo, no lo elimina. Residual aceptado en CE.
2. **Reintento manual**: tras aprobar hay que ejecutar "Retry" en `approval-gate`.
3. **Arranque**: `approval-gate` falla si `ci/approvers.yml` no existe en la rama destino. Hay que crearlo en `develop` y `main` antes de activar el job.
4. **Auto-aprobación**: la exclusión del autor se aplica en `approval_gate.py`. No evita que un aprobador válido apruebe un cambio de una cuenta compartida. Requiere política de cuentas.
6. **Versión 14.0.0**: `workflow:rules`, `default:` e `interruptible` (dentro de `default:`) no verificados. Supuesto aceptado en G2; comprobar en la instancia.
7. **Carga de pico**: 10 MR/30 min no tiene prueba de latencia; p95 ≤ 10 min sin medir.
8. **Artefactos a actualizar**: `ci/approvers.yml` de ejemplo (`artifacts/consumer/`) y `approval_gate.py` deben reflejar 2 aprobaciones y los grupos reales. Pendiente.

## Validación realizada (local, sin GitLab)
- Lo validado en la versión anterior (compilación de scripts y parseo YAML) sigue aplicando al artefacto actual, pero no se ha repetido en esta versión.
- **No validado en GitLab**: ningún job se ha ejecutado en runner.

## Próximos pasos propuestos
1. Revisión humana de esta propuesta y selección de conceptos (G4).
3. Actualizar `approvers.yml` y `approval_gate.py` con grupos y cifras reales.
4. Crear proyecto de pruebas CE 14.0.0 y ejecutar el pipeline con MR de prueba (incluye la comprobación de `default:` + `interruptible`).
5. Crear `kb/ci-templates` con tags protegidos y publicar `v1.0.0`.
