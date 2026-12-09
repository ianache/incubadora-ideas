# Decisión G6 — kb-analitica-negocio-20261208

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregable: business/context-packs/BCP-001-kb-analitica-kpi.md (T06, sección 12)
- Resultado técnico de T06: CONDITIONAL. Se registra como propuesta READY porque el run exige READY para aprobar; la readiness CONDITIONAL queda reflejada en las condiciones de abajo.

## Comprobaciones
- check_pack.py: 0 errores, 0 avisos, 43 documentos.
- validate.py sobre BCP-001: OK (sin aprobación humana).
- Matriz BO → BCAP → BR → TRM → IMD/BSN en BCP-001 §12.3.

## Condiciones abiertas (riesgos para el handoff a requirements engineering)
1. IM-Q7 / BSN-Q1 (alta): delegación de la aprobación en release y main (BRISK-02).
2. IM-Q2 (alta): cardinalidad KPI–objetivo y KPI–medición.
3. IM-Q3 (alta): label de tipo faltante o repetido, y milestone opcional.
4. BOQ-03 (media): línea base y meta de cada KPI. BO-001 sigue sin medición de referencia.
5. HUE-01: BR-011 (acceso a horas, condicional a S2) no enlaza BCAP ni BO.
6. HUE-02: BR-005 a BR-008 enlazan BCAP-002 sin BO; el vínculo BCAP-002 → BO-001 es inferido.
7. HUE-03: no hay escenario de registro de horas (BSN-002 pendiente si se decide S2).
8. IM-Q1, IM-Q4, IM-Q5, IM-Q6 e IM-Q8: prioridad media o baja, pendientes.
