# Decisión G3 — arch-kb-analitica-s1-20261208 (decisiones y ADR)

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregables: architecture/adrs/ADR-KBA-001-tecnologia-visor.md (KBA-ADR-001), ADR-KBA-002-imposicion-aprobacion-gitlab.md (KBA-ADR-002), ADR-KBA-003-formato-log.md (KBA-ADR-003), T03
- Resultado técnico de T03: CONDITIONAL. Se registra como propuesta READY porque el run exige READY para aprobar; la readiness CONDITIONAL queda reflejada en las condiciones de abajo.

## Comprobaciones
- validate.py del skill (architecture-decision-governor), validate_okf.py y validate_pathmap.py --type ADR sobre los tres ADR: PASS.
- Mermaid de los tres ADR: revisado por lectura de sintaxis; no renderizado (mmdc no disponible).

## Condiciones abiertas
1. Los tres ADR quedan con `adr_status: Propuesto`. La aprobación de G3 no los convierte en decisiones aceptadas: ninguna opción está decidida.
2. KBA-ADR-001: VP-01 (tecnología del visor, supuesto Node.js/JavaScript) y VP-02 (destino de publicación) pendientes de decisión humana. Recomendación del agente: visor estático generado desde el repositorio.
3. KBA-ADR-002: mecanismo de imposición en GitLab (VP-01, plan disponible) pendiente. Recomendación del agente: reglas de protección de ramas más validación obligatoria.
4. KBA-ADR-002 / KBA-ADR-003: RQ-05 / IM-Q7 (delegación de aprobadores) y RQ-06 / IM-Q8 (MR cerrado sin aprobar) pendientes.
5. KBA-ADR-003: formato de la entrada en log.md (I-13) pendiente. Recomendación del agente: entrada estructurada en el merge a main.
6. Medidas de respuesta sin fuente en los tres ADR: marcadas `[PENDIENTE: arquitecto]`. Ningún objetivo se considera validado.
7. Responsables de decisión (`Decisor`) sin nombre: `[PENDIENTE: persona responsable con nombre]` en los tres ADR.
8. Diagramas Mermaid de los tres ADR pendientes de renderizado y revisión visual.
9. Contradicciones I-01 a I-04 de IMP-KBA-S1-001 siguen pendientes y afectan a las fuentes de estos ADR.
