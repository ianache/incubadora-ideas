# Decisión G2 — arch-kb-analitica-s1-20261208 (ASR y solución)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregables: architecture/asrs/ASR-KBA-001-integridad-gobierno.md (KBA-ASR-001), ASR-KBA-002-localizacion-definicion.md (KBA-ASR-002), ASR-KBA-003-integridad-sin-calculo.md (KBA-ASR-003), architecture/solutions/DASP-KBA-S1-solucion.md (KBA-DASP-S1-001, v0.1.1 con diagrama Mermaid), T02
- Resultado técnico de T02: CONDITIONAL. Se registra como propuesta READY porque el run exige READY para aprobar; la readiness CONDITIONAL queda reflejada en las condiciones de abajo.

## Comprobaciones
- validate_okf.py sobre KBA-ASR-001, KBA-ASR-002, KBA-ASR-003 y KBA-DASP-S1-001: PASS.
- validate_pathmap.py: ASR (los tres) PASS; DASP PASS.
- Diagrama Mermaid de KBA-DASP-S1-001: revisado por lectura de sintaxis; no renderizado (Mermaid CLI no disponible).

## Condiciones abiertas
1. ASR-002 (localización): H1 (≥80 % en <2 min) es hipótesis, no medida. Requiere E0 con participantes antes de considerarla validada.
2. ASR-001 (integridad del gobierno): la medida 100 % se apoya en E3 (3/3) y E4 (15/15), ambos sintéticos. No hay validación con GitLab real; la imposición técnica de la aprobación es UNKNOWN.
3. Alternativas de solución no evaluadas en KBA-DASP-S1-001. Las opciones de S2 y S3 quedan fuera de alcance según DSP-001.
4. ADR pendientes: tecnología del visor (Node.js/JavaScript, supuesto); mecanismo de imposición de la aprobación en GitLab; formato de la entrada en log.md (I-13).
5. RQ-05 / IM-Q7: delegación de la aprobación de release y main.
6. RQ-06 / IM-Q8: tratamiento de un MR cerrado sin aprobar.
7. Contradicciones I-01 a I-04 de IMP-KBA-S1-001 siguen pendientes y afectan a las fuentes de estos documentos.
8. Diagrama de KBA-DASP-S1-001 pendiente de renderizado y revisión visual en un visor Mermaid.
