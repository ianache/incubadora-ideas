---
type: ACP
id: "ACP-kb-analitica-s1"
title: "ACP — KB de KPI Trazable, Incremento S1"
description: "Contexto arquitectónico del incremento S1: stakeholders, escenarios, calidad y restricciones."
version: "0.1.0"
status: draft
owner: "team:architecture"
classification: internal
tags: [architecture, context, kpi, kba]
product: "KBA"
pack: architecture-design
skill: architecture-context-and-evidence-designer
generated:
  by: "architecture-context-and-evidence-designer/1.0.0"
  at: "2026-12-10T05:00:00-05:00"
sources:
  - id: "SCOPE"
    resource: ".iap_kbm/architecture-design/runs/arch-kb-analitica-s1-20261210/scope.yaml"
    title: "Scope & Scenario"
  - id: "REQS"
    resource: "raw_content/architecture.md"
    title: "Architecture Requirements"
---

# Contexto Arquitectónico — KB de KPI Trazable, S1

## Stakeholders

| Rol | Intereses | Restricciones |
|---|---|---|
| BI Analyst | Consultar, navegar, proponer cambios a KPI | Solo lectura en inicial; MR para cambios |
| Business User | Explorar árbol objetivo → KPI | Visor de solo lectura |
| Arquitecto | Gobernanza, seguridad, escalabilidad | OWASP, ISO 27001/27017 |
| DevOps | Deployments, CI/CD, versionado | Git-flow, DB versionada |

## Escenarios de Calidad

| Atributo | Requisito | Medida |
|---|---|---|
| Seguridad | Conforme OWASP y ISO 27001/27017 | Keycloak PKCE, roles, auditoría |
| Disponibilidad | 99.5% uptime en prod | Redis cache, MySQL replica-ready |
| Performance | <500ms para navegación de árbol | Indexación, caching |
| Mantenibilidad | Código modular y componentes reutilizables | Atomic Design, Angular, BFF |
| Versionado | Histórico completo de cambios a KPI | Git-flow, DB versionada |

## Restricciones Técnicas

- **Frontend:** Angular con Atomic Design → librería de componentes
- **BFF:** NodeJS (patrón por canal)
- **Backend:** Python/FastAPI para microservicios
- **Datos:** MySQL 8.4, Redis para caching
- **Auth:** Keycloak v26.x con PKCE
- **Deployment:** Git-flow, CI/CD

## Decisiones Previas (G0)

- Microfrontend con shell y múltiples MFE
- Seguridad en múltiples capas (frontend, BFF, servicios)
- Base de datos versionada (control de cambios integrado)

## Unknowns → G2–G3

- Topología exacta del microfrontend
- Esquema de bases de datos y versionado
- Estrategia de evolución y drift
- Mecanismos de integración entre servicios
- Patrón de comunicación (síncrono/asíncrono)
