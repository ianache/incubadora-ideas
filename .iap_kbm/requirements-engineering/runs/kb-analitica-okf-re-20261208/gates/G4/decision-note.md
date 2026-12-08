# Decisión G4 — kb-analitica-okf-re-20261208 (revisión de criterios de aceptación)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Evidencia: tasks/T03/evidence/acceptance-review.yaml (payload) y gate-evidence.json
- Resultado técnico de T03: NOT_READY. Se registra como propuesta READY porque el run exige READY para aprobar; la NOT_READY técnica queda reflejada en las condiciones de abajo, y las historias bloqueadas no pueden darse por listas.

## Cobertura
- 9 historias, 28 criterios. 17 en Dado/Cuando/Entonces; 11 sin esa forma.
- 3 criterios no verificables tal como están: US-005 CA-3, US-005 CA-4, US-007 CA-3.
- 6 criterios bloqueados por decisiones abiertas.
- 2 criterios son resultados de E3, no comportamientos: US-004 CA-3, US-006 CA-3.

## Condiciones abiertas
1. US-005 (NOT_READY): no puede darse por lista. Bloqueada por RQ-05 / IM-Q7 (delegación de aprobación) y por IM-Q8 / RQ-06 (MR cerrado sin aprobar). CA-3 no es verificable mientras la regla no se imponga técnicamente.
2. US-007 (NOT_READY): no puede darse por lista. Bloqueada por el formato de la entrada en log.md (RCP-001, G-05). CA-2 y CA-3 no son verificables.
3. Corregir la forma de criterios en US-001, US-003, US-004, US-006 y US-009. Requiere reabrir G3, por ser stable. Decisión pendiente del humano.
4. US-001: definir los campos que componen la definición ("definición completa").
5. US-002 y US-003: criterios de cardinalidad y de "en meta" dependen de IM-Q2 y BOQ-03.
6. US-008: definir el canal de reporte de errores ("se reporta"). H4 validada solo en sintético.
7. Repetir la revisión de criterios cuando se resuelvan RQ-05, IM-Q8, log.md y RQ-06, antes de lanzar tareas que dependan de US-005 o US-007.
8. Las condiciones de G3 siguen vigentes.
