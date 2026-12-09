---
type: QAR
id: "KBQ-IMP-ACP-001"
title: "Informe de impacto — respuestas a las preguntas abiertas de KBA-ACP-001"
description: "Evaluación de impacto de las seis decisiones HIL sobre las preguntas abiertas del descubrimiento de dominios KBA-ACP-001. Sin aplicación de cambios."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [kb-quality, impacto, ddd]
product: "KBA"
pack: kb-quality-consistency-assurance
skill: kb-question-resolver
generated:
  by: "kb-question-resolver/0.7.0"
  at: "2026-12-09T13:00:00-05:00"
sources:
  - id: "KBA-ACP-001"
    resource: "architecture/domain-discovery/domain-discovery.md"
    title: "Descubrimiento de dominios S1 (stable por G1, sin commit)"
  - id: "IMD-001"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información conceptual (stable)"
  - id: "BR-002"
    resource: "business/rules/BR-002.md"
    title: "BR-002 (stable)"
---
# Informe de impacto — preguntas abiertas de KBA-ACP-001

> Solo lectura: no se aplicó ningún cambio. Las decisiones las tomó el usuario en la sesión y se registran como `human:ianache` (declaración, no autenticación). `approved: false` hasta HIL 2. Evidencia por pregunta en `questions/<id>/question-research.yaml`, anclada al commit `8e3ce1f5`. Los documentos `architecture/` de este run no están commiteados (sin ancla de SHA).

## Decisiones (HIL 1)
| Pregunta | Referencia | Decisión | Candidata |
|---|---|---|---|
| Q-ACP-01 | IM-Q2 | 1 objetivo y 1 medición por KPI; un objetivo agrupa N KPI | C-1 (suspected) |
| Q-ACP-02 | RQ-06 / IM-Q8 | MR cerrado sin aprobar: terminal, se descarta | C-1 (suspected) |
| Q-ACP-03 | RQ-05 / IM-Q7 | Sin delegación en S1; único aprobador human:ianache | C-1 (confirmed) |
| Q-ACP-04 | IM-Q4 | Crear el término «Cambio de definición» | C-1 (suspected) |
| Q-ACP-05 | ACP §4 | D2 se mantiene como Core | C-1 (suspected) |
| Q-ACP-06 | ACP §6.6 | Verificación separada (KBA-BC-003) | C-1 (suspected) |

## Impacto por documento
| Documento | Estado | Preguntas | Clasificación | Cambio necesario |
|---|---|---|---|---|
| `business/information-model/IMD-001-kpi-trazable.md` | stable | 01, 02, 03, 04 | REVISAR_HUMANO | R-01 y R-04 pasan de INFERENCE a FACT; T-DEFINICION-05 a FACT; cerrar IM-Q2, IM-Q7, IM-Q8 e IM-Q4; fila «Cambio de definición» deja de ser «sin término» |
| `business/rules/BR-002.md` | stable | 02, 03 | REVISAR_HUMANO | Cerrar la pregunta de delegación; añadir la condición de cierre sin aprobar |
| `business/rules/BR-003.md` | stable | 01 | SIN_IMPACTO | La decisión coincide con su redacción en singular |
| `business/context-packs/BCP-001-kb-analitica-kpi.md` | stable | 01, 03 | REVISAR_HUMANO | Cerrar IM-Q2 e IM-Q7; nota en BRISK-02 |
| `business/scenarios/BSN-001-publicar-cambio-definicion-kpi.md` | stable | 02, 03 | REVISAR_HUMANO | EXC-03 admite dos resultados; elegir el cierre; cerrar IM-Q8 |
| `requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md` | stable | 01, 02, 03 | REVISAR_HUMANO | Cerrar G-02, G-04, RQ-05 y RQ-06 |
| `requirements/scope-packs/DSP-001-kb-analitica-s1.md` | stable | 01, 02, 03 | REVISAR_HUMANO | Actualizar preparación de US-002 y US-005 y la tabla de bloqueos |
| `requirements/context-packs/user-stories/RCP-001-US-005.md` | stable | 02, 03 | REVISAR_HUMANO | Quitar RQ-05 de las preguntas abiertas; añadir un criterio para el cierre sin aprobar |
| `architecture/adrs/ADR-KBA-002-imposicion-aprobacion-gitlab.md` | stable | 03 | REVISAR_HUMANO | QA-02 (delegación) queda fuera de S1 |
| `business/terms/CTLG-TRM.md` | draft | 04 | ACTUALIZAR | Añadir TRM-020 y subir versión |
| `business/terms/TRM-020-cambio-de-definicion.md` | nuevo | 04 | ACTUALIZAR | Crear (tipo TRM) con la definición del IMD |
| `architecture/domain-discovery/domain-discovery.md` | stable | 01 a 06 | REVISAR_HUMANO | Cerrar las 6 preguntas de §6. Editarlo reabre G1 por hash |
| `architecture/bounded-contexts/KBA-BC-001, KBA-BC-002` | draft | 01 a 04 | ACTUALIZAR | Quitar preguntas cerradas; usar el nuevo término |
| `architecture/domain-model/aggregates/KBA-AGG-001, KBA-AGG-003` y `architecture/domain-events/KBA-EVT-003, KBA-EVT-005` | draft | 01 a 03 | ACTUALIZAR | Quitar la etiqueta INFERENCE/ASSUMPTION y las preguntas cerradas |
| `architecture/domain-model/value-objects/KBA-VO-005-aprobacion-del-patrocinador.md` | draft | 03 | ACTUALIZAR | Cerrar RQ-05 |
| `architecture/context-maps/context-map.md`, `architecture/bounded-contexts/bounded-contexts.md` | stable | 05, 06 | SIN_IMPACTO | Las decisiones coinciden con lo propuesto |

