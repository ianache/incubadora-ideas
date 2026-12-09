# Decisión G3 — kb-analitica-okf-re-20261208 (historias y épicas)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregables: requirements/context-packs/user-stories/RCP-001-US-001 a 009 y requirements/context-packs/epics/RCP-001-EPC-001 a 003 (T02)
- Resultado técnico de T02: CONDITIONAL. Se registra como propuesta READY porque el run exige READY para aprobar; la readiness CONDITIONAL queda reflejada en las condiciones de abajo.

## Comprobaciones
- validate_okf.py: 12 documentos OK (sin aprobación humana).
- us_ids.py check: 0 errores, 0 avisos (origin/master, feature/kb-analitica-okf-ideation, --also codebase/analitica-okf).

## Condiciones abiertas
1. RQ-05 / IM-Q7 (bloqueante de US-005): delegación de la aprobación de release y main. Sin decisión, US-005 no se cierra.
2. IM-Q8 (bloqueante de US-005 CA-4): regla para MR cerrado sin aprobar. Pendiente de RQ-06.
3. RQ-03 (decidida, C-2): H3 solo con merges locales. US-004 ya actualizada (0.1.1). Pendiente aplicar en RCP-001 y requirements-handoff.md (stable), que reabre G1.
4. RQ-01 (decidida, C-1): umbrales E1 a E4 confirmados. US-008 ya actualizada (0.1.1). Pendiente aplicar en RCP-001 G-06, requirements-handoff.md línea 72 y handoff.yaml de ideación línea 39 (stable o pendientes de revisión; reabre G1).
5. RQ-02: reclutamiento de participantes para E0 a E2. Sin decidir. Bloquea la validación de H1 y H2 (US-003 y US-002).
6. RQ-04: fuentes adicionales (acceso de solo lectura a GitLab). Sin decidir.
7. US-001: formato de visualización de la definición sin definir (owner team:bi-analytics).
8. US-002: cardinalidad KPI–objetivo pendiente (IM-Q2).
9. US-003: "en meta" no se puede mostrar hasta resolver BOQ-03 (línea base y meta de KPI).
10. US-006: comportamiento de las consultas a un KPI retirado sin definir.
11. US-007: formato de la entrada en log.md sin definir.
12. US-008 y US-009: validación solo sintética (H4); los errores sembrados los diseñó el mismo equipo.
13. Repetir us_ids.py check en G6 (política del orchestrador).
