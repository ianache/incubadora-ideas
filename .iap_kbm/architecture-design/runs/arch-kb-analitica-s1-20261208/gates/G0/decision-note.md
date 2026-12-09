# Decisión G0 — arch-kb-analitica-s1-20261208 (alcance, escenario, fuentes y plan)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Escenario: greenfield (G1, G2, G3, G6). Sin código de producto que analizar; el alcance es la KB de analítica OKF, incremento S1.
- Entradas previstas (aún no registradas en scope.yaml): RCP-001 (stable), DSP-001 (stable), IMP-KBA-S1-001 (stable), BCP-001 (stable) y BSN-001 (stable).

## Condiciones abiertas
1. scope.yaml tiene `sources: []`. Registrar RCP-001, DSP-001, IMP-KBA-S1-001 y BCP-001 como fuentes antes de iniciar G1. Esta condición es obligatoria y no bloquea la aprobación de G0.
2. Las contradicciones I-01 a I-04 de IMP-KBA-S1-001 siguen pendientes y afectan a RCP-001. G1 debe partir de la versión corregida o de la aceptación explícita de la discrepancia.
3. Decisiones de gobierno pendientes que afectan a la arquitectura: RQ-05 / IM-Q7 (delegación de la aprobación de release y main), RQ-06 / IM-Q8 (MR cerrado sin aprobar) y el formato de log.md (I-13).
4. Sin validación de usuario: H1 y H2 no ejecutadas; H3 y H4 solo en sintético.
