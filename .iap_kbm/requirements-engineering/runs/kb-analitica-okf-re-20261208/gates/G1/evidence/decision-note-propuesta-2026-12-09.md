# Propuesta de decisión G1 (reaprobación) — kb-analitica-okf-re-20261208

- Estado: PROPUESTA, pendiente de decisión humana. No aprobada.
- Decisión propuesta: APROBADO CON CONDICIONES
- Actor: human:<nombre> (a completar por la persona que aprueba; el script no autentica)
- Motivo de la reaprobación: G1 quedó reabierto por la edición de RCP-001 (versión 0.1.1, cambios de G-06, RQ-01 y RQ-03). Ver run de origen en gates/G1/decision-note.md.
- Entregable: requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md (versión 0.1.1, status draft)
- Resultado técnico de T01: CONDITIONAL (registrado como READY porque el run exige READY para aprobar).

## Cambios desde la aprobación anterior
- G-06: umbrales de E1 a E4 confirmados por human:ianache el 2026-12-08 (RQ-01).
- RQ-01 y RQ-03: cerradas con la decisión registrada.
- Condición 2 de la aprobación anterior (C-01, handoff de ideación): resuelta. handoff.yaml registra experiment_results de E3 y E4 en sintético; experiment-plan.md línea 32 corregida; requirements-handoff.md sin las preguntas resueltas.

## Comprobaciones
- validate_okf.py sobre RCP-001: OK (perfil documental; no equivale a aprobación).
- workflow.py check tras las ediciones: G1 reabierto por edición posterior a la aprobación; a aprobar de nuevo.

## Condiciones abiertas
1. RQ-05 / IM-Q7 / BRISK-02 (bloqueante para gobierno de T02): delegación de la aprobación de release y main.
2. C-02: el visor no muestra valores calculados de KPI (BR-010).
3. C-03: único aprobador de release y main; riesgo de cuello de botella.
4. G-01 (BOQ-03): línea base y meta de KPI, pendientes.
5. G-02 y G-03 (IM-Q2, IM-Q3): cardinalidades y labels pendientes.
6. G-04 (IM-Q8): regla para merge request cerrado sin aprobar, pendiente.
7. G-05, G-07, G-08 (resuelta en parte por RQ-03), G-09 y G-10: requisitos no especificados (accesibilidad, seguridad, operación del MR), participantes para E0 a E2, criterio S1 → S2, /spend con valor negativo y fecha.
8. G-11 (HUE-01, HUE-02): trazabilidad de BR-011 y BR-005 a BR-008 hacia capacidad y objetivo; afecta a S2.
9. H1 y H2 no ejecutadas (RQ-02): no tratar como validadas.
