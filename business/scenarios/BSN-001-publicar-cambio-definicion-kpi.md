---
type: BSN
id: "BSN-001"
title: "Escenario de negocio — Publicar un cambio de definición de KPI"
description: "Recorrido de un cambio de definición de KPI desde su propuesta en develop hasta su publicación en main, con aprobación del patrocinador en release y main."
version: "0.1.1"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [business, bsn, kpi, gobierno]
product: "KBA"
pack: business-knowledge
skill: biz-scenario-modeler
generated:
  by: "biz-scenario-modeler/1.0.0"
  at: "2026-12-08T21:00:00-05:00"
sources:
  - id: "BR-CAT"
    resource: "business/rules/CTLG-BR.md"
    title: "Reglas de negocio BR (G4 aprobado)"
  - id: "IMD-001"
    resource: "business/information-model/IMD-001-kpi-trazable.md"
    title: "Modelo de información conceptual (G5 aprobado con condiciones)"
  - id: "IDE-HY"
    resource: "design/ideation/kb-analitica-okf-20261206/handoff.yaml"
    title: "Contrato de handoff de ideación (flujo git-flow)"
related:
  - "BR-001"
  - "BR-002"
  - "BR-003"
  - "BR-004"
  - "TRM-004"
  - "TRM-005"
  - "TRM-017"
  - "BCAP-001"
  - "BO-001"
---

# Escenario de negocio — Publicar un cambio de definición de KPI

## 1. Identificación
- **Actor principal:** [STK-002](../stakeholders/STK-002-equipo-bi.md) (equipo BI), que propone el cambio.
- **Actor de aprobación:** [STK-001](../stakeholders/STK-001-patrocinador.md) (patrocinador), que aprueba `release` y `main`.
- **Capacidad:** [BCAP-001](../capabilities/BCAP-001-gestion-definiciones-kpi.md), gestión de definiciones de KPI.
- **Objetivo:** [BO-001](../objectives/BO-001-trazabilidad-objetivo-kpi.md), trazabilidad objetivo-KPI.
- **Producto:** KBA.

## 2. Propósito y alcance
- **Disparador:** el equipo BI necesita crear, modificar o retirar una definición de KPI.
- **Inicio:** la definición está vigente en `main` (o no existe, si es un alta).
- **Fin:** la definición queda vigente en `main` con el cambio, o queda retirada con un sustituto.
- **Incluido:** propuesta del cambio, aprobación en release, aprobación en main y retirada con sustituto.
- **Excluido:** el cálculo de valores de KPI (BR-010, fuera de S1) y la extracción de horas (escenario aparte, pendiente).

## 3. Precondiciones
1. El repositorio central de definiciones existe y contiene la definición que se cambia (BR-001).
2. El cambio se propone como merge request a develop (BR-002).
3. Una retirada solo se publica si la definición declara un sustituto existente (BR-004).

## 4. Pasos del escenario

| Nº | Actor | Acción o evento | Regla (BR) | Resultado o estado siguiente | Excepción |
|---|---|---|---|---|---|
| 1 | STK-002 (equipo BI) | Abre un merge request a develop con el cambio de definición | BR-001, BR-002 | Cambio en EN_CAMBIO | EXC-01 |
| 2 | STK-002 (equipo BI) | Verifica que la definición declara objetivo y medición existentes | BR-003 | Cambio en EN_CAMBIO, con enlaces válidos | EXC-02 |
| 3 | STK-001 (patrocinador) | Aprueba el merge request a release | BR-002 | Cambio en EN_RELEASE | EXC-03 |
| 4 | STK-001 (patrocinador) | Aprueba el merge request a main | BR-002 | Definición VIGENTE | — |
| 5 | STK-002 (equipo BI) | Si el cambio es una retirada, declara el sustituto (superseded_by) | BR-004 | Definición RETIRADA | EXC-04 |

## 5. Excepciones y alternativas

