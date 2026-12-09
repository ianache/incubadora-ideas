# Resumen de handoff de arquitectura — arch-kb-analitica-s1-20261208 (operativo, no OKF)

Estado: BLOQUEADO para publicación OKF. El tipo `ADH` que usa la plantilla de architecture-development-handoff no está en pathmap.json v1.2.0 (tipos aprobados: ADR, ASR, C4, SEQ, API, DASP). Requiere decisión del orquestador o del arquitecto antes de crear el documento de handoff.

## Artefactos aprobados (entradas para desarrollo)
| ID | Tipo | Ruta | Gate | Estado | Notas |
|---|---|---|---|---|---|
| KBA-C4-CTX-001 | C4 | architecture/views/c4/C4-KBA-S1-contexto.md | G1 (con condiciones) | stable | Relación Visor → KB sin mecanismo confirmado |
| KBA-ASR-001 | ASR | architecture/asrs/ASR-KBA-001-integridad-gobierno.md | G2 (con condiciones) | stable | Medida 100 % sobre datos sintéticos |
| KBA-ASR-002 | ASR | architecture/asrs/ASR-KBA-002-localizacion-definicion.md | G2 (con condiciones) | stable | H1 no validada; requiere E0 |
| KBA-ASR-003 | ASR | architecture/asrs/ASR-KBA-003-integridad-sin-calculo.md | G2 (con condiciones) | stable | Restricción BR-010 |
| KBA-DASP-S1-001 | DASP | architecture/solutions/DASP-KBA-S1-solucion.md | G2 (con condiciones) | stable | Diagrama Mermaid sin renderizar |
| KBA-ADR-001 | ADR | architecture/adrs/ADR-KBA-001-tecnologia-visor.md | G3 (con condiciones) | stable (adr_status Propuesto) | Tecnología del visor sin decidir |
| KBA-ADR-002 | ADR | architecture/adrs/ADR-KBA-002-imposicion-aprobacion-gitlab.md | G3 (con condiciones) | stable (adr_status Propuesto) | Imposición en GitLab sin decidir |
| KBA-ADR-003 | ADR | architecture/adrs/ADR-KBA-003-formato-log.md | G3 (con condiciones) | stable (adr_status Propuesto) | Formato de log.md sin decidir |

## Decisiones que bloquean implementación
1. VP-01 y VP-02 de KBA-ADR-001: tecnología y destino de publicación del visor.
2. VP-01 de KBA-ADR-002: plan de GitLab que permita reglas de aprobación.
3. RQ-05 / IM-Q7: delegación de aprobadores (KBA-ADR-002 y KBA-ADR-003).
4. RQ-06 / IM-Q8: tratamiento de MR cerrado sin aprobar (KBA-ADR-002).
5. I-13: formato de log.md (KBA-ADR-003).
6. I-01 a I-04 de IMP-KBA-S1-001: contradicciones con documentos stable de requisitos.

## Medidas sin fuente
Las medidas de respuesta marcadas `[PENDIENTE: arquitecto]` en los ADR y en la tabla de QA siguen sin definir. No deben usarse como criterio de aceptación de desarrollo.

## Fuera de alcance de este handoff
S2 y S3 (DSP-001). Los escenarios BR-010 y ASR-003 aplican a todo S1.