## Reglas evaluadas
- **IMP-PROP-001** (confirmed): las referencias existen en el SHA para los documentos de `business/` y `requirements/`.
- **IMP-STAT-001** (confirmed): 9 documentos stable afectados; ninguno figura como ACTUALIZAR. Exigen nueva aprobación antes de cualquier aplicación.
- **IMP-DUP-001** (suspected): la decisión de Q-ACP-03 repite BR-002 en su redacción actual; la mayor parte del cambio es cerrar la pregunta.
- **IMP-CONT-001** (suspected): BSN-001 EXC-03 admite que el cambio «se queda en EN_CAMBIO o se cierra sin aprobar»; la decisión de Q-ACP-02 elige el cierre. No hay contradicción literal.
- **IMP-STRU-001**: TRM-020 debe crearse con el tipo TRM y el frontmatter del perfil; lo hace `biz-glossary-curator`, no este skill.
- **IMP-VER-001** (confirmed): todo documento modificado debe subir su versión SemVer.
- **IMP-LOG-001** (unverified): no se verificó una entrada de `log.md`; se declara pendiente.
- **IMP-PUB-001** (suspected): RCP-001, DSP-001 y BCP-001 son paquetes que dependen de los documentos afectados.

## Veredicto global
**CONDITIONAL.** No hay conflicto confirmado. Hay 9 documentos stable que exigen revisión humana y hallazgos suspected pendientes.

## Efectos sobre el run DDD `ddd-kb-analitica-s1-20261209`
- Las seis decisiones coinciden con lo propuesto en T01 a T05, salvo que cierran preguntas que los documentos DDD dejaron abiertas. No obligan a rehacer ningún límite.
- Editar `domain-discovery.md`, `bounded-contexts.md` o `context-map.md` reabre G1. Una opción es dejar su texto como está y registrar las decisiones en este informe y en los `answer-hil.yaml`.
- Q-ACP-01 y Q-ACP-02 convierten en FACT dos supuestos de `KBA-AGG-001` y `KBA-AGG-003`; no cambian invariantes.
- G2 sigue en PROPOSED. Cambiar los documentos del modelo táctico y de eventos antes de G2 no reabre ningún gate.

## Estado de HIL 2
Aprobado y aplicado el 2026-12-09 por `human:ianache` (declaración en la sesión). Se editaron 9 documentos `stable` (versión +1 y estado `draft`: IMD-001, BR-002, BCP-001, BSN-001, RCP-001, DSP-001, US-005, US-002 y ADR-KBA-002), se creó TRM-020 y se regeneró CTLG-TRM (1.1.0). Se actualizaron también los documentos DDD en `draft` (BC-001, BC-002, AGG-001 a 003, EVT-003, EVT-005, VO-001, VO-002 y VO-005). No se editaron `domain-discovery.md`, el catálogo de BC ni el context map, para no reabrir G1; las preguntas 5 y 6 no tienen delta. Sin commit.
