# Decisión G1 — kb-analitica-okf-re-20261208

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregable: requirements/context-packs/RCP-001-kb-analitica-kpi-s1.md (T01)
- Resultado técnico de T01: CONDITIONAL. Se registra como propuesta READY porque el run exige READY para aprobar; la readiness CONDITIONAL queda reflejada en las condiciones de abajo.

## Comprobaciones
- validate_okf.py sobre RCP-001: OK (sin aprobación humana).
- validate_pathmap.py --type RCP: valid true.

## Condiciones abiertas
1. RQ-05 / IM-Q7 / BRISK-02 (bloqueante para gobierno de T02): delegación de la aprobación de release y main.
2. C-01: actualizar el handoff de ideación. E3 y E4 se ejecutaron con datos sintéticos, pero handoff.yaml dice experiment_results vacío y H3/H4 not-tested. Los requisitos no deben depender de H3 o H4 como validadas.
3. C-02: el visor no muestra valores calculados de KPI (BR-010).
4. C-03: único aprobador de release y main; riesgo de cuello de botella.
5. G-01 (BOQ-03): línea base y meta de KPI, pendientes.
6. G-02, G-03 (IM-Q2, IM-Q3): cardinalidades y labels pendientes.
7. G-04 (IM-Q8): regla para merge request cerrado sin aprobar, pendiente.
8. G-05 a G-10: requisitos no especificados (accesibilidad, seguridad, operación del MR), umbrales E1 a E4, participantes para E0 a E2, repositorio de prueba para E3, criterio S1 → S2 y /spend con valor negativo y fecha.
9. G-11 (HUE-01, HUE-02): trazabilidad de BR-011 y BR-005 a BR-008 hacia capacidad y objetivo; afecta a S2.
