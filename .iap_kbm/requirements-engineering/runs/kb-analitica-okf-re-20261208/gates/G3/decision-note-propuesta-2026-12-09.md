# Propuesta de decisión G3 (reaprobación) — kb-analitica-okf-re-20261208

- Estado: PROPUESTA, pendiente de decisión humana. No aprobada.
- Decisión propuesta: APROBADO CON CONDICIONES
- Actor: human:<nombre> (a completar por la persona que aprueba; el script no autentica)
- Motivo de la reaprobación: G3 quedó reabierto porque US-001 a US-009 se editaron tras su aprobación (US-004 y US-008 en 0.1.1, por RQ-03 y RQ-01).
- Entregables: requirements/context-packs/user-stories/RCP-001-US-001 a 009 y requirements/context-packs/epics/RCP-001-EPC-001 a 003 (T02)
- Resultado técnico de T02: CONDITIONAL (registrado como READY porque el run exige READY para aprobar).

## Cambios desde la aprobación anterior
- Condición 3 (RQ-03, H3 solo con merges locales): aplicada en US-004 y en RCP-001.
- Condición 4 (RQ-01, umbrales confirmados): aplicada en US-008, RCP-001 G-06 y requirements-handoff.md.
- Ambas decisiones ya están en el RCP (0.1.1) y en el handoff.

## Comprobaciones
- validate_okf.py: 12 documentos OK (perfil documental; no equivale a aprobación).
- us_ids.py check: 0 errores y 0 avisos tras las ediciones. Repetir en G6.
- Pendiente: el acceptance-review.yaml de T03 se revisó antes de las ediciones de US-004 y US-008 (0.1.1). Hay que confirmar que sigue vigente o repetir la revisión.

## Condiciones abiertas
1. RQ-05 / IM-Q7 (bloqueante de US-005): delegación de la aprobación de release y main. Sin decisión, US-005 no se cierra.
2. IM-Q8 (bloqueante de US-005 CA-4): regla para MR cerrado sin aprobar. Pendiente de RQ-06.
3. RQ-02: reclutamiento para E0 a E2. Bloquea la validación de H1 y H2 (US-003 y US-002).
4. RQ-04: fuentes adicionales (acceso de solo lectura a GitLab). Sin decidir.
5. US-001: formato de visualización de la definición sin definir (owner team:bi-analytics).
6. US-002: cardinalidad KPI–objetivo pendiente (IM-Q2).
7. US-003: "en meta" no se puede mostrar hasta resolver BOQ-03.
8. US-006: comportamiento de las consultas a un KPI retirado sin definir.
9. US-007: formato de la entrada en log.md sin definir. El log.md de la KB de requisitos no existe (I-13).
10. US-008 y US-009: validación solo sintética (H4); los errores sembrados los diseñó el mismo equipo.
