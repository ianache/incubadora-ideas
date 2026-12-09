# Decisión G6 — kb-analitica-okf-re-20261208 (validación y handoff del pack)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregable: requirements/scope-packs/DSP-001-kb-analitica-s1.md (T05)
- Resultado técnico de T05: CONDITIONAL. Se registra como propuesta READY porque el run exige READY para aprobar; la readiness CONDITIONAL queda reflejada en las condiciones de abajo.

## Comprobaciones
- validate_okf.py sobre DSP-001: OK (sin aprobación humana).
- validate_pathmap.py --type DSP: valid true (requirements/scope-packs).
- us_ids.py check: 9 US y 3 EPC, 0 errores, 0 avisos (--also codebase/analitica-okf, --git-ref origin/master). Con la rama de ideación como referencia el conteo se duplica porque ya contiene las mismas historias; sin colisión.

## Alcance aprobado con condiciones
- 7 historias elegibles para selección de Sprint: US-001, US-002, US-003, US-004, US-006, US-008 y US-009.
- 2 historias bloqueadas y fuera de la selección hasta resolver sus bloqueos: US-005 y US-007.
- DSP-001 sigue en DRAFT. No pasa a READY_FOR_SPRINT_SELECTION hasta cumplir su Definition of Ready.

## Condiciones abiertas
1. US-005: bloqueada por RQ-05 / IM-Q7 (delegación de la aprobación de release y main) y por RQ-06 / IM-Q8 (MR cerrado sin aprobar).
2. US-007: bloqueada por el formato de la entrada en log.md (I-13).
3. I-01 a I-04: RCP-001 (stable), requirements-handoff.md (stable), handoff.yaml de ideación y experiment-plan.md contradicen decisiones ya tomadas (RQ-01 y RQ-03). Corregirlos reabre G1, G3 y G5; pendiente de decisión humana.
4. Validación solo sintética: H3 y H4 ejecutadas en sintético; H1 y H2 no ejecutadas (RQ-02).
5. Ninguna historia tiene casos de prueba (TC) diseñados.
6. Las condiciones de G1 a G5 siguen vigentes.
