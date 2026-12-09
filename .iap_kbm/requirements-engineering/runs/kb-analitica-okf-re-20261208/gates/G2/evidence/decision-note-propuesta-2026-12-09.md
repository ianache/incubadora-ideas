# Propuesta de decisión G2 (reaprobación) — kb-analitica-okf-re-20261208

- Estado: PROPUESTA, pendiente de decisión humana. No aprobada.
- Decisión propuesta: APROBADO CON CONDICIONES (sin cambios de contenido)
- Actor: human:<nombre> (a completar por la persona que aprueba; el script no autentica)
- Motivo de la reaprobación: G2 aparece en riesgo porque G1 está reabierto (cadena de gates). Su línea base de negocio no ha cambiado.
- Base: handoff G6 aprobado del pack business-knowledge, run kb-analitica-negocio-20261208
  - Documento: business/context-packs/BCP-001-kb-analitica-kpi.md (stable, sección 12)
  - Decisión G6: .iap_kbm/business-knowledge/runs/kb-analitica-negocio-20261208/gates/G6/decision-note.md
- Documentos de línea base citados por ID: BO-001, BCAP-001, BCAP-002, STK-001 a STK-005, TRM-001 a TRM-019, BR-001 a BR-011, IMD-001, BSN-001.
- Comprobaciones: check_pack.py 0 errores, 0 avisos, 43 documentos (resultado de la aprobación anterior; no re-ejecutado en esta propuesta).

## Condiciones abiertas
1. IM-Q7 / BSN-Q1 / RQ-05 (alta): delegación de la aprobación en release y main (BRISK-02). Bloquea el gobierno de T02.
2. IM-Q2 (alta): cardinalidad KPI–objetivo y KPI–medición. R-01, R-04 y R-16 son inferencias.
3. IM-Q3 (alta): label de tipo faltante o repetido, y milestone opcional. R-07 y R-08 son desconocidos.
4. BOQ-03 (media): línea base y meta de cada KPI. BO-001 sigue sin medición de referencia.
5. HUE-01: BR-011 no enlaza capacidad ni objetivo.
6. HUE-02: BR-005 a BR-008 enlazan BCAP-002 sin BO; el vínculo BCAP-002 → BO-001 es inferido.
7. HUE-03: sin escenario de registro de horas (pendiente si se decide S2).
8. Las fuentes de negocio son declaraciones del patrocinador y documentos de ideación; no hay documento de estrategia gobernado (BOQ-02 resuelta por decisión humana).
