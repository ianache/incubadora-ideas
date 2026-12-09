# Decisión G1 — arch-kb-analitica-s1-20261208 (contexto y evidencia)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregable: architecture/views/c4/C4-KBA-S1-contexto.md (KBA-C4-CTX-001, T01)
- Resultado técnico de T01: CONDITIONAL. Se registra como propuesta READY porque el run exige READY para aprobar; la readiness CONDITIONAL queda reflejada en las condiciones de abajo.

## Comprobaciones
- validate_okf.py sobre KBA-C4-CTX-001: PASS.
- validate_pathmap.py --type C4: PASS.

## Condiciones abiertas
1. RQ-05 / IM-Q7: delegación de la aprobación de release y main. Afecta al actor de la relación Patrocinador → KB.
2. RQ-06 / IM-Q8: regla para MR cerrado sin aprobar.
3. I-13: formato de la entrada en log.md.
4. Tecnología del visor: decisión de arquitectura pendiente. Hoy es un supuesto (Node.js/JavaScript).
5. Relación Visor → KB: inferencia, sin mecanismo confirmado. Debe confirmarse en G2.
6. RCP no mapeado en el pathmap: el contexto de requisitos se mantiene en requirements/ y no se duplica aquí.
7. Contradicciones I-01 a I-04 de IMP-KBA-S1-001 siguen pendientes y afectan a las fuentes de este contexto.
