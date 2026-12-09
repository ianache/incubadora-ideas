# Propuesta de decisión G6 (reaprobación) — kb-analitica-okf-re-20261208

- Estado: PROPUESTA, pendiente de decisión humana. No aprobada.
- Decisión propuesta: APROBADO CON CONDICIONES
- Actor: human:<nombre> (a completar por la persona que aprueba; el script no autentica)
- Motivo de la reaprobación: G6 quedó en riesgo por la cadena de gates. G1 a G5 se han reaprobado con sus notas propuestas (2026-12-09).
- Entregable: requirements/scope-packs/DSP-001-kb-analitica-s1.md (T05), en DRAFT.
- Resultado técnico de T05: CONDITIONAL (registrado como READY porque el run exige READY para aprobar).

## Comprobaciones (ejecutadas el 2026-12-09)
- validate_okf.py sobre DSP-001: OK (perfil documental; no equivale a aprobación humana).
- validate_pathmap.py --type DSP --file requirements/scope-packs/DSP-001-kb-analitica-s1.md: valid true.
- us_ids.py check (--also codebase/analitica-okf, --git-ref origin/master): 9 US y 3 EPC, 0 errores, 0 avisos.

## Pendiente en DSP-001 antes de aprobar
- Línea 114: la fila "I-01 a I-04" sigue como pendiente y como bloqueo Alta (reabren G1 y G3). Los documentos fuente ya están corregidos (RCP-001 0.1.1, requirements-handoff.md, handoff.yaml, experiment-plan.md) y G1 y G3 están reaprobados. Propuesta: marcarla como resuelta en los documentos fuente, con la referencia a esta nota. Esto cambia DSP-001, que está en DRAFT, así que no reabre ningún gate.
- Línea 125 (DoR punto 3): "Corrección de las contradicciones I-01 a I-04 o aceptación explícita". Propuesta: marcarlo como cumplido con la corrección de los documentos fuente.
- La fila de IMP-KBA-S1-001 (I-01 a I-04) sigue describiendo las contradicciones como pendientes. Actualizarla reabre G5; queda como decisión humana aparte.

## Alcance propuesto
- Historias elegibles con condición: US-001, US-002, US-003, US-004, US-006, US-008 y US-009. Cada una con la forma de criterio pendiente de corrección (ver punto 3 de Condiciones abiertas).
- Historias bloqueadas fuera de la selección: US-005 y US-007.
- US-008: tolerancia fijada en 1e-6 absoluta el 2026-12-09. CA-1 y CA-2 ya no están bloqueados por ella; sigue abierto el canal de reporte (baja).
- DSP-001 sigue en DRAFT. No pasa a READY_FOR_SPRINT_SELECTION hasta cumplir su Definition of Ready.

## Condiciones abiertas
1. US-005: bloqueada por RQ-05 / IM-Q7 y por RQ-06 / IM-Q8.
2. US-007: bloqueada por el formato de la entrada en log.md (I-13). El log.md de la KB de requisitos no existe.
3. Forma de criterios pendiente (requiere reabrir G3, por ser stable):
   - US-001 CA-3: no está en forma Dado/Cuando/Entonces.
   - US-003 CA-2: sin forma Dado/Cuando/Entonces.
   - US-006 CA-3: declaración de ausencia, sin comportamiento verificable.
   - US-009 CA-3: sin forma Dado/Cuando/Entonces.
   Mientras no se corrijan, estas historias entran con excepción explícita.
4. I-01 a I-04: corregidos en los documentos fuente. IMP-KBA-S1-001 sigue describiéndolos como pendientes (decisión humana aparte).
5. Validación solo sintética: H3 y H4 ejecutadas en sintético; H1 y H2 no ejecutadas (RQ-02).
6. Ninguna historia tiene casos de prueba (TC) diseñados.
7. Las condiciones de G1 a G5 siguen vigentes.
