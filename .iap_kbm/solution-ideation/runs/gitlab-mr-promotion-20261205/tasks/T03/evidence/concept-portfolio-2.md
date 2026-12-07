---
type: SOL
id: SOL-GLMR-CP-001
title: Portfolio de conceptos para la promoción de MR en GitLab CE 14.0.0
description: Doce alternativas divergentes para validar, aprobar y promocionar cambios de la KB entre feat/*, develop y main en GitLab CE 14.0.0, con aprobaciones por carpeta (2 por carpeta en ambas ramas), criterios de éxito aceptados y restricciones verificadas por el owner. Se registran todas, incluidas las descartadas.
version: 0.2.0
status: draft
owner: human:kb-owner
classification: internal
tags: [gitlab, ci, promocion, gobierno, kb, alternativas, g3]
ideation_stage: creative-concepts
generated:
  by: creative-concept-explorer/0.4.0
  at: 2026-12-05T14:00:00-05:00
sources:
  - resource: design/ideation/gitlab-mr-promotion-20261205/problem-framing.md
  - resource: design/ideation/gitlab-mr-promotion-20261205/opportunity-map.md
  - resource: .iap_kbm/solution-ideation/runs/gitlab-mr-promotion-20261205/gates/G0/scope.md
  - resource: .iap_kbm/solution-ideation/runs/gitlab-mr-promotion-20261205/gates/G2/gate-evidence.yaml
related: [SOL-GLMR-PF-001, SOL-GLMR-OM-001]
---

# Portfolio de conceptos (12 alternativas)

## Restricciones de partida (hechos declarados por el owner)
- GitLab **CE 14.0.0**, con PAT de acceso completo a la API.
- Carpetas KB → grupos: `business` y `requirements` → `kb/af`; `architecture` → `kb/arq`; `design` → `kb/arq` **o** `kb/dev`; `testing` → `kb/qa`; `kb/admins` gobierna el control.
- **2 aprobaciones por carpeta** en `develop` y en `main`.
- Volumen: hasta 10 MR cada 30 min hacia `develop`; ~40 % después hacia `main`. Media de merge actual ≈30 min.
- Criterios de éxito aceptados: 0 MR inválidos en ramas; 0 fusiones sin aprobaciones; validación p95 ≤ 10 min; falsos positivos ≤ 5 %; 100 % de publicaciones trazables; 0 auto-modificaciones de reglas; incremento de merge ≤ +15 min p50.

## Técnicas aplicadas
- **Análogos de otros sectores:** doble firma ("cuatro ojos") de la banca (C11) y gestión de versiones de paquetes con artefacto inmutable (C4).
- **SCAMPER (sustituir, combinar):** C2 sustituye la validación completa por una escalonada; C1+C11 combina aprobación con separación de credenciales.
- **Inversión de supuestos:** C5 supone que un MR no es de confianza y diseña el control posterior, no el previo.
- **Combinatoria:** C12 combina aprobación por carpeta con exclusión del autor.

Total: 12 ideas distintas. Incremental: C6. Disruptiva: C5. Bajo coste: C9.

## Portafolio

| ID | Concepto | Idea central | Eje | Estado |
|---|---|---|---|---|
| C1 | Gate de aprobación por API | Job que lee `ci/approvers.yml` de la rama destino, consulta aprobaciones del MR y exige 2 por carpeta tocada | Enforcement | Candidato central |
| C2 | Promoción escalonada | `feat→develop` con validación ligera; `develop→main` con validación completa y perfil de publicación | Flujo | Candidato |
| C3 | CODEOWNERS con aprobación obligatoria | Reglas nativas de GitLab | Enforcement nativo | Descartado (EE) |
| C4 | Release por snapshot inmutable | `main` recibe solo un artefacto `kb-<sha>` ya validado; etiqueta manual | Trazabilidad | Candidato |
| C5 | Auditoría detectiva nocturna | Job programado sobre `main` que revalida y reporta | Control posterior | Complemento |
| C6 | Validación por cambios | `rules:changes` para ejecutar solo validaciones de carpetas afectadas | Rendimiento | Incremental, posterior |
| C7 | Bot de estado externo | Servicio externo que publica estados de aprobación | Infraestructura | Descartado: otro punto de fallo |
| C8 | Commits firmados | Verificar firma GPG/SSH antes de aceptar | Identidad | Opcional |
| C9 | Hooks locales espejo | `pre-commit` que replica la validación OKF | Shift-left | Bajo coste; no es control |
| C10 | Cola de integración en `develop` | Rebase obligatorio y cola de MR para evitar colisiones | Concurrencia | Revisar con el pico de 10 MR/30 min |
| C11 | Separación de credenciales | Jobs de validación con token de mínimo privilegio; PAT completo solo en publicación de `main` y `tag-release`, en variables protegidas y ramas protegidas | Seguridad | Candidato obligatorio |
| C12 | Exclusión del autor en el conteo | Un MR no cuenta como aprobación de su propio autor, y `design` cuenta cualquiera de `kb/arq` o `kb/dev` | Gobierno | Candidato |

## Notas por concepto
- **C1** es el núcleo: cubre aprobadores por carpeta sin EE. Límite: la aprobación se evalúa al ejecutar el job, así que tras aprobar hay que reintentar el pipeline. Riesgo: depende de la API de approvals de 14.0.0 (no verificada).
- **C2** separa coste y rigor. Con 40 % del volumen hacia `main`, la validación completa solo en `main` reduce el coste de cada MR de `develop`.
- **C3** es válida en EE; en CE 14.0.0 no aplica.
- **C4** da trazabilidad sin automatizar la decisión: el tag sigue siendo manual.
- **C5** no sustituye al gate; sirve de red para cambios que eludan el pipeline. Es la alternativa disruptiva porque invierte el supuesto de confianza.
- **C6** reduce tiempo, pero con KB pequeña aporta poco. Se puede añadir después.
- **C7** añade infraestructura sin necesidad demostrada.
- **C8** mejora identidad, pero exige gestión de claves en todos los autores. Opcional.
- **C9** da feedback local. No es control: un commit sin hook pasa igual.
- **C10** solo compensa si hay colisiones reales. El pico de 10 MR/30 min lo hace plausible; hay que medirlo.
- **C11** responde al riesgo del PAT completo: un MR no debe poder usarlo para cambiar aprobaciones. Es obligatorio con la configuración actual.
- **C12** evita que el autor se apruebe a sí mismo. Requiere confirmar si el autor pertenece a `kb/af`, `kb/arq`, `kb/dev` o `kb/qa`.

## Supuestos, incertidumbres y riesgos
- **Semántica de "2 aprobaciones por carpeta":** no está confirmada. Si un MR toca `business` y `architecture`, ¿son 2 aprobaciones de `kb/af` y 2 de `kb/arq`, o 2 en total? Y en `design`, ¿2 de cualquiera de los dos grupos, o 2 de cada uno?
- **Aprobador que es también autor:** C12 supone que no cuenta, pero no está confirmado.
- **Pico de carga:** no hay datos de ejecución de pipelines; el criterio p95 ≤ 10 min no está probado.
- **Hipótesis no validadas:** H1 y H2 de `opportunity-map.md` siguen sin prueba.
- **Versión 14.0.0:** `workflow:rules`, `default:` e `interruptible` no están verificados (supuesto aceptado en G2).

## Descartes y razones
- C3: requiere EE.
- C7: punto de fallo y coste sin beneficio demostrado en esta fase.

## Handoff y trazabilidad
- Problema (`SOL-GLMR-PF-001`) → oportunidades (`SOL-GLMR-OM-001`) → conceptos C1–C12 → por decidir en G4: combinación de C1 + C2 + C4 + C11 (+ C12 si se confirma).
- Preguntas abiertas para el owner: semántica de 2 aprobaciones por carpeta con MR multi-carpeta; exclusión del autor; si C10 entra en el alcance inicial.
