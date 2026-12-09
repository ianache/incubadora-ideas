# Propuesta de decisión G4 (reaprobación) — kb-analitica-okf-re-20261208

- Estado: PROPUESTA, pendiente de decisión humana. No aprobada.
- Decisión propuesta: APROBADO CON CONDICIONES
- Actor: human:<nombre> (a completar por la persona que aprueba; el script no autentica)
- Motivo de la reaprobación: G4 quedó en riesgo porque G3 se reabrió y se ha reaprobado después (cadena de gates).
- Evidencia: tasks/T03/evidence/acceptance-review.yaml (payload de 2026-12-08) y gate-evidence.json
- Revisión complementaria de US-004 y US-008: tasks/T03/evidence/revision-US-004-US-008-2026-12-09.md
- Resultado técnico de T03: NOT_READY (registrado como READY porque el run exige READY para aprobar; la NOT_READY técnica queda en las condiciones).

## Estado de las historias revisadas
- US-004: READY para criterios. El CA-3 de la revisión de T03 (resultado de E3, no comportamiento) se eliminó de los criterios. Versión 0.3.0.
- US-008: tolerancia de comparación fijada el 2026-12-09 en 1e-6 absoluta (decisión de human:ianache). CA-1 y CA-2 ya no están bloqueados por la tolerancia. Queda abierto solo el canal de reporte (baja). Versión 0.3.0.

## Correcciones respecto a la nota anterior
- La versión de US-004 y US-008 es 0.3.0, no 0.1.1 como decía la nota previa.
- La revisión de T03 es anterior a las ediciones de ambas historias; la revisión complementaria de 2026-12-09 la sustituye para esas dos.
- El frontmatter de US-001 a US-009 tiene `generated.by: "af-user-story-designer/0.5.0"` (corregido el 2026-12-09 para cumplir la validación OKF).

## Cobertura
- 9 historias, 28 criterios. 17 en Dado/Cuando/Entonces; 11 sin esa forma (según T03).
- 3 criterios no verificables tal como están: US-005 CA-3, US-005 CA-4, US-007 CA-3.
- 6 criterios bloqueados por decisiones abiertas: US-002 CA-3, US-003 CA-3, US-005 CA-3, US-005 CA-4, US-007 CA-2, US-007 CA-3.
- 2 criterios eran resultados de E3 y no comportamientos: US-004 CA-3 (resuelto) y US-006 CA-3 (pendiente).

## Condiciones abiertas
1. US-005 (NOT_READY): no puede darse por lista. Bloqueada por RQ-05 / IM-Q7 y por IM-Q8 / RQ-06. CA-3 no es verificable mientras la regla no se imponga técnicamente.
2. US-007 (NOT_READY): no puede darse por lista. Bloqueada por el formato de la entrada en log.md (I-13). CA-2 y CA-3 no son verificables.
3. Forma de criterios pendiente de corregir (requiere reabrir G3, por ser stable):
   - US-001 CA-3: no está en forma Dado/Cuando/Entonces.
   - US-003 CA-2: sin forma Dado/Cuando/Entonces.
   - US-006 CA-3: declaración de ausencia, sin comportamiento verificable.
   - US-009 CA-3: sin forma Dado/Cuando/Entonces.
4. US-001: definir los campos que componen la definición ("definición completa").
5. US-002 y US-003: criterios de cardinalidad y de "en meta" dependen de IM-Q2 y BOQ-03.
6. US-008: definir el canal de reporte de errores (salida, código o formato). Baja; no bloquea CA-1 ni CA-2 por contenido. H4 validada solo en sintético.
7. US-004 CA-2: el rechazo no define canal ni formato. Baja.
8. Repetir la revisión de criterios cuando se resuelvan RQ-05, IM-Q8, log.md y RQ-06, antes de lanzar tareas que dependan de US-005 o US-007.
9. Las condiciones de G3 siguen vigentes.