- **EXC-01:** el cambio intenta alterar la definición en repos de producto. Condición: la definición no está en el repositorio central. Regla: BR-001. Resultado: el cambio se rechaza y se mueve al repositorio central. Owner: STK-002.
- **EXC-02:** el objetivo o la medición declarados no existen. Condición: enlace roto. Regla: BR-003. Resultado: el cambio no se aprueba hasta corregir el enlace. Owner: STK-002.
- **EXC-03:** el patrocinador no aprueba. Condición: falta de aprobación en release. Regla: BR-002. Resultado: el cambio se queda en EN_CAMBIO mientras el merge request siga abierto; si se cierra sin aprobar, se descarta (terminal, T-DEFINICION-05 de IMD-001, decisión de human:ianache del 2026-12-09). Owner: STK-001.
- **EXC-04:** la retirada no tiene sustituto válido. Condición: superseded_by no apunta a un documento existente. Regla: BR-004. Resultado: no se publica la retirada. Owner: STK-002.

## 6. Resultado y estados finales
- **Publicado:** la definición queda VIGENTE en main (BR-002).
- **Retirado:** la definición queda RETIRADA con su sustituto (BR-004).
- **Cerrado sin aprobar:** el cambio se descarta desde EN_CAMBIO. Regla de descarte decidida por human:ianache el 2026-12-09 (IM-Q8): es terminal.

## 7. Términos TRM
- [TRM-004 Definición de KPI](../terms/TRM-004-definicion-de-kpi.md)
- [TRM-005 Repositorio central de definiciones](../terms/TRM-005-repositorio-central-de-definiciones.md)
- [TRM-017 Patrocinador](../terms/TRM-017-patrocinador.md)
- [TRM-001 KPI](../terms/TRM-001-kpi.md)
- [TRM-002 Objetivo de negocio](../terms/TRM-002-objetivo-de-negocio.md)
- [TRM-006 Repositorio de producto](../terms/TRM-006-repositorio-de-producto.md) (usado en EXC-01)

## 8. Trazabilidad

| Paso | BR | TRM | BCAP | BO |
|---|---|---|---|---|
| 1 | BR-001, BR-002 | TRM-004, TRM-005 | BCAP-001 | BO-001 |
| 2 | BR-003 | TRM-001, TRM-002, TRM-003 | BCAP-001 | BO-001 |
| 3 | BR-002 | TRM-017 | BCAP-001 | BO-001 |
| 4 | BR-002 | TRM-017 | BCAP-001 | BO-001 |
| 5 | BR-004 | TRM-004 | BCAP-001 | BO-001 |

**Huecos:** BR-009 (métricas por repositorio) y BR-011 (acceso a horas) no intervienen en este escenario. BR-005, BR-006, BR-007 y BR-008 pertenecen al escenario de horas y de planificación, aún no modelado.

## 9. Clasificación de afirmaciones

| Afirmación | Clasificación | Fuente | Confianza |
|---|---|---|---|
| Los cambios de definición entran por merge request a develop | hecho | BR-002, [IDE-HY] | alta |
| Release y main solo las aprueba el patrocinador | decisión | BR-002, [IDE-HY] | media (BRISK-02: sin delegación en S1, decisión del 2026-12-09) |
| Un KPI retirado declara un sustituto | hecho | BR-004 | alta |
| El cambio cerrado sin aprobar se descarta sin regla explícita | vacío | IMD-001, T-DEFINICION-05 | — |
| El equipo BI es quien propone los cambios | hecho | [STK-002] | media |

## 10. Preguntas abiertas

| ID | Pregunta | Owner | Bloquea (sí/no) |
|---|---|---|---|
| BSN-Q1 | **Resuelta 2026-12-09: sin delegación en S1.** ¿Puede el patrocinador delegar la aprobación en release (BRISK-02)? | human:ianache | sí |
| BSN-Q2 | **Resuelta 2026-12-09: terminal, se descarta.** ¿Qué ocurre con un cambio cerrado sin aprobar (IM-Q8)? | human:ianache | no |
| BSN-Q3 | ¿Cómo se denomina el cambio de definición en el glosario (IM-Q4)? | team:bi-analytics | no |

## 11. Readiness y aprobación
- **Readiness:** CONDITIONAL
- **Motivo:** el flujo está completo con las reglas BR-001 a BR-004; la delegación de la aprobación (BSN-Q1) está abierta y cambia el actor de los pasos 3 y 4.
- **Aprobación humana:** pendiente. Este documento no está aprobado.
